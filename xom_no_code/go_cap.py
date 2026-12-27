"""go_cap.py <tập…>: bước cuối, chạy sau doi_trung.py và doi_gan.py. Lấy đúng thước đo của kiem_canh.py (như do_truoc.py) rồi gỡ từng cặp còn trùng (dưới 9):
đổi góc một cảnh sang góc khác xa mọi cảnh còn lại nhất. Ưu tiên góc thấy mặt, không cụt đầu, không cắt chữ; hết cách mới dùng góc cắt chữ biển hiệu. Cảnh đã khóa trong goc_khoa.json đổi sau cùng."""
import sys, os, json, numpy as np
from PIL import Image
O = os.environ.get('XN_TAM', 'output/_tap'); XAU = {15, 20, 21, 22, 23, 25, 27, 28, 29, 31, 32, 33, 60, 61, 62, 63}; KH = json.load(open('xom_no_code/goc_khoa.json')) if os.path.exists('xom_no_code/goc_khoa.json') else {}
D = [(dy, dx) for dy in (-2, 0, 2) for dx in (-3, 0, 3)]
def khac(x, y): return min(np.abs(x[2 + a:42 + a, 3 + b:93 + b] - y[2:42, 3:93]).mean() for a, b in D)
for t in sys.argv[1:]:
    V = json.load(open(f'{O}/{t}/goc/ds.json')); f = f'xom_no_code/{t}_goc.json'; G = json.load(open(f)); doi = []; bo = set()
    def anh(i, g): return np.asarray(Image.open(f"{O}/{t}/goc/{V[i]['j']}_{g}.png").convert('RGB').resize((96, 54), Image.BOX), np.float32)[:44]
    R = [anh(i, g or 0) for i, g in enumerate(G)]
    def gan(i, a): return min((khac(a, R[j]), j) for j in range(len(V)) if j != i)
    for _ in range(12):
        cap = [(khac(R[i], R[j]), j, i) for i in range(len(V)) for j in range(i) if R[i].std() > 6 and (j, i) not in bo]; cap = [c for c in cap if c[0] < 9]
        if not cap: break
        d0, j, i = min(cap); tot = None
        for muc in (0, 1, 2):
            for k in sorted((i, j), key=lambda q: KH.get(t, {}).get(V[q]['cum']) == G[q]):
                x = V[k]; cat = set(x.get('cat', [])); chu = set(x.get('chuCat', []))
                for g in x['v']:
                    m = 0 if g not in XAU and g not in cat and not (x['loai'] == 'rong' and g in (3, 5, 7)) else 1 if g not in XAU and g in chu else 2 if g in (21, 28) else 9
                    if m != muc or g == G[k]: continue
                    a = anh(k, g); d = gan(k, a)[0]
                    if a.std() > 6 and d >= 9.3 and (tot is None or d > tot[0] + .5): tot = (d, k, g, a)
            if tot: break
        if not tot: bo.add((j, i)); continue
        d, k, g, a = tot; doi.append(f"{V[k]['cum']}@{round(V[k]['t'])}:{G[k]}→{g}"); G[k] = g; R[k] = a
    json.dump(G, open(f + '.t', 'w')); os.replace(f + '.t', f); print(t, 'gỡ', len(doi), doi, '| không gỡ được', [f"{V[a]['cum']}@{round(V[a]['t'])}/{V[b]['cum']}@{round(V[b]['t'])}" for a, b in bo])
