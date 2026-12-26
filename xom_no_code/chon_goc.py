"""chon_goc.py <thư mục khung thử (dung.js ... goc)> <ra: tập_goc.json>: chọn góc cho từng cảnh để không hai cảnh nào trùng hình.
Phạt nặng cặp có độ khác < NG, phạt dùng lại cùng một góc, phạt nhẹ góc cắt mạnh. In các cặp vẫn còn quá gần (phải vẽ tay)."""
import sys, json, random, numpy as np
D, ra = sys.argv[1:3]; V = json.load(open(D + '/ds.json')); NG = 13.
for c in V: c['v'] = [v for v in c['v'] if v not in c.get('cat', [])]      # góc cắt mất đầu người thì không bao giờ chọn
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from scipy.spatial.distance import cdist
n = len(V); O = [(i, a) for i, c in enumerate(V) for a in range(len(c['v']))]; DAU = np.cumsum([0] + [len(c['v']) for c in V]); SC = np.array([i for i, _ in O])
def doc(o): i, a = o; return np.asarray(Image.open(f"{D}/{V[i]['j']}_{V[i]['v'][a]}.png").convert('RGB').reduce(2), np.float32)[2:42, 3:93].reshape(-1)
with ThreadPoolExecutor(4) as X: R = np.stack(list(X.map(doc, O)))
KH = np.array_split(np.arange(len(O)), 24)
with ThreadPoolExecutor(4) as X: B = np.concatenate(list(X.map(lambda k: (cdist(R[k], R, 'cityblock') / R.shape[1]).astype(np.float32), KH)))
gia = {'rong': {0: 0, 3: 5, 12: 5, 15: 4, 4: .8, 10: 2.2, 11: 2.2, 9: 2.5, 13: 1.2, 14: 1.2, 7: 4, 5: 4}, 'mat': {}, 'bang': {}, 'dt': {}, 'ban': {}}
VV = np.array([V[i]['v'][a] for i, a in O]); LO = np.array([V[i]['loai'] for i, _ in O]); HO = np.array([V[i].get('ho') or f'#{i}' for i, _ in O])
LAI = ((VV >= 20) & (VV < 40)) | (VV >= 60)      # dựng lại hẳn; 40–59 chỉ là góc máy
G0 = np.array([gia[l].get(v, .5 if v else 0) for l, v in zip(LO, VV)], float) + np.where((LO == 'rong') & LAI, 8., 0)   # dựng lại góc khác chỉ khi thật cần: hình gốc vẽ đúng lời kể nhất
XET = (VV != 0) | (LO != 'rong')
def phat(i, sel, cot=slice(None)):      # phạt của mọi góc của cảnh i, khi các cảnh khác đang chọn sel (chỉ số chung)
    r = np.arange(DAU[i], DAU[i + 1]); j = np.arange(n); d = B[np.ix_(r, sel)].astype(float); ng = NG + 6. * (np.abs(j - i) == 1)
    e = np.where(d < ng, (ng - d) ** 2 * np.where(d < NG, 1, .15), 0)
    e = e + 16. * ((HO[sel] == HO[r[0]]) & ~LAI[sel])[None] * (~LAI[r])[:, None]      # cùng nơi, cùng người: đổi góc máy chưa đủ, ưu tiên dựng lại góc khác hẳn
    e = e + ((LO[sel] == LO[r[0]])[None] & (VV[sel][None] == VV[r][:, None]) & XET[r][:, None]) * (14. / np.where(np.abs(i - j) < 12, 1, 2))
    e[:, i] = 0; return G0[r] + e.sum(1)
random.seed(3); best = None
for lan in range(12):
    sel = DAU[:-1].copy()
    if lan >= 6: sel = np.array([random.randrange(DAU[i], DAU[i + 1]) for i in range(n)])
    for vong in range(14):
        doi = 0
        for i in random.sample(range(n), n):
            P = phat(i, sel); a = int(np.argmin(P))
            if P[a] < P[sel[i] - DAU[i]] - 1e-6: sel[i] = DAU[i] + a; doi = 1
        if not doi: break
    T = sum(phat(i, sel)[sel[i] - DAU[i]] for i in range(n))
    if best is None or T < best[0]: best = (T, [int(x - y) for x, y in zip(sel, DAU)])
M = {(i, j): B[DAU[i]:DAU[i + 1], DAU[j]:DAU[j + 1]] for i in range(n) for j in range(i)}; print('điểm phạt:', round(best[0], 1))
s = best[1]; json.dump([V[i]['v'][s[i]] for i in range(n)], open(ra, 'w'))
gan = sorted((round(float(M[i, j][s[i], s[j]]), 1), V[j]['cum'], V[i]['cum']) for i, j in M if M[i, j][s[i], s[j]] < 11)
print('góc:', ' '.join(f"{V[i]['loai'][0]}{V[i]['v'][s[i]]}" for i in range(n))); print('còn quá gần:', len(gan)); [print('  ', *g) for g in gan]
H = {}
for i, c in enumerate(V):
    if c.get('ho') and not 20 <= c['v'][s[i]] < 40 and c['v'][s[i]] < 60: H.setdefault(c['ho'], []).append(c['cum'])
print('cùng nơi, cùng người, cùng chữ (nên thay hình bằng tay):'); [print('  ', k[:46], '→', ' / '.join(x)) for k, x in H.items() if len(x) > 1]
