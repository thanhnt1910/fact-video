"""So khâu xử lý và thiết lập của các reels gần đây trên page Nếp Xưa (CHỈ ĐỌC, không đăng, không sửa). Đo cả bản video Facebook đã xử lý.
Không in khóa, không ghi link tải, không đọc bình luận."""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhan_ai_fb import goi
TM = 'ke-hoach/dang-fb/'
F_V = 'post_id,status,published,privacy,length,views,title,description,content_category,embeddable,created_time,updated_time,permalink_url,is_crosspost_video,is_instagram_eligible,format,source,from'
F_B = 'status_type,is_published,is_hidden,is_expired,timeline_visibility,privacy,targeting,feed_targeting,promotable_id,is_eligible_for_promotion,application,created_time,permalink_url,attachments{media_type,type,target},parent_id,via'


def do(url):
    """Đo file Facebook phát ra: độ dài hình, tiếng, cỡ khung, độ to, đoạn đen."""
    with tempfile.TemporaryDirectory() as d:
        f = d + '/v.mp4'
        if subprocess.run(['curl', '-sfL', '--max-time', '90', '-o', f, url]).returncode: return {'loi': 'không tải được'}
        p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,codec_name,width,height,duration,nb_frames', '-of', 'json', f], capture_output=True, text=True).stdout or '{}')
        e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-vf', 'fps=5,scale=160:-2,blackdetect=d=0.5,freezedetect=n=0.001:d=4', '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
        o = {s['codec_type']: ' '.join(str(s.get(k, '')) for k in ('codec_name', 'width', 'height', 'duration')).strip() for s in p.get('streams', [])}
        m = re.search(r'mean_volume: (\S+)', e)
        return {**o, 'MB': round(os.path.getsize(f) / 1e6, 1), 'do_to_dB': m and m.group(1), 'doan_den': e.count('black_start'), 'doan_dung_hinh': e.count('freeze_start')}


def mot(v, pid, tok, trong_reels, trong_feed, ten):
    d = goi(v, tok, fields=F_V)
    if 'loi' in d: return {'id': v, 'tap': ten.get(v), 'loi': d['loi']}
    b = '%s_%s' % (pid, d.get('post_id')); p = goi(b, tok, fields=F_B)
    st = d.get('status') or {}; a = ((p.get('attachments') or {}).get('data') or [{}])[0]
    o = {'id': v, 'tap': ten.get(v), 'views': d.get('views'), 'len_luc': (st.get('publishing_phase') or {}).get('publish_time'),
         'trang_thai': st.get('video_status'), 'tai_len': (st.get('uploading_phase') or {}).get('status'), 'byte': (st.get('uploading_phase') or {}).get('bytes_transferred'), 'xu_ly': (st.get('processing_phase') or {}).get('status'),
         'loi_xu_ly': [(st.get(k) or {}).get(x) for k in ('uploading_phase', 'processing_phase', 'publishing_phase') for x in ('error', 'errors') if (st.get(k) or {}).get(x)],
         'xuat_ban': (st.get('publishing_phase') or {}).get('publish_status'), 'ban_quyen': st.get('copyright_check_status'),
         'quyen_xem_video': (d.get('privacy') or {}).get('value'), 'quyen_xem_bai': (p.get('privacy') or {}).get('value'), 'nhung': d.get('embeddable'), 'dai': d.get('length'),
         'ban_do_phan_giai': sorted('%sx%s' % (x.get('width'), x.get('height')) for x in d.get('format') or []), 'link_reel': '/reel/' in (d.get('permalink_url') or ''), 'link_bai_reel': '/reel/' in (p.get('permalink_url') or ''),
         'trong_tab_reels': v in trong_reels, 'trong_dong_thoi_gian': b in trong_feed, 'co_tieu_de': bool(d.get('title')), 'co_mo_ta': bool(d.get('description')),
         'loai_bai': p.get('status_type'), 'dinh_kem': '%s/%s' % (a.get('media_type'), a.get('type')), 'hien': [p.get(k) for k in ('is_published', 'is_hidden', 'is_expired', 'timeline_visibility')],
         'gioi_han_nguoi_xem': [p.get('targeting'), p.get('feed_targeting')], 'ung_dung': bool(p.get('application')), 'loi_bai': p.get('loi')}
    o['ban_facebook'] = do(d['source']) if d.get('source') else {'loi': 'Facebook không trả link nguồn'}
    return o


if __name__ == '__main__':
    pid, tok = os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip()
    hen = json.load(open(TM + 'da-hen.json', encoding='utf-8')); ten = {h.get('video_id'): re.search(r'tap-(\d+)', t).group(1) for t, h in hen.items()}
    r = goi(pid + '/video_reels', tok, fields='id', limit=25); f = goi(pid + '/published_posts', tok, fields='id', limit=50)
    tr, tf = {x['id'] for x in r.get('data', [])}, {x['id'] for x in f.get('data', [])}
    ds = json.load(open(TM + 'so-api.json', encoding='utf-8'))['video']
    with ThreadPoolExecutor(4) as ex: kq = list(ex.map(lambda v: mot(v, pid, tok, tr, tf, ten), ds))
    json.dump({'luc': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'loi_danh_sach': [r.get('loi'), f.get('loi')], 'video': kq}, open(TM + 'ket-qua-so-api.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
