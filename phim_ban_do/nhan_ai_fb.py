"""Gắn nhãn AI cho bài đã đăng hoặc đang hẹn giờ trên page Nếp Xưa. Chỉ gửi đúng một thuộc tính is_ai_generated, không đụng nội dung hay giờ hẹn.
Danh sách ở ke-hoach/dang-fb/nhan-ai.json: {"nhan": true, "tap": ["phong-tuc-short/tap-..."]}. Kết quả ghi vào ket-qua-nhan-ai.json.
So nội dung, trạng thái, giờ hẹn trước và sau; lệch hoặc bị từ chối thì dừng. Không in khóa."""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
API, TM = 'https://graph.facebook.com/v27.0/', 'ke-hoach/dang-fb/'


def goi(p, tok, data=None, **q):
    r = urllib.request.Request(API + p + ('?' + urllib.parse.urlencode(q) if q else ''), data=urllib.parse.urlencode(data).encode() if data else None, headers={'Authorization': 'Bearer ' + tok})
    try:
        with urllib.request.urlopen(r, timeout=60) as f: return json.load(f)
    except urllib.error.HTTPError as e:
        try: m = json.load(e)['error']['message']
        except Exception: m = ''
        return {'loi': ('HTTP %s %s' % (e.code, m)).replace(tok, '***')[:300]}
    except OSError as e: return {'loi': 'mạng ' + type(e).__name__}



def chay(pid, tok, cfg, hen, G=None):
    g = G or goi; kq = []
    ds = g(pid + '/scheduled_posts', tok, fields='id,message', limit=50).get('data', [])
    for tap in cfg['tap']:
        vid = hen[tap]['video_id']; k = {'tap': tap}; kq.append(k)
        v = g(vid, tok, fields='post_id,description,published')
        if 'loi' in v: k['loi'] = v['loi']; return kq, 1
        b = str(v.get('post_id') or '')
        if not b:
            khop = [p['id'] for p in ds if p.get('message') and ' '.join(p['message'].split()) == ' '.join((v.get('description') or '').split())]
            if len(khop) != 1: k['loi'] = 'không tìm được đúng một bài (%d)' % len(khop); return kq, 1
            b = khop[0]
        k['bai'] = b = b if '_' in b else pid + '_' + b
        truoc = g(b, tok, fields='message,is_published,scheduled_publish_time,is_hidden')
        if 'loi' in truoc: k['loi'] = 'đọc trước: ' + truoc['loi']; return kq, 1
        k['gio_hen'], k['da_dang'] = truoc.get('scheduled_publish_time'), truoc.get('is_published')
        # giá trị sai kiểu: Facebook phải từ chối, chứng tỏ có nhận thuộc tính này chứ không lờ đi
        if tap == cfg['tap'][0]: k['thu_gia_tri_sai'] = g(b, tok, {'is_ai_generated': 'khong-phai-dung-sai'})
        r = k['gan'] = g(b, tok, {'is_ai_generated': 'true' if cfg['nhan'] else 'false'})
        sau = g(b, tok, fields='message,is_published,scheduled_publish_time,is_hidden')
        k['giu_nguyen'] = {x: sau.get(x) for x in truoc} == truoc
        if 'loi' in r or not k['giu_nguyen']: return kq, 1
    return kq, 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    pid, tok = os.environ['FB_PAGE_ID'].strip(), os.environ['FB_PAGE_TOKEN'].strip()
    kq, ma = chay(pid, tok, json.load(open(TM + 'nhan-ai.json', encoding='utf-8')), json.load(open(TM + 'da-hen.json', encoding='utf-8')))
    o = {'luc': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'ket_qua': kq}
    json.dump(o, open(TM + 'ket-qua-nhan-ai.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(o, ensure_ascii=False, indent=1)); sys.exit(ma)
