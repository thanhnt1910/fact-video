"""Đọc chỉ số phân phối của vài reels trên page Nếp Xưa (CHỈ ĐỌC). Không in khóa."""
import json, os, sys, urllib.parse
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nhan_ai_fb as n
TM = 'ke-hoach/dang-fb/'
POST = ['post_media_view', 'post_total_media_view_unique', 'post_video_avg_time_watched', 'post_video_view_time', 'post_video_complete_views_organic', 'post_clicks']
VIDEO = ['blue_reels_play_count', 'fb_reels_total_plays', 'post_impressions_unique', 'post_video_avg_time_watched', 'post_video_view_time', 'post_video_followers', 'post_video_retention_graph']


def rut(r):
    if 'loi' in r: return r['loi']
    return [{'ten': d.get('name'), 'ky': d.get('period'), 'gia_tri': [{k: v for k, v in x.items() if k != 'end_time'} for x in d.get('values', [])] or d.get('total_value')} for d in r.get('data', [])] or 'trống'


if __name__ == '__main__':
    pid, tok = os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip()
    q = n.goi('debug_token', tok, input_token=tok).get('data', {})
    o = {'luc': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'quyen': sorted(q.get('scopes') or []), 'video': {}}
    for v in json.load(open(TM + 'insights.json', encoding='utf-8'))['video']:
        b = '%s_%s' % (pid, n.goi(v, tok, fields='post_id').get('post_id')); k = o['video'][v] = {}
        for m in POST: k[m] = rut(n.goi(b + '/insights', tok, metric=m))
        for m in POST[:2]: k[m + ' theo người theo dõi'] = rut(n.goi(b + '/insights', tok, metric=m, breakdown='is_from_followers'))
        for m in VIDEO: k['video ' + m] = rut(n.goi(v + '/video_insights', tok, metric=m))
    for m in ('page_media_view', 'page_total_media_view_unique'): o['trang ' + m] = rut(n.goi(pid + '/insights', tok, metric=m, period='day', breakdown='is_from_followers', since='2026-12-22', until='2026-12-30'))
    t = json.dumps(o, ensure_ascii=False, indent=1); assert tok not in t
    open(TM + 'ket-qua-insights.json', 'w', encoding='utf-8').write(t)
