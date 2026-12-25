"""Hẹn giờ video loạt Xóm Nợ lên Page Facebook. Hướng dẫn: ke-hoach/dang-fb-xom-no/HUONG-DAN.md

Video khung ngang, dài 6-7 phút nên gửi qua /videos. Đường Reels của Nếp Xưa chỉ nhận video dọc tối đa 90 giây.
Đọc lệnh trong ke-hoach/dang-fb-xom-no/dang.json:
  {"kiem_token": true}   xem token đúng page, đủ quyền chưa
  {"kiem_lich": true}    xem các bài đang hẹn trên page
  {"xem_truoc": true, "hen": [{"tap": "s1t1", "gio": "2026-12-28T19:00:00+07:00", "duyet": true}]}
  {"xem_truoc": true, "thay": [{"tap": "s1t3", "duyet": true}]}   gửi lại file mới cho tập đang hẹn, giữ nguyên giờ
  {"bia": [{"tap": "s1t3"}]}   gửi lại ảnh bìa khi lần hẹn báo bìa lỗi
"duyet": true chỉ ghi khi chủ kênh đã duyệt đúng tập và giờ đó. "xem_truoc": true thì chỉ kiểm, không gửi.
Sổ đã hẹn: da-hen.json. Tập "khong-ro" phải xem tay trên page trước khi hẹn lại.
Token lấy từ biến môi trường, không in ra nhật ký."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
THU_MUC = GOC / 'ke-hoach' / 'dang-fb-xom-no'
TAP = GOC / 'assets' / 'xom_no'
API = 'https://graph.facebook.com/v25.0/'
API_VIDEO = 'https://graph-video.facebook.com/v25.0/'
VN = timezone(timedelta(hours=7))
TOI_DA_NGAY, CACH, SOM, MUON = 2, timedelta(hours=3), timedelta(minutes=20), timedelta(days=29)
HASHTAG = '#XomNo #FM93MHz'
QUYEN = {'pages_show_list', 'pages_read_engagement', 'pages_manage_posts'}
NGHI = 5   # giây chờ trước khi gửi lại một đoạn video bị rớt mạng


class TuChoi(Exception): pass   # Facebook trả lỗi rõ ràng: chắc chắn chưa đăng
class KhongRo(Exception): pass  # mất mạng, lỗi 5xx: có thể đã nhận


def doc_json(f, mac_dinh):
    return json.loads(f.read_text('utf-8')) if f.exists() else mac_dinh


def ghi_json(f, o):
    tam = f.with_suffix('.tmp')
    tam.write_text(json.dumps(o, ensure_ascii=False, indent=1), 'utf-8')
    os.replace(tam, f)


def goi(url, tok, data=None, tep=None, kieu=None):
    """GET nếu không có data, POST nếu có, trừ khi ghi rõ kieu (DELETE). tep = {tên trường: (tên file, loại, bytes)}."""
    dau, than = {'Authorization': 'Bearer ' + tok}, None
    if tep:
        b = uuid.uuid4().hex
        phan = [f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in data.items()]
        for k, (ten, loai, noi_dung) in tep.items():
            phan.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{ten}"\r\n'
                        f'Content-Type: {loai}\r\n\r\n'.encode() + noi_dung + b'\r\n')
        than = b''.join(phan) + f'--{b}--\r\n'.encode()
        dau['Content-Type'] = 'multipart/form-data; boundary=' + b
    elif data is not None:
        than = urllib.parse.urlencode(data).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=than, headers=dau, method=kieu), timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try: loi = json.load(e)['error']['message']
        except Exception: loi = 'HTTP %s' % e.code
        raise (KhongRo if e.code >= 500 else TuChoi)(loi.replace(tok, '***')) from None
    except (OSError, ValueError) as e:
        raise KhongRo('lỗi mạng: ' + type(e).__name__) from None


def lay(path, tok, **q):
    return goi(API + path + '?' + urllib.parse.urlencode(q), tok)


def doc_bai(tap):
    """Trả về tiêu đề và lời viết kèm video. Chủ kênh chọn kiểu ngắn như tập 1: chỉ tiêu đề và hashtag.
    Tiêu đề là dòng đầu của mục "Tiêu đề" trong bai-dang.md, các dòng sau là bản dự phòng."""
    md = (TAP / tap / 'dang' / 'bai-dang.md').read_text('utf-8-sig')
    m = re.search(r'^## Tiêu đề[ \t]*\n+(?!#)(.+)', md, re.M)
    tieu_de = m.group(1).strip() if m else ''
    return tieu_de, tieu_de + '\n' + HASHTAG


def tep_tap(tap):
    d = TAP / tap / 'dang'
    return sorted(d.glob('*.mp4')), sorted(d.glob('bia-*.jpg'))


def gon(t): return ' '.join((t or '').split())


def kiem(bai, so, now):
    loi, tap = [], str(bai.get('tap', ''))
    if not re.fullmatch(r's\d+t\d+', tap): return ['tên tập sai, cần dạng s1t1']
    if bai.get('duyet') is not True: loi.append('chưa duyệt')
    if (TAP / tap / 'dang' / 'bai-dang.md').exists():
        if not doc_bai(tap)[0]: loi.append('thiếu tiêu đề')
    else: loi.append('thiếu bai-dang.md')
    for ds, ten in zip(tep_tap(tap), ('video .mp4', 'ảnh bìa bia-*.jpg')):
        if len(ds) != 1: loi.append('cần đúng 1 %s, đang có %d' % (ten, len(ds)))
    if tap in so: loi.append('tập này đã có trong sổ (%s)' % so[tap]['tinh_trang'])
    try:
        gio = datetime.fromisoformat(bai['gio'])
        if gio.tzinfo is None: raise ValueError
    except (KeyError, TypeError, ValueError):
        return loi + ['giờ sai dạng, cần 2026-12-28T19:00:00+07:00']
    if gio < now + SOM: loi.append('giờ đăng phải cách hiện tại ít nhất 20 phút')
    if gio > now + MUON: loi.append('giờ đăng xa hơn 29 ngày')
    khac = [(k, datetime.fromisoformat(v['gio']).astimezone(VN)) for k, v in so.items() if k != tap]
    if sum(g.date() == gio.astimezone(VN).date() for _, g in khac) >= TOI_DA_NGAY:
        loi.append('ngày này đã đủ %d bài' % TOI_DA_NGAY)
    return loi + ['cách %s chưa đủ 3 giờ' % k for k, g in khac if abs(g - gio) < CACH]


def tai_video(pid, tok, video):
    """Gửi video theo từng đoạn Facebook yêu cầu. Bước này chưa tạo bài đăng nào."""
    url, co = API_VIDEO + pid + '/videos', video.stat().st_size
    r = goi(url, tok, {'upload_phase': 'start', 'file_size': co})
    phien, vid, dau, cuoi = r['upload_session_id'], r['video_id'], int(r['start_offset']), int(r['end_offset'])
    with video.open('rb') as f:
        while dau < cuoi:
            f.seek(dau)
            doan = f.read(cuoi - dau)
            for lan in range(3):   # gửi lại đúng đoạn cũ thì không sinh bài trùng
                try:
                    r = goi(url, tok, {'upload_phase': 'transfer', 'upload_session_id': phien, 'start_offset': dau},
                            {'video_file_chunk': ('doan.mp4', 'application/octet-stream', doan)})
                    break
                except KhongRo:
                    if lan == 2: raise
                    time.sleep(NGHI)
            if int(r['start_offset']) <= dau: raise KhongRo('Facebook không nhận tiếp video')
            dau, cuoi = int(r['start_offset']), int(r['end_offset'])
    if dau != co: raise KhongRo('Facebook mới nhận %d trên %d byte' % (dau, co))
    return phien, vid


def hen_mot(pid, tok, tap, gio, so, luu_so, truoc_khi_tao=lambda: None):
    (video,), (bia,) = tep_tap(tap)
    tieu_de, noi_dung = doc_bai(tap)
    phien, vid = tai_video(pid, tok, video)
    truoc_khi_tao()
    # Ghi sổ TRƯỚC bước tạo bài: mất mạng giữa chừng thì lần sau không đăng trùng
    so[tap] = {'gio': gio, 'tinh_trang': 'khong-ro', 'video_id': vid}
    luu_so()
    try:
        r = goi(API_VIDEO + pid + '/videos', tok, {
            'upload_phase': 'finish', 'upload_session_id': phien, 'title': tieu_de, 'description': noi_dung,
            'published': 'false', 'unpublished_content_type': 'SCHEDULED',
            'scheduled_publish_time': int(datetime.fromisoformat(gio).timestamp())})
        if not r.get('success'): raise KhongRo('Facebook không báo thành công')
    except TuChoi:
        del so[tap]; luu_so()   # bị từ chối rõ ràng, sửa xong hẹn lại được
        raise
    so[tap]['tinh_trang'] = 'da-hen'
    luu_so()
    kq = {'video_id': vid, 'tieu_de': tieu_de, 'dung_luong_MB': round(video.stat().st_size / 1e6, 1), 'bia': 'đã nhận'}
    kq['bia'] = gui_bia(tap, vid, tok)   # bìa hỏng thì chỉ báo, bài vẫn được hẹn
    return kq


def gui_bia(tap, vid, tok):
    (bia,) = tep_tap(tap)[1]
    try: goi(API + vid + '/thumbnails', tok, {'is_preferred': 'true'}, {'source': (bia.name, 'image/jpeg', bia.read_bytes())})
    except (TuChoi, KhongRo) as e: return 'LỖI: %s' % e
    return 'đã nhận'


def hen_nhieu(cfg, pid, tok, now):
    f = THU_MUC / 'da-hen.json'
    so = doc_json(f, {})
    du_kien, kq, hop_le = dict(so), [], []
    for b in sorted(cfg['hen'], key=lambda b: str(b.get('gio', ''))):
        loi = kiem(b, du_kien, now)
        kq.append({'tap': b.get('tap'), 'gio': b.get('gio'), **({'loi': loi} if loi else {'san_sang': True})})
        if not loi:
            du_kien[b['tap']] = {'gio': b['gio'], 'tinh_trang': 'du-kien'}
            hop_le.append((b, kq[-1]))
    hong = len(hop_le) < len(kq)
    if hong or cfg.get('xem_truoc') is not False:   # có một tập lỗi thì không gửi tập nào
        return {'xem_truoc': cfg.get('xem_truoc') is not False, 'hen': kq}, not hong
    try:
        dang_co = {gon(p.get('message')) for e in ('scheduled_posts', 'published_posts')
                   for p in lay(pid + '/' + e, tok, fields='id,message', limit=100).get('data', []) if p.get('message')}
        for b, k in hop_le:
            del k['san_sang']
            if gon(doc_bai(b['tap'])[1]) in dang_co:
                k['bo_qua'] = 'nội dung đã có trên page'
                continue
            k['loi'] = ['chưa gửi xong']
            k.update(hen_mot(pid, tok, b['tap'], b['gio'], so, lambda: ghi_json(f, so)))
            del k['loi']
    except (TuChoi, KhongRo) as e:   # lỗi thì dừng hẳn, không thử lại liên tục
        return {'xem_truoc': False, 'hen': kq, 'loi': '%s: %s' % ('Facebook từ chối' if isinstance(e, TuChoi) else 'Không rõ', e)}, False
    return {'xem_truoc': False, 'hen': kq}, True


def xem_bai_cu(tap, so, tok, now):
    """Bài đang hẹn phải còn trên page, chưa lên sóng, đúng giờ và lời viết như sổ. Trả về danh sách lỗi."""
    cu = so.get(tap, {})
    if cu.get('tinh_trang') != 'da-hen' or not cu.get('video_id'): return ['không phải tập đang hẹn trong sổ']
    loi, gio = [], datetime.fromisoformat(cu['gio'])
    if gio < now + SOM: loi.append('còn dưới 20 phút là lên sóng, không kịp thay')
    for ds, ten in zip(tep_tap(tap), ('video .mp4', 'ảnh bìa bia-*.jpg')):
        if len(ds) != 1: loi.append('cần đúng 1 %s, đang có %d' % (ten, len(ds)))
    try:
        v = lay(cu['video_id'], tok, fields='id,published,scheduled_publish_time,description')
    except TuChoi as e:
        return loi + ['không đọc được bài cũ: %s' % e]
    if v.get('published') is not False: loi.append('bài cũ không còn ở trạng thái hẹn')
    g = str(v.get('scheduled_publish_time') or '')
    try: g = int(g) if g.isdigit() else int(datetime.strptime(g, '%Y-%m-%dT%H:%M:%S%z').timestamp())
    except ValueError: g = None
    if g != int(gio.timestamp()): loi.append('giờ hẹn trên page khác sổ: %s' % v.get('scheduled_publish_time'))
    if gon(v.get('description')) != gon(doc_bai(tap)[1]): loi.append('lời viết trên page khác file: %s' % (v.get('description') or '')[:200])
    return loi


def thay_nhieu(cfg, pid, tok, now):
    """Thay file video của tập đang hẹn. Gửi xong file mới rồi mới xoá bài cũ, nên gửi hỏng thì bài cũ còn nguyên."""
    f = THU_MUC / 'da-hen.json'
    so, kq = doc_json(f, {}), []
    for b in cfg['thay']:
        tap = str(b.get('tap', ''))
        loi = [] if b.get('duyet') is True else ['chưa duyệt']
        if tap in [k['tap'] for k in kq]: loi.append('tập ghi hai lần')
        loi += xem_bai_cu(tap, so, tok, now)
        kq.append({'tap': tap, 'gio': so.get(tap, {}).get('gio'), 'video_cu': so.get(tap, {}).get('video_id'),
                   **({'loi': loi} if loi else {'san_sang': True})})
    hong, xem_truoc = any('loi' in k for k in kq), cfg.get('xem_truoc') is not False
    if hong or xem_truoc: return {'xem_truoc': xem_truoc, 'thay': kq}, not hong
    try:
        for k in kq:
            del k['san_sang']
            k['loi'] = ['chưa thay xong']

            def xoa_cu():
                if not goi(API + k['video_cu'], tok, kieu='DELETE').get('success'): raise KhongRo('chưa xoá được bài cũ')
                k['da_xoa_cu'] = True
            k.update(hen_mot(pid, tok, k['tap'], k['gio'], so, lambda: ghi_json(f, so), xoa_cu))
            del k['loi']
    except (TuChoi, KhongRo) as e:
        return {'xem_truoc': False, 'thay': kq, 'loi': '%s: %s' % ('Facebook từ chối' if isinstance(e, TuChoi) else 'Không rõ', e)}, False
    return {'xem_truoc': False, 'thay': kq}, True


def kiem_token(pid, tok):
    toi = lay('me', tok, fields='id,name')
    d = lay('debug_token', tok, input_token=tok).get('data', {})
    thieu = sorted(QUYEN - set(d.get('scopes') or []))
    kq = {'page': toi.get('name'), 'dung_page': toi.get('id') == pid, 'token_hop_le': d.get('is_valid'), 'loai': d.get('type'),
          'het_han': 'không' if d.get('expires_at') == 0 else d.get('expires_at'), 'thieu_quyen': thieu}
    return kq, bool(kq['dung_page'] and d.get('is_valid') and d.get('type') == 'PAGE' and not thieu)


def chay(cfg, moi_truong, now):
    pid, tok = (moi_truong.get(k, '').strip() for k in ('FB_PAGE_ID_XOM_NO', 'FB_PAGE_TOKEN_XOM_NO'))
    if 'hen' in cfg and cfg.get('xem_truoc') is not False:
        return hen_nhieu(cfg, pid, tok, now)   # chỉ kiểm file và giờ, không cần token
    if not pid or not tok:
        return {'loi': 'thiếu secret FB_PAGE_ID_XOM_NO hoặc FB_PAGE_TOKEN_XOM_NO'}, False
    if pid == moi_truong.get('FB_PAGE_ID_NEP_XUA', '').strip():
        return {'loi': 'FB_PAGE_ID_XOM_NO đang là page Nếp Xưa'}, False
    try:
        if cfg.get('kiem_token'): return kiem_token(pid, tok)
        if lay('me', tok, fields='id').get('id') != pid:
            return {'loi': 'token không thuộc page trong FB_PAGE_ID_XOM_NO'}, False
        if cfg.get('kiem_lich'):
            ds = lay(pid + '/scheduled_posts', tok, fields='id,message,scheduled_publish_time', limit=50).get('data', [])
            video = {}   # trạng thái từng video trong sổ: bài mới gửi có thể chưa hiện trong lịch khi Facebook còn xử lý
            for t, h in doc_json(THU_MUC / 'da-hen.json', {}).items():
                if h.get('video_id'):
                    try: video[t] = lay(h['video_id'], tok, fields='id,published,scheduled_publish_time,length,status')
                    except TuChoi as e: video[t] = {'loi': str(e)}
            return {'video': video, 'dang_hen': [{'id': p['id'], 'mo_dau': (p.get('message') or '')[:80],
                                  'gio': datetime.fromtimestamp(int(p['scheduled_publish_time']), VN).isoformat()} for p in ds]}, True
        if 'bia' in cfg:   # gửi lại ảnh bìa cho tập đã có trong sổ
            so = doc_json(THU_MUC / 'da-hen.json', {})
            kq = {b['tap']: gui_bia(b['tap'], so[b['tap']]['video_id'], tok) for b in cfg['bia']}
            return {'bia': kq}, all(v == 'đã nhận' for v in kq.values())
        if 'thay' in cfg: return thay_nhieu(cfg, pid, tok, now)
        if 'hen' in cfg: return hen_nhieu(cfg, pid, tok, now)
        return {'loi': 'dang.json không có lệnh nào: kiem_token, kiem_lich, hen, thay hoặc bia'}, False
    except (TuChoi, KhongRo) as e:
        return {'loi': str(e)}, False


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    cfg = doc_json(THU_MUC / 'dang.json', {})
    if sys.argv[1:] == ['ds-tap']:   # workflow dùng để chỉ tải video của các tập cần hẹn
        print('\n'.join(b['tap'] for b in cfg.get('hen', []) + cfg.get('thay', []) + cfg.get('bia', []) if re.fullmatch(r's\d+t\d+', str(b.get('tap', '')))))
        return 0
    kq, ok = chay(cfg, os.environ, datetime.now(VN))
    ghi_json(THU_MUC / 'ket-qua-dang.json', kq)
    print(json.dumps(kq, ensure_ascii=False, indent=1))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
