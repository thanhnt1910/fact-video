"""Gắn link tiếp thị liên kết Shopee dưới Reels Nếp Xưa đã đủ views. Mỗi tập một link, một bình luận.
Việc (biến VIEC, hoặc "viec" trong ke-hoach/shopee/chay.json):
  kiem  chỉ đọc: token có đọc được views không, đã có khóa Shopee chưa
  tim   tìm sản phẩm theo "Gợi ý sản phẩm" trong bo-dang-bai.md, ghi de-xuat.json và de-xuat.md để chủ kênh chọn
  link  tạo link ngắn cho sản phẩm đã duyệt trong san-pham.json mà chưa có link
  gan   bình luận link cho video đủ views. cau-hinh.json "bat": false thì chỉ in ra, không gửi gì
san-pham.json: {"<tap>": {"ten": "Nón lá", "link_goc": "https://shopee.vn/...", "link": "https://s.shopee.vn/...", "duyet": true}}
"duyet": true chỉ ghi khi chủ kênh đã duyệt đúng sản phẩm đó. Không dùng API thì điền tay "link" lấy từ trang Shopee Affiliate.
Khóa lấy từ biến môi trường FB_PAGE_ID, FB_PAGE_TOKEN, SHOPEE_APP_ID, SHOPEE_APP_SECRET; không in ra nhật ký."""
import glob, hashlib, json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from binh_luan_fb import HEN, KhongRo, TuChoi, doc, goi, gon

TM = 'ke-hoach/shopee/'
CAU_HINH, SAN_PHAM, SO, DE_XUAT = TM + 'cau-hinh.json', TM + 'san-pham.json', TM + 'da-gan.json', TM + 'de-xuat.json'
API_SHOPEE = 'https://open-api.affiliate.shopee.vn/graphql'
MAY_CHU = ('s.shopee.vn', 'shope.ee', 'shopee.vn')
VN = timezone(timedelta(hours=7))


def ghi(f, o):
    with open(f + '.tmp', 'w', encoding='utf-8') as t: json.dump(o, t, ensure_ascii=False, indent=1); t.write('\n')
    os.replace(f + '.tmp', f)


def thoi(s): return datetime.strptime(s, '%Y-%m-%dT%H:%M:%S%z')


# ---- tập và gợi ý sản phẩm
def bai(tap): return open(os.path.join(tap, 'bo-dang-bai.md'), encoding='utf-8').read()


def tieu_de(tap):
    m = re.search(r'\*\*Tiêu đề:\*\*\s*(.+)', bai(tap)); return gon(m.group(1)) if m else ''


def goi_y(tap):
    """[(tên, từ khóa)]. Dòng không ghi từ khóa thì dùng tên sản phẩm làm từ khóa."""
    m = re.search(r'\*\*Gợi ý sản phẩm[^\n]*\n((?:[ \t]*(?:\d+\.|-)[^\n]*\n?)+)', bai(tap))
    ra = []
    for d in (m.group(1).splitlines() if m else []):
        d = re.sub(r'^\s*(?:\d+\.|-)\s*', '', d).strip()
        k = re.search(r'từ khóa "([^"]+)"', d)
        ten = re.split(r',\s*từ khóa|:|\(|\.\s*$|\s+hoặc\s+|/', d)[0].strip()
        if ten: ra.append((ten, k.group(1) if k else ten))
    return ra


def moi_tap(): return sorted(os.path.dirname(f) for f in glob.glob('phong-tuc-short/*/bo-dang-bai.md'))


# ---- Shopee
def shopee(query, bien, id_, khoa):
    than = json.dumps({'query': query, 'variables': bien}, ensure_ascii=False, separators=(',', ':')).encode()
    ts = str(int(time.time()))
    ky = hashlib.sha256(id_.encode() + ts.encode() + than + khoa.encode()).hexdigest()
    req = urllib.request.Request(API_SHOPEE, data=than, headers={'Content-Type': 'application/json',
          'Authorization': 'SHA256 Credential=%s, Timestamp=%s, Signature=%s' % (id_, ts, ky)})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.load(r)
    except urllib.error.HTTPError as e: raise TuChoi('Shopee HTTP %s' % e.code) from None
    except (OSError, ValueError) as e: raise KhongRo('Shopee ' + type(e).__name__) from None
    if d.get('errors'):
        e = d['errors'][0]; raise TuChoi('Shopee: %s %s' % (e.get('message'), (e.get('extensions') or {}).get('message') or ''))
    return d['data']


Q_TIM = '''query($k:String,$l:Int){productOfferV2(keyword:$k,sortType:1,page:1,limit:$l){nodes{
itemId productName productLink priceMin priceMax sales ratingStar commissionRate shopName}}}'''
Q_LINK = 'mutation($u:String!,$s:[String]){generateShortLink(input:{originUrl:$u,subIds:$s}){shortLink}}'


def so_thuc(x):
    try: return float(x)
    except (TypeError, ValueError): return 0.0


def loc(nodes, tu_khoa, ch):
    tu = set(gon(tu_khoa).lower().split()); ra = []
    for n in nodes:
        khop = len(tu & set(re.findall(r'\w+', (n.get('productName') or '').lower()))) / max(1, len(tu))
        if khop < 0.6 or so_thuc(n.get('ratingStar')) < ch['sao_tu'] or so_thuc(n.get('sales')) < ch['luot_ban_tu']: continue
        ra.append((khop + math.log10(1 + so_thuc(n['sales'])) / 5 + so_thuc(n.get('commissionRate')), n))
    return [n for _, n in sorted(ra, key=lambda x: -x[0])[:3]]


def tim(ch, id_, khoa):
    dx, sp = doc(DE_XUAT), doc(SAN_PHAM)
    for tap in moi_tap():
        if tap in dx or tap in sp: continue
        ds = []
        for ten, k in goi_y(tap):
            for n in loc(shopee(Q_TIM, {'k': k, 'l': 20}, id_, khoa)['productOfferV2']['nodes'], k, ch): ds.append({'ten': ten, 'tu_khoa': k, **n})
            time.sleep(1)
        if goi_y(tap): dx[tap] = ds; ghi(DE_XUAT, dx); print('[TÌM] %s: %d sản phẩm' % (tap, len(ds)))
    L = ['# Sản phẩm Shopee đề xuất, chờ chủ kênh chọn', '', 'Trả lời dạng "tập 78 chọn 1". Chưa chọn thì không gắn.', '']
    for tap, ds in sorted(dx.items()):
        L.append('## %s' % tap.split('/')[-1])
        L += ['%d. [%s](%s): %s đ, %s sao, đã bán %s, hoa hồng %.1f%%, shop %s' % (i, n['productName'].replace('[', '(').replace(']', ')'), n['productLink'],
              n.get('priceMin'), n.get('ratingStar'), n.get('sales'), so_thuc(n.get('commissionRate')) * 100, n.get('shopName')) for i, n in enumerate(ds, 1)] or ['Không có sản phẩm đạt mức lọc.']
        L.append('')
    open(TM + 'de-xuat.md', 'w', encoding='utf-8').write('\n'.join(L))


def tao_link(id_, khoa):
    sp = doc(SAN_PHAM)
    for tap, s in sp.items():
        if s.get('duyet') is not True or s.get('link') or not s.get('link_goc'): continue
        so_tap = re.search(r'tap-(\d+)', tap).group(1)
        s['link'] = shopee(Q_LINK, {'u': s['link_goc'], 's': ['nepxua', 'tap' + so_tap]}, id_, khoa)['generateShortLink']['shortLink']
        ghi(SAN_PHAM, sp); print('[LINK] %s' % tap); time.sleep(1)


# ---- Facebook
def nguong(tap, ch):
    """Mốc views của tập, cố định trong khoảng cấu hình, mỗi tập một số."""
    n = int(hashlib.sha256(('views|' + tap).encode()).hexdigest(), 16)
    return ch['views_tu'] + n % (ch['views_den'] - ch['views_tu'] + 1)


CACH_DOC = [('views', None), ('insights', 'blue_reels_play_count'), ('insights', 'fb_reels_total_plays'), ('insights', 'total_video_views')]


def doc_views(vid, tok, cach):
    loai, m = cach
    if loai == 'views': return goi(vid, tok, fields='views').get('views')
    d = goi(vid + '/video_insights', tok, metric=m).get('data', [])
    return d[0]['values'][0]['value'] if d else None


def views(vid, tok):
    for c in CACH_DOC:
        try: v = doc_views(vid, tok, c)
        except TuChoi: continue
        if isinstance(v, (int, float)): return int(v)
    return None


def reels(pid, tok): return goi(pid + '/video_reels', tok, fields='id,description,published,created_time,status', limit=50).get('data', [])


def gio_len(r): return thoi(((r.get('status') or {}).get('publishing_phase') or {}).get('publish_time') or r['created_time'])


def ghep(ds, taps):
    """{tap: reel mới nhất}. Ghép theo dòng đầu bài đăng nên video đăng tay hoặc đăng lại vẫn nhận ra; không được thì theo sổ hẹn."""
    ten, hen = {tieu_de(t): t for t in taps if tieu_de(t)}, {h.get('video_id'): t for t, h in doc(HEN).items()}
    ra = {}
    for r in ds:
        t = ten.get(gon((r.get('description') or '').split('\n')[0])) or hen.get(r['id'])
        if t in taps and r.get('published') and (t not in ra or gio_len(r) > gio_len(ra[t])): ra[t] = r
    return ra


def loi_binh(tap, s, ch):
    """Lời kêu gọi ủng hộ, mẫu lấy theo số tập. Mẫu nào cũng phải có {link} và nói rõ page nhận hoa hồng."""
    for m in ch['mau']: assert '{link}' in m and 'hoa hồng' in m, 'Mẫu thiếu {link} hoặc chữ "hoa hồng": ' + m
    m = ch['mau'][int(re.search(r'tap-(\d+)', tap).group(1)) % len(ch['mau'])]
    return m.replace('{ten}', s['ten'][0].lower() + s['ten'][1:]).replace('{link}', s['link'])


def co_link(t): return any('://%s/' % h in (t or '') for h in MAY_CHU)


def hop_le(s):
    return s.get('duyet') is True and bool(s.get('ten')) and (s.get('link') or '').startswith('https://') and urllib.parse.urlparse(s['link']).hostname in MAY_CHU


def gan(now, pid, tok, ch):
    sp, so, bat = doc(SAN_PHAM), doc(SO), ch.get('bat') is True
    taps = [t for t, s in sp.items() if hop_le(s) and so.get(t, {}).get('tinh_trang') != 'da-gan' and so.get(t, {}).get('lan_loi', 0) < 3]
    print('%s; %d tập có link đã duyệt, chưa gắn' % ('ĐANG BẬT' if bat else 'ĐANG TẮT, chỉ xem thử', len(taps)))
    if not taps: return 0
    nay = sum(1 for s in so.values() if s.get('luc') and datetime.fromisoformat(s['luc']).astimezone(VN).date() == now.astimezone(VN).date())
    for tap, r in sorted(ghep(reels(pid, tok), taps).items(), key=lambda x: gio_len(x[1]), reverse=True):
        tuoi, moc = now - gio_len(r), nguong(tap, ch)
        if not timedelta(minutes=ch['cho_phut']) <= tuoi <= timedelta(days=ch['tuoi_toi_da_ngay']): continue
        v = views(r['id'], tok)
        print('%s: %s views, mốc %d' % (tap, v, moc))
        if v is None or v < moc: continue
        if nay >= ch['toi_da_ngay']: print('Hôm nay đã đủ %d link' % nay); return 0
        if not bat: print('[XEM THỬ] sẽ bình luận: %s' % loi_binh(tap, sp[tap], ch).replace('\n', ' | ')); continue
        try:   # đọc bình luận trước khi gửi; không đọc được thì không gửi, để khỏi trùng
            co = [c for c in goi(r['id'] + '/comments', tok, fields='id,message,from', filter='stream', limit=100).get('data', [])
                  if co_link(c.get('message')) and (c.get('from') or {}).get('id') == pid]
            b = co[0]['id'] if co else goi(r['id'] + '/comments', tok, {'message': loi_binh(tap, sp[tap], ch)}).get('id')
        except TuChoi as e:
            so[tap] = {'tinh_trang': 'loi', 'lan_loi': so.get(tap, {}).get('lan_loi', 0) + 1, 'loi': str(e)}; ghi(SO, so)
            print('[LỖI] %s: %s' % (tap, e)); return 1
        so[tap] = {'tinh_trang': 'da-gan', 'video_id': r['id'], 'binh_luan_id': b, 'views_luc_gan': v, 'luc': now.isoformat(timespec='seconds')}
        ghi(SO, so); print('[ĐÃ GẮN] %s' % tap)
        return 0   # mỗi lượt chạy chỉ gắn một link
    return 0


def kiem(pid, tok, id_, khoa):
    o = {'luc': datetime.now(VN).isoformat(timespec='seconds'), 'co_khoa_shopee': bool(id_ and khoa), 'video': []}
    for r in reels(pid, tok)[:25]:
        d = {'id': r['id'], 'bai': (r.get('description') or '').split('\n')[0], 'len_luc': gio_len(r).astimezone(VN).isoformat()}
        for c in CACH_DOC:
            try: d[c[1] or c[0]] = doc_views(r['id'], tok, c)
            except (TuChoi, KhongRo) as e: d[c[1] or c[0]] = 'lỗi: ' + str(e)[:160]
        try: d['page_binh_luan'] = [{'loi': c.get('message'), 'luc': c.get('created_time')} for c in goi(r['id'] + '/comments', tok, fields='message,from,created_time', filter='stream', limit=100).get('data', []) if (c.get('from') or {}).get('id') == pid]
        except (TuChoi, KhongRo) as e: d['page_binh_luan'] = 'lỗi: ' + str(e)[:160]
        o['video'].append(d)
    # So từng thuộc tính của vài video (chỉ đọc, không lấy tên hay lời người xem)
    F_V = 'post_id privacy published embeddable is_crosspost_video is_crossposting_eligible is_instagram_eligible is_episode is_reference_only content_category content_tags custom_labels backdated_time created_time updated_time scheduled_publish_time length format{height,width,filter} icon place live_status ad_breaks premiere_living_room_status universal_video_id views title permalink_url'.split()
    F_P = 'privacy targeting feed_targeting is_hidden is_expired is_published is_eligible_for_promotion is_popular timeline_visibility status_type promotable_id instagram_eligibility application backdated_time_granularity created_time updated_time shares subscribed'.split()
    F_T = 'is_published is_unclaimed is_permanently_closed is_community_page has_transitioned_to_new_page_experience country_page_likes followers_count fan_count verification_status is_always_open is_messenger_platform_bot promotion_eligible promotion_ineligible_reason recipient page_token restrictions age_restrictions country_restrictions temporary_status content_restrictions moderation_status'.split()
    def tung(i, ff):
        ra = {}
        for f in ff:
            if f in ('page_token', 'recipient'): continue
            try: ra[f] = goi(str(i), tok, fields=f).get(f.split('{')[0])
            except (TuChoi, KhongRo) as e: ra[f] = 'lỗi: ' + str(e)[:70]
        return ra
    for v in doc(TM + 'chay.json').get('so_sanh', []):
        t = tung(v, F_V); pid_post = t.get('post_id') or ''
        o.setdefault('so_sanh', {})[v] = {'video': t, 'bai': tung('%s_%s' % (pid, pid_post) if pid_post and '_' not in str(pid_post) else pid_post or '%s_%s' % (pid, v), F_P)}
    for v in doc(TM + 'chay.json').get('nhan_ai', []):   # chỉ đọc: bài đã có nhãn AI chưa
        import urllib.request, urllib.error
        for ver in ('v25.0', 'v27.0'):
            for i in (v, '%s_%s' % (pid, v)):
                rq = urllib.request.Request('https://graph.facebook.com/%s/%s?fields=is_ai_generated,ai_info' % (ver, i) if i == v else 'https://graph.facebook.com/%s/%s?fields=is_ai_generated' % (ver, i), headers={'Authorization': 'Bearer ' + tok})
                try: k = json.load(urllib.request.urlopen(rq, timeout=30))
                except urllib.error.HTTPError as e: k = 'lỗi: ' + str(json.loads(e.read() or b'{}').get('error', {}).get('message'))[:120]
                except OSError as e: k = 'lỗi mạng ' + type(e).__name__
                o.setdefault('nhan_ai', {})[ver + ' ' + i] = k
    if doc(TM + 'chay.json').get('so_sanh'): o['trang'] = tung(pid, F_T)
    if id_ and khoa:
        try: o['shopee_tim_thu'] = len(shopee(Q_TIM, {'k': 'nón lá', 'l': 5}, id_, khoa)['productOfferV2']['nodes'])
        except (TuChoi, KhongRo) as e: o['shopee_tim_thu'] = 'lỗi: ' + str(e)[:200].replace(khoa, '***').replace(id_, '***')
    ghi(TM + 'ket-qua-kiem.json', o); print(json.dumps(o, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    e = lambda k: os.environ.get(k, '').strip()
    viec, ch = e('VIEC') or doc(TM + 'chay.json').get('viec'), doc(CAU_HINH)
    fb, sh = (e('FB_PAGE_ID'), e('FB_PAGE_TOKEN')), (e('SHOPEE_APP_ID'), e('SHOPEE_APP_SECRET'))
    if viec in ('tim', 'link') and not all(sh): sys.exit('Thiếu secret SHOPEE_APP_ID hoặc SHOPEE_APP_SECRET')
    if viec in ('gan', 'kiem') and not all(fb): sys.exit('Thiếu secret FB_PAGE_ID hoặc FB_PAGE_TOKEN')
    try:
        if viec == 'kiem': kiem(*fb, *sh)
        elif viec == 'tim': tim(ch, *sh)
        elif viec == 'link': tao_link(*sh)
        elif viec == 'gan': sys.exit(gan(datetime.now(timezone.utc), *fb, ch))
        else: sys.exit('Không rõ việc: %s' % viec)
    except (TuChoi, KhongRo) as x: sys.exit('[LỖI] %s: %s' % (type(x).__name__, x))
