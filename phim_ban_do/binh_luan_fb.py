"""Page tự bình luận câu hỏi gợi ý dưới Reels đã lên sóng, mỗi video một lần.
Đọc sổ đã hẹn ke-hoach/dang-fb/da-hen.json và dòng "Gợi ý bình luận" trong bo-dang-bai.md của tập.
Sổ riêng: ke-hoach/dang-fb/da-binh-luan.json. Muốn bỏ qua một tập: thêm {"<tap>": {"tinh_trang": "bo-qua"}}.
Bình luận sau khi video đăng 30 đến 40 phút, mỗi tập một mốc riêng (hàm gio_binh), không bình luận ngay lúc vừa lên sóng.
GitHub hay bỏ lượt chạy định kỳ, nên nếu sắp có video đến giờ (trong CHO_PHUT phút) thì lượt này chờ sẵn đến lúc đó.
Token lấy từ biến môi trường FB_PAGE_ID, FB_PAGE_TOKEN; không in ra nhật ký."""
import hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

API = 'https://graph.facebook.com/v25.0/'
HEN, SO = 'ke-hoach/dang-fb/da-hen.json', 'ke-hoach/dang-fb/da-binh-luan.json'
QUA_HAN, TOI_DA_THU = timedelta(hours=48), 3   # bài lên quá 48 giờ thì thôi; Facebook từ chối 3 lần thì thôi
TRE_TU, TRE_DEN = 31 * 60, 39 * 60   # giây sau giờ hẹn; chừa 1 phút mỗi đầu vì video lên chậm và máy chạy chậm vài chục giây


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


def gio_binh(tap, gio):
    """Giờ bình luận của tập. Tính từ tên tập và giờ đăng nên lượt chạy nào cũng ra cùng một mốc."""
    n = int(hashlib.sha256(('%s|%s' % (tap, gio)).encode()).hexdigest(), 16)
    return datetime.fromisoformat(gio) + timedelta(seconds=TRE_TU + n % (TRE_DEN - TRE_TU + 1))


def chay(now, pid, tok, cho=None):   # cho: danh sách nhận tên tập đã đến giờ bình luận mà video chưa lên
    hen, so, hong = doc(HEN), doc(SO), False
    for tap, h in sorted(hen.items(), key=lambda x: x[1]['gio']):
        cu, gio = so.get(tap, {}), datetime.fromisoformat(h['gio'])
        if cu.get('tinh_trang') in ('da-binh-luan', 'bo-qua') or cu.get('lan_loi', 0) >= TOI_DA_THU: continue
        if not h.get('video_id') or not gio_binh(tap, h['gio']) <= now <= gio + QUA_HAN: continue
        try:
            cau = cau_hoi(tap)
            if not cau:
                print('[BỎ QUA] %s: không có câu gợi ý bình luận' % tap)
                so[tap] = {'tinh_trang': 'bo-qua', 'ly_do': 'không có câu gợi ý'}; ghi_so(so); continue
            vid = h['video_id']
            if not goi(vid, tok, fields='published').get('published'):
                print('[CHỜ] %s: video chưa lên sóng' % tap)
                if cho is not None: cho.append(tap)
                continue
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


def gio_ke(now, toi_da):
    """Giờ bình luận gần nhất sắp tới mà lượt này chờ được, chưa bình luận; không có thì None."""
    so = doc(SO)
    ds = [gio_binh(t, h['gio']) for t, h in doc(HEN).items()
          if h.get('video_id') and so.get(t, {}).get('tinh_trang') not in ('da-binh-luan', 'bo-qua')]
    return min((g for g in ds if now < g <= now + toi_da), default=None)


def lay_moi():   # trong lúc chờ có thể có tập mới hẹn hoặc sửa câu hỏi
    r = subprocess.run(['git', 'pull', '-q', '--ff-only'], capture_output=True, text=True)
    if r.returncode: print('[CHÚ Ý] không lấy được bản mới, dùng bản đang có')


def chinh(pid, tok, toi_da, gio=lambda: datetime.now(timezone.utc), ngu=time.sleep, keo=lay_moi):
    cho = []; ma = chay(gio(), pid, tok, cho)
    g = gio_ke(gio(), toi_da)
    if not cho and not g: return ma
    if not cho:
        print('Chờ đến %s' % g.isoformat(), flush=True)
        ngu((g - gio()).total_seconds() + 5); keo()
    for _ in range(10):   # video có thể lên chậm vài phút sau giờ hẹn
        cho = []; ma = max(ma, chay(gio(), pid, tok, cho))
        if not cho: break
        ngu(120)
    return ma


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(chinh(os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip(), timedelta(minutes=int(os.environ.get('CHO_PHUT', '0')))))
