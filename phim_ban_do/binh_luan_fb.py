"""Page tự bình luận câu hỏi gợi ý dưới Reels đã lên sóng, mỗi video một lần.
Đọc sổ đã hẹn ke-hoach/dang-fb/da-hen.json và dòng "Gợi ý bình luận" trong bo-dang-bai.md của tập.
Sổ riêng: ke-hoach/dang-fb/da-binh-luan.json. Muốn bỏ qua một tập: thêm {"<tap>": {"tinh_trang": "bo-qua"}}.
Token lấy từ biến môi trường FB_PAGE_ID, FB_PAGE_TOKEN; không in ra nhật ký."""
import json, os, re, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

API = 'https://graph.facebook.com/v25.0/'
HEN, SO = 'ke-hoach/dang-fb/da-hen.json', 'ke-hoach/dang-fb/da-binh-luan.json'
QUA_HAN, TOI_DA_THU = timedelta(hours=48), 3   # bài lên quá 48 giờ thì thôi; Facebook từ chối 3 lần thì thôi


class TuChoi(Exception): pass      # Facebook trả lỗi rõ ràng: chắc chắn chưa đăng
class KhongRo(Exception): pass     # mất mạng, lỗi 5xx: có thể đã đăng


def doc(f): return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}


def ghi_so(so):
    with open(SO + '.tmp', 'w', encoding='utf-8') as f: json.dump(so, f, ensure_ascii=False, indent=1)
    os.replace(SO + '.tmp', SO)


def goi(path, tok, data=None, **q):
    url = API + path + ('?' + urllib.parse.urlencode(q) if q else '')
    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers={'Authorization': 'Bearer ' + tok})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: msg = json.load(e)['error']['message']
        except Exception: msg = 'HTTP %s' % e.code
        raise (KhongRo if e.code >= 500 else TuChoi)(msg.replace(tok, '***')) from None
    except (OSError, ValueError) as e:
        raise KhongRo(type(e).__name__) from None


def cau_hoi(tap):
    md = open(os.path.join(tap, 'bo-dang-bai.md'), encoding='utf-8').read()
    m = re.search(r'\*\*Gợi ý bình luận:\*\*[ \t]*(\S.*)', md)
    return m.group(1).strip() if m else ''


def gon(t): return ' '.join((t or '').split())


def chay(now, pid, tok):
    hen, so, hong = doc(HEN), doc(SO), False
    for tap, h in sorted(hen.items(), key=lambda x: x[1]['gio']):
        cu, gio = so.get(tap, {}), datetime.fromisoformat(h['gio'])
        if cu.get('tinh_trang') in ('da-binh-luan', 'bo-qua') or cu.get('lan_loi', 0) >= TOI_DA_THU: continue
        if not h.get('video_id') or not gio <= now <= gio + QUA_HAN: continue
        try:
            cau = cau_hoi(tap)
            if not cau:
                print('[BỎ QUA] %s: không có câu gợi ý bình luận' % tap)
                so[tap] = {'tinh_trang': 'bo-qua', 'ly_do': 'không có câu gợi ý'}; ghi_so(so); continue
            vid = h['video_id']
            if not goi(vid, tok, fields='published').get('published'):
                print('[CHỜ] %s: video chưa lên sóng' % tap); continue
            # Xem bình luận đang có trước khi gửi. Không đọc được thì không gửi, để khỏi trùng
            co = [c for c in goi(vid + '/comments', tok, fields='id,message,from', filter='stream', limit=100).get('data', [])
                  if gon(c.get('message')) == gon(cau) and (c.get('from') or {}).get('id') == pid]
            if co:
                so[tap] = {'tinh_trang': 'da-binh-luan', 'binh_luan_id': co[0]['id'], 'cau': cau}; ghi_so(so)
                print('[ĐÃ CÓ] %s' % tap); continue
            r = goi(vid + '/comments', tok, {'message': cau})
            so[tap] = {'tinh_trang': 'da-binh-luan', 'binh_luan_id': r.get('id'), 'cau': cau, 'luc': now.isoformat(timespec='seconds')}
            ghi_so(so); print('[ĐÃ BÌNH LUẬN] %s: %s' % (tap, cau))
        except TuChoi as e:
            hong = True; so[tap] = {'tinh_trang': 'loi', 'lan_loi': cu.get('lan_loi', 0) + 1, 'loi': str(e)}
            ghi_so(so); print('[LỖI] %s: %s' % (tap, e))
        except (KhongRo, OSError) as e:   # lần sau sẽ đọc bình luận trên Page trước rồi mới quyết
            hong = True; print('[KHÔNG RÕ] %s: %s' % (tap, e))
    return 1 if hong else 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(chay(datetime.now(timezone.utc), os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip()))
