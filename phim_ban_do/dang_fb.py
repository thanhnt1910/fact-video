"""Đăng Reels lên Page Facebook. Đọc cấu hình ke-hoach/dang-fb/dang.json.
{"tap": "phong-tuc-short/tap-26-...", "che_do": "DRAFT" | "SCHEDULED" | "PUBLISHED", "gio": "2026-12-23T19:30:00+07:00"}
Token lấy từ biến môi trường FB_PAGE_ID, FB_PAGE_TOKEN; không in ra nhật ký."""
import os, re, json, sys, urllib.request, urllib.parse, urllib.error
from datetime import datetime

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

if cfg.get('kiem_lich'):
    F = 'id,message,scheduled_publish_time,is_published,created_time'
    res = {'bai_dang_hen_gio': get(PID + '/scheduled_posts', fields=F, limit=25),
           'reels': get(PID + '/video_reels', fields='id,status,published,created_time', limit=10),
           'video_chua_dang': get(PID + '/videos', fields='id,title,published,scheduled_publish_time,created_time', type='uploaded', limit=10)}
    if cfg.get('liet_ke'): res['tat_ca_video'] = get(PID + '/videos', fields='id,title,description,published,created_time,scheduled_publish_time', type='uploaded', limit=100)
    if cfg.get('kiem_video'): res['video'] = get(cfg['kiem_video'], fields='status,published,created_time,length')
    ghi(res); sys.exit(0)

md = open(os.path.join(tap, 'bo-dang-bai.md'), encoding='utf-8').read()
def truong(ten):
    m = re.search(r'\*\*' + ten + r':\*\*\s*(.+)', md); return m.group(1).strip() if m else ''
title, mota, tag = truong('Tiêu đề'), truong('Mô tả'), truong('Hashtag')
desc = (title + '\n\n' + mota + '\n\n' + tag).strip()
out['tieu_de'] = title
video = os.path.join(tap, 'video.mp4'); size = os.path.getsize(video)
out['dung_luong_MB'] = round(size / 1e6, 1)

s = post(API + PID + '/video_reels', {'upload_phase': 'start', 'access_token': TOK})
out['buoc1_start'] = {k: s.get(k) for k in ('video_id', 'loi')}
if 'video_id' not in s: luu(); sys.exit(1)
vid, url = s['video_id'], s['upload_url']
u = post(url, headers={'Authorization': 'OAuth ' + TOK, 'offset': '0', 'file_size': str(size)}, raw=open(video, 'rb').read())
out['buoc2_upload'] = u
if not u.get('success'): luu(); sys.exit(1)
f = {'upload_phase': 'finish', 'video_id': vid, 'video_state': mode, 'description': desc, 'title': title, 'access_token': TOK}
if mode == 'SCHEDULED':
    f['scheduled_publish_time'] = int(datetime.fromisoformat(cfg['gio']).timestamp())
    out['gio_hen'] = cfg['gio']
r = post(API + PID + '/video_reels', f)
out['buoc3_finish'] = r
out['trang_thai'] = get(vid, fields='status')
luu()
