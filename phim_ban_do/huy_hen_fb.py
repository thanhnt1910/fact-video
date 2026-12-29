"""Hủy bài ĐANG HẸN GIỜ trên page Nếp Xưa để chủ kênh đăng tay. Danh sách: ke-hoach/dang-fb/huy-hen.json {"tap": [...]}.
Chỉ xóa khi bài chưa đăng, đúng giờ và đúng nội dung như sổ da-hen.json; lệch thì dừng, không xóa gì thêm. Không in khóa."""
import json, os, sys, urllib.error, urllib.request
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nhan_ai_fb as n
TM = 'ke-hoach/dang-fb/'


def xoa(i, tok):
    try:
        with urllib.request.urlopen(urllib.request.Request(n.API + i, headers={'Authorization': 'Bearer ' + tok}, method='DELETE'), timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: m = json.load(e)['error']['message']
        except Exception: m = ''
        return {'loi': ('HTTP %s %s' % (e.code, m)).replace(tok, '***')[:300]}
    except OSError as e: return {'loi': 'mạng ' + type(e).__name__}


def tieu_de(tap):
    for d in open(tap + '/bo-dang-bai.md', encoding='utf-8'):
        if d.startswith('**Tiêu đề:**'): return d.split('**', 2)[2].strip()


def lich(pid, tok, g): return g(pid + '/scheduled_posts', tok, fields='id,message,scheduled_publish_time', limit=50)


def chay(pid, tok, taps, hen, g=n.goi, x=xoa, td=tieu_de):
    ds = lich(pid, tok, g)
    if 'loi' in ds: return [{'loi': ds['loi']}], 1
    ke = []
    for t in taps:   # kiểm hết rồi mới xóa
        gio = int(datetime.fromisoformat(hen[t]['gio']).timestamp()); v = g(hen[t]['video_id'], tok, fields='published')
        k = [p for p in ds['data'] if (p.get('message') or '').split('\n')[0].strip() == td(t) and int(p['scheduled_publish_time']) == gio]
        if len(k) != 1 or v.get('published') is not False: return [{'tap': t, 'loi': 'không khớp: %d bài, video %s' % (len(k), v)}], 1
        ke.append((t, hen[t]['video_id'], k[0]['id']))
    kq = []
    for t, v, b in ke:
        r = x(v, tok); kq.append({'tap': t, 'xoa': r})
        if 'loi' in r: return kq, 1
        hen[t] = {'gio': hen[t]['gio'], 'tinh_trang': 'chu-kenh-dang-tay'}
    con = lich(pid, tok, g)
    kq.append({'con_hen': [(p.get('message') or '').split('\n')[0] for p in con.get('data', [])], 'con_bai_da_huy': [b for _, _, b in ke if b in {p['id'] for p in con.get('data', [])}], 'loi_doc': con.get('loi')})
    return kq, int(bool(kq[-1]['con_bai_da_huy']))


if __name__ == '__main__':
    pid, tok = os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip()
    doc = lambda f: json.load(open(TM + f, encoding='utf-8')); hen = doc('da-hen.json')
    kq, ma = chay(pid, tok, doc('huy-hen.json')['tap'], hen)
    json.dump(hen, open(TM + 'da-hen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({'luc': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'ket_qua': kq}, open(TM + 'ket-qua-huy-hen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(kq, ensure_ascii=False, indent=1)); sys.exit(ma)
