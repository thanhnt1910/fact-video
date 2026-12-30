"""Đăng Reels lên Page Facebook. Đọc cấu hình ke-hoach/dang-fb/dang.json.
{"tap": "phong-tuc-short/tap-26-...", "che_do": "DRAFT" | "SCHEDULED" | "PUBLISHED", "gio": "2026-12-23T19:30:00+07:00"}
Hẹn nhiều tập một lượt: {"hen": [{"tap": "...", "gio": "2026-12-24T12:00:00+07:00", "duyet": true}, ...], "xem_truoc": true}
"duyet": true chỉ ghi khi chủ kênh đã duyệt đúng tập đó. "xem_truoc": true thì chỉ kiểm, không gửi.
Sổ đã hẹn: ke-hoach/dang-fb/da-hen.json (chống đăng trùng; tập "khong-ro" phải xem tay trên Page).
Token lấy từ biến môi trường FB_PAGE_ID, FB_PAGE_TOKEN; không in ra nhật ký."""
import os, re, json, sys, uuid, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timedelta, timezone

API = 'https://graph.facebook.com/v25.0/'
PID, TOK = os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip()
cfg = json.load(open('ke-hoach/dang-fb/dang.json'))
tap, mode = cfg.get('tap'), cfg.get('che_do', 'DRAFT').upper()
assert mode in ('DRAFT', 'SCHEDULED', 'PUBLISHED')
out = {'tap': tap, 'che_do': mode}

def sach(o):
    # Không bao giờ ghi token: bỏ khối paging (Facebook nhét access_token vào link trang kế) và che mọi chuỗi còn chứa token
    if isinstance(o, dict): return {k: sach(v) for k, v in o.items() if k not in ('paging', 'access_token')}
    if isinstance(o, list): return [sach(v) for v in o]
    if isinstance(o, str): return re.sub(r'(access_token=)[^&\s"]+', r'\1***', o.replace(TOK, '***'))
    return o

def ghi(o):
    t = json.dumps(sach(o), ensure_ascii=False, indent=1)
    assert TOK not in t and 'access_token=EAA' not in t
    open('ke-hoach/dang-fb/ket-qua-dang.json', 'w').write(t); print(t)

def post(url, data=None, headers=None, raw=None):
    body = raw if raw is not None else urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(url, data=body, headers=headers or {}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=300) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: return {'loi': json.load(e).get('error', {}).get('message', str(e.code))}
        except Exception: return {'loi': 'HTTP %s' % e.code}

def get(path, **q):
    q['access_token'] = TOK
    try:
        with urllib.request.urlopen(API + path + '?' + urllib.parse.urlencode(q), timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        try: return {'loi': json.load(e).get('error', {}).get('message', str(e.code))}
        except Exception: return {'loi': 'HTTP %s' % e.code}

def luu():
    ghi(out)

SO = 'ke-hoach/dang-fb/da-hen.json'
VN = timezone(timedelta(hours=7))
TOI_DA_NGAY, CACH, SOM, MUON = 2, timedelta(hours=3), timedelta(minutes=20), timedelta(days=29)

def doc_so(): return json.load(open(SO)) if os.path.exists(SO) else {}

def ghi_so(so):
    json.dump(so, open(SO + '.tmp', 'w'), ensure_ascii=False, indent=1); os.replace(SO + '.tmp', SO)

def doc_bai(tap):
    md = open(os.path.join(tap, 'bo-dang-bai.md'), encoding='utf-8').read()
    def truong(ten):
        m = re.search(r'\*\*' + ten + r':\*\*\s*(.+)', md); return m.group(1).strip() if m else ''
    title = truong('Tiêu đề')
    return title, (title + '\n\n' + truong('Mô tả') + '\n\n' + truong('Hashtag')).strip()

def gon(t): return ' '.join((t or '').split())

def dat_bia(vid, tap):
    # Thử đặt bìa; hỏng thì chỉ báo, không làm hỏng bài đã hẹn
    f = os.path.join(tap, 'bia.jpg')
    if not os.path.exists(f): return {'loi': 'không có bia.jpg'}
    b = uuid.uuid4().hex
    raw = (f'--{b}\r\nContent-Disposition: form-data; name="is_preferred"\r\n\r\ntrue\r\n--{b}\r\nContent-Disposition: form-data; '
           f'name="source"; filename="bia.jpg"\r\nContent-Type: image/jpeg\r\n\r\n').encode() + open(f, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
    return post(API + vid + '/thumbnails', headers={'Authorization': 'Bearer ' + TOK, 'Content-Type': 'multipart/form-data; boundary=' + b}, raw=raw)

def gui(tap, mode, gio=None, truoc_finish=None):
    title, desc = doc_bai(tap); o = {'tieu_de': title}
    video = os.path.join(tap, 'video.mp4'); size = os.path.getsize(video)
    o['dung_luong_MB'] = round(size / 1e6, 1)
    s = post(API + PID + '/video_reels', {'upload_phase': 'start', 'access_token': TOK})
    o['buoc1_start'] = {k: s.get(k) for k in ('video_id', 'loi')}
    if 'video_id' not in s: return o, False
    vid = o['video_id'] = s['video_id']
    u = post(s['upload_url'], headers={'Authorization': 'OAuth ' + TOK, 'offset': '0', 'file_size': str(size)}, raw=open(video, 'rb').read())
    o['buoc2_upload'] = u
    if not u.get('success'): return o, False
    f = {'upload_phase': 'finish', 'video_id': vid, 'video_state': mode, 'description': desc, 'title': title, 'access_token': TOK}
    if mode == 'SCHEDULED':
        f['scheduled_publish_time'] = int(datetime.fromisoformat(gio).timestamp()); o['gio_hen'] = gio
    if truoc_finish: truoc_finish(vid)
    r = o['buoc3_finish'] = post(API + PID + '/video_reels', f)
    if not r.get('success'): return o, False
    o['bia'] = dat_bia(vid, tap)
    o['trang_thai'] = get(vid, fields='status')
    return o, True

def kiem_hen(bai, so, now):
    loi, tap = [], bai.get('tap', '')
    if bai.get('duyet') is not True: loi.append('chưa duyệt')
    for f in ('video.mp4', 'bo-dang-bai.md'):
        if not os.path.exists(os.path.join(tap, f)): loi.append('thiếu ' + f)
    try:
        gio = datetime.fromisoformat(bai['gio']); assert gio.tzinfo
    except Exception: return loi + ['giờ sai dạng, cần 2026-12-24T12:00:00+07:00']
    if gio < now + SOM: loi.append('giờ đăng phải cách hiện tại ít nhất 20 phút')
    if gio > now + MUON: loi.append('giờ đăng xa hơn 29 ngày')
    khac = [(k, datetime.fromisoformat(v['gio']).astimezone(VN)) for k, v in so.items()]
    if tap in so: loi.append('tập này đã có trong sổ (%s)' % so[tap]['tinh_trang'])
    if sum(g.date() == gio.astimezone(VN).date() for _, g in khac) >= TOI_DA_NGAY: loi.append('ngày này đã đủ %d bài' % TOI_DA_NGAY)
    loi += ['cách %s chưa đủ 3 giờ' % k for k, g in khac if k != tap and abs(g - gio) < CACH]
    if os.path.exists(os.path.join(tap, 'bo-dang-bai.md')) and not doc_bai(tap)[0]: loi.append('thiếu tiêu đề')
    return loi

def hen_nhieu(ds, xem_truoc):
    so, du_kien, now, kq, on = doc_so(), None, datetime.now(VN), [], None
    du_kien, hong = dict(so), False
    hop_le = []
    for b in sorted(ds, key=lambda b: b.get('gio', '')):
        loi = kiem_hen(b, du_kien, now)
        kq.append({'tap': b.get('tap'), 'gio': b.get('gio'), **({'loi': loi} if loi else {'san_sang': True})})
        if not loi:
            du_kien[b['tap']] = {'gio': b['gio'], 'tinh_trang': 'du-kien'}; hop_le.append((b, kq[-1]))
    hong = any('loi' in k for k in kq)
    if xem_truoc or hong: return kq, not hong   # có một tập lỗi thì không gửi tập nào
    on = set()
    for e in ('scheduled_posts', 'published_posts'):
        d = get(PID + '/' + e, fields='id,message', limit=100)
        if 'loi' in d: return kq + [{'loi': e + ': ' + d['loi']}], False
        on |= {gon(p.get('message')) for p in d.get('data', []) if p.get('message')}
    for b, k in hop_le:
        if gon(doc_bai(b['tap'])[1]) in on:
            k.pop('san_sang'); k['bo_qua'] = 'nội dung đã có trên Page'; continue
        def giu(vid, b=b):   # ghi sổ TRƯỚC bước cuối: mất mạng giữa chừng thì lần sau không đăng trùng
            so[b['tap']] = {'gio': b['gio'], 'tinh_trang': 'khong-ro', 'video_id': vid}; ghi_so(so)
        o, ok = gui(b['tap'], 'SCHEDULED', b['gio'], giu); k.pop('san_sang'); k.update(o)
        if ok: so[b['tap']]['tinh_trang'] = 'da-hen'; ghi_so(so)
        else: return kq, False   # lỗi thì dừng hẳn, không thử lại liên tục
    return kq, True

if cfg.get('dat_bia'):   # đặt lại bìa cho tập đã hẹn (lần đầu lỗi vì video chưa xử lý xong), rồi đọc lại lịch
    so = doc_so(); kq = {t: dat_bia(so[t]['video_id'], t) for t in cfg['dat_bia']}
    ghi({'dat_bia': kq, 'bia_hien_co': {t: [x.get('is_preferred') for x in get(so[t]['video_id'] + '/thumbnails').get('data', [])] for t in cfg['dat_bia']},
         'bai_dang_hen_gio': get(PID + '/scheduled_posts', fields='id,message,scheduled_publish_time,is_published', limit=50)})
    sys.exit(0 if all(r.get('success') for r in kq.values()) else 1)

if cfg.get('kiem_lich'):
    F = 'id,message,scheduled_publish_time,is_published,created_time'
    res = {'bai_dang_hen_gio': get(PID + '/scheduled_posts', fields=F, limit=25),
           'reels': get(PID + '/video_reels', fields='id,status,published,created_time', limit=10),
           'video_chua_dang': get(PID + '/videos', fields='id,title,published,scheduled_publish_time,created_time', type='uploaded', limit=10)}
    if cfg.get('liet_ke'): res['tat_ca_video'] = get(PID + '/videos', fields='id,title,description,published,created_time,scheduled_publish_time', type='uploaded', limit=100)
    if cfg.get('kiem_video'): res['video'] = get(cfg['kiem_video'], fields='status,published,created_time,length')
    ghi(res); sys.exit(0)

if 'hen' in cfg:
    kq, ok = hen_nhieu(cfg['hen'], bool(cfg.get('xem_truoc')))
    ghi({'xem_truoc': bool(cfg.get('xem_truoc')), 'hen': kq}); sys.exit(0 if ok else 1)

o, ok = gui(tap, mode, cfg.get('gio'))
out.update(o); luu(); sys.exit(0 if ok else 1)
