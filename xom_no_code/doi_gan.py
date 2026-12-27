"""doi_gan.py <tập…>: chạy sau doi_trung.py. Tìm cặp cảnh gần giống (cùng cảnh, chỉ dịch khung hoặc phóng to nhỏ chút ít; điểm so mảng từ NG trở lên) rồi tự đổi góc một cảnh trong cặp sang góc khác hẳn.
Chỉ xét cảnh người/nơi chốn (rong, mat). Cặp nào không góc nào đỡ thì in ra để vẽ tay."""
import sys, os, json, re, numpy as np, cv2
cv2.setNumThreads(1); O = os.environ.get('XN_TAM', 'output/_tap'); NG = .89
KH = [1, 2, 3, 4, 5, 7, 10, 11, 13, 14, 40, 41, 42, 43, 44, 45, 46, 47, 48]
def nho(t, x, g): return cv2.resize(cv2.imread(f"{O}/{t}/goc/{x['j']}_{g}.png"), (96, 54), interpolation=cv2.INTER_AREA)[5:42]
def mau(a): return [cv2.resize(a[5:31, 14:81], None, fx=z, fy=z, interpolation=cv2.INTER_AREA) for z in (.85, .92, 1, 1.08, 1.18)]
def diem(a, b): return max(max(float(cv2.matchTemplate(b[0], q, 5).max()) for q in a[1]), max(float(cv2.matchTemplate(a[0], q, 5).max()) for q in b[1]))
for t in sys.argv[1:]:
    V = json.load(open(f'{O}/{t}/goc/ds.json')); f = f'xom_no_code/{t}_goc.json'; G = json.load(open(f)); ma = open(f'xom_no_code/{t}.js').read().split('\n')
    noi = {x['cum'] for x in V for l in ma if f"'{x['cum']}'" in l and '=>' in l and re.search(r'\bnoi:|NOI\(', l)}
    for x in V: x['v'] = [v for v in x['v'] if v not in x.get('cat', []) and v != 25 and not (x['loai'] == 'mat' and x['cum'] in noi and v in (23, 29))]
    I = [i for i, x in enumerate(V) if x['loai'] in ('rong', 'mat', 'bang', 'ban') and len(x['v']) > 4 and G[i] in x['v']]
    def anh(i, g): a = nho(t, V[i], g); return a, mau(a)
    R = {i: anh(i, G[i]) for i in I}; doi = []
    def xau(i, a): return sorted(((diem(a, R[j]), j) for j in I if j != i), reverse=True)[:1][0]
    def nguong(i, j): return NG if V[i]['loai'] in ('rong', 'mat') and V[j]['loai'] in ('rong', 'mat') else .93      # bảng chữ dễ giống nhau vì cùng khung, chỉ bắt cặp rất gần
    cap = [(diem(R[i], R[j]), j, i) for i in I for j in I if j < i]
    for s, j, i in sorted(cap, reverse=True):
        if s < nguong(i, j) or diem(R[i], R[j]) < nguong(i, j): continue
        tot = None
        for k in (i, j):
            C = KH if V[k]['loai'] == 'rong' and G[k] in KH + [0] else [h for h in V[k]['v'] if h not in (0, 15, 20, 23, 25, 29, 32)]
            for g in C:
                if g in V[k]['v'] and g != G[k]:
                    a = anh(k, g); d = xau(k, a)[0]
                    if a[0].std() > 12 and (tot is None or d < tot[0] - .01): tot = (d, k, g, a)
            if tot and tot[0] < NG - .03: break
        if tot and tot[0] < min(NG, s - .02): _, k, g, a = tot; doi.append(f"{V[k]['cum']}@{round(V[k]['t'])}:{G[k]}→{g}"); G[k] = g; R[k] = a
    con = [(round(diem(R[i], R[j]), 2), f"{V[j]['cum']}@{round(V[j]['t'])}", f"{V[i]['cum']}@{round(V[i]['t'])}") for i in I for j in I if j < i and diem(R[i], R[j]) >= nguong(i, j)]
    json.dump(G, open(f + '.t', 'w')); os.replace(f + '.t', f); print(t, 'đổi', len(doi), doi, '| CÒN', len(con), sorted(con, reverse=True))
