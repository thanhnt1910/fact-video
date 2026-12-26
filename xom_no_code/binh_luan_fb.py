"""Page FM 93MHz tự bình luận một câu hỏi ngắn dưới video Xóm Nợ, mỗi video một lần, sau khi video lên 30 đến 60 phút.
Câu hỏi là câu hỏi cuối cùng trong mục "Bài đăng" của assets/xom_no/<tập>/dang/bai-dang.md.
Đọc sổ da-hen.json, ghi sổ da-binh-luan.json (đều trong ke-hoach/dang-fb-xom-no).
Muốn bỏ qua một tập: thêm {"s1t3": {"tinh_trang": "bo-qua"}} vào da-binh-luan.json.
GitHub hay chạy lịch định kỳ trễ, nên lượt nào thấy sắp đến giờ bình luận (trong CHO_PHUT phút) thì chờ sẵn.
Lệnh con-viec: in "co" nếu còn tập chờ bình luận, workflow dùng để biết có cần đặt lượt sau không."""
import hashlib, os, re, subprocess, sys, time
from datetime import datetime, timedelta

import dang_fb as d

QUA_HAN, TOI_DA_THU = timedelta(hours=48), 3   # bài lên quá 48 giờ thì thôi; Facebook từ chối 3 lần thì thôi
XONG = ('da-binh-luan', 'bo-qua')
TU, DEN = 31 * 60, 57 * 60   # giây sau giờ đăng, chừa vài phút để không ra ngoài khoảng 30 đến 60 phút


def tep(ten): return d.THU_MUC / ten


def gio_binh_luan(tap, h):
    """Mỗi tập một giờ khác nhau. Tính từ tên tập và giờ đăng nên lượt chạy nào cũng ra cùng một giờ."""
    so = int(hashlib.sha256((tap + h['gio']).encode()).hexdigest(), 16)
    return datetime.fromisoformat(h['gio']) + timedelta(seconds=TU + so % (DEN - TU + 1))


def con_cho(so, tap, h):
    cu = so.get(tap, {})
    return bool(h.get('video_id')) and cu.get('tinh_trang') not in XONG and cu.get('lan_loi', 0) < TOI_DA_THU


def cau_hoi(tap):
    md = (d.TAP / tap / 'dang' / 'bai-dang.md').read_text('utf-8-sig')
    m = re.search(r'^## Bài đăng[ \t]*\n([\s\S]*?)(?=^## |\Z)', md, re.M)
    cau = [x.strip() for x in (m.group(1) if m else '').split('\n') if x.strip().endswith('?')]
    return cau[-1] if cau else ''


def chay(now, pid, tok):
    """Trả về (có lỗi không, các tập đã đến giờ bình luận mà video chưa lên)."""
    so, hong, cho = d.doc_json(tep('da-binh-luan.json'), {}), False, []

    def luu(tap, **o):
        so[tap] = o
        d.ghi_json(tep('da-binh-luan.json'), so)

    for tap, h in sorted(d.doc_json(tep('da-hen.json'), {}).items(), key=lambda x: x[1]['gio']):
        cu, gio, vid = so.get(tap, {}), datetime.fromisoformat(h['gio']), h.get('video_id')
        if not con_cho(so, tap, h) or not gio_binh_luan(tap, h) <= now <= gio + QUA_HAN: continue
        try:
            cau = cau_hoi(tap)
            if not cau:
                print('[BỎ QUA] %s: không có câu hỏi' % tap)
                luu(tap, tinh_trang='bo-qua', ly_do='không có câu hỏi')
                continue
            if not d.lay(vid, tok, fields='published').get('published'):
                print('[CHỜ] %s: video chưa lên sóng' % tap)
                cho.append(tap)
                continue
            # Đọc bình luận đang có trước. Không đọc được thì không gửi, để khỏi trùng
            co = [c for c in d.lay(vid + '/comments', tok, fields='id,message,from', filter='stream', limit=100).get('data', [])
                  if (c.get('from') or {}).get('id') == pid and d.gon(c.get('message')) == d.gon(cau)]
            ma = co[0]['id'] if co else d.goi(d.API + vid + '/comments', tok, {'message': cau}).get('id')
            luu(tap, tinh_trang='da-binh-luan', binh_luan_id=ma, cau=cau)
            print('[%s] %s: %s' % ('ĐÃ CÓ' if co else 'ĐÃ BÌNH LUẬN', tap, cau))
        except d.TuChoi as e:
            hong = True
            luu(tap, tinh_trang='loi', lan_loi=cu.get('lan_loi', 0) + 1, loi=str(e))
            print('[LỖI] %s: %s' % (tap, e))
        except d.KhongRo as e:   # lượt sau đọc bình luận trên page trước rồi mới quyết
            hong = True
            print('[KHÔNG RÕ] %s: %s' % (tap, e))
    return hong, cho


def gio_ke(now, toi_da):
    so = d.doc_json(tep('da-binh-luan.json'), {})
    ds = [gio_binh_luan(t, h) for t, h in d.doc_json(tep('da-hen.json'), {}).items() if con_cho(so, t, h)]
    return min((g for g in ds if now < g <= now + toi_da), default=None)


def con_viec(now):
    so = d.doc_json(tep('da-binh-luan.json'), {})
    return any(con_cho(so, t, h) and now <= datetime.fromisoformat(h['gio']) + QUA_HAN
               for t, h in d.doc_json(tep('da-hen.json'), {}).items())


def lay_moi():   # trong lúc chờ có thể có tập mới được hẹn
    if subprocess.run(['git', 'pull', '-q', '--ff-only'], cwd=d.GOC, capture_output=True).returncode:
        print('[CHÚ Ý] không lấy được bản mới, dùng bản đang có')


def chinh(pid, tok, toi_da, gio=lambda: datetime.now(d.VN), ngu=time.sleep, keo=lay_moi):
    hong, cho = chay(gio(), pid, tok)
    g = gio_ke(gio(), toi_da)
    if not cho and not g: return int(hong)
    if not cho:
        print('Chờ đến %s' % g.isoformat(), flush=True)
        ngu((g - gio()).total_seconds() + 1)
        keo()
    for _ in range(10):   # video có thể lên chậm vài phút sau giờ hẹn
        h, cho = chay(gio(), pid, tok)
        hong = hong or h
        if not cho: break
        ngu(120)
    return int(hong)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if sys.argv[1:] == ['con-viec']:
        print('co' if con_viec(datetime.now(d.VN)) else 'khong')
        sys.exit()
    pid, tok = (os.environ.get(k, '').strip() for k in ('FB_PAGE_ID_XOM_NO', 'FB_PAGE_TOKEN_XOM_NO'))
    if not pid or not tok: sys.exit('Thiếu secret FB_PAGE_ID_XOM_NO hoặc FB_PAGE_TOKEN_XOM_NO')
    sys.exit(chinh(pid, tok, timedelta(minutes=int(os.environ.get('CHO_PHUT', '0')))))
