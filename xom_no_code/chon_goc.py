"""chon_goc.py <thư mục khung thử (dung.js ... goc)> <ra: tập_goc.json>: chọn góc cho từng cảnh để không hai cảnh nào trùng hình.
Phạt nặng cặp có độ khác < NG, phạt dùng lại cùng một góc, phạt nhẹ góc cắt mạnh. In các cặp vẫn còn quá gần (phải vẽ tay)."""
import sys, json, subprocess, random, numpy as np
D, ra = sys.argv[1:3]; V = json.load(open(D + '/ds.json')); NG = 13.
raw = []
for c in V:
    K = []
    for v in c['v']:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{D}/{c['j']}_{v}.png", '-vf', 'scale=96:54:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
        K.append(np.frombuffer(r, np.uint8).reshape(54, 96, 3)[2:42, 3:93].astype(np.float32))
    raw.append(np.stack(K).reshape(len(K), -1))
n = len(V); M = {}
for i in range(n):
    for j in range(i): M[i, j] = np.array([np.abs(raw[j] - a).mean(1) for a in raw[i]])
gia = {'rong': {0: 0, 3: .6, 4: .8, 10: 2.2, 11: 2.2, 9: 2.5, 13: 1.2, 14: 1.2, 7: 1, 5: .8}, 'mat': {}, 'bang': {}, 'dt': {}, 'ban': {}}
def phat(i, a, s):
    c = V[i]; v = c['v'][a]; e = gia[c['loai']].get(v, .5 if v else 0); 
    for j in range(n):
        if j == i: continue
        d = M[i, j][a, s[j]] if i > j else M[j, i][s[j], a]
        ng = NG + (6 if abs(i - j) == 1 else 0)
        if d < ng: e += (ng - d) ** 2 * (1 if d < NG else .15)
        if c.get('ho') and c['ho'] == V[j].get('ho') and v < 20 and V[j]['v'][s[j]] < 20: e += 45      # cùng nơi, cùng người: đổi góc máy chưa đủ, ưu tiên dựng lại góc khác hẳn
        if V[j]['loai'] == c['loai'] and V[j]['v'][s[j]] == v and (v or c['loai'] != 'rong'): e += 14 / (1 if abs(i - j) < 12 else 2)
    return e
random.seed(3); best = None
for lan in range(6):
    s = [0] * n
    for vong in range(12):
        doi = 0
        for i in random.sample(range(n), n):
            P = [phat(i, a, s) for a in range(len(V[i]['v']))]; a = int(np.argmin(P))
            if P[a] < P[s[i]] - 1e-6: s[i] = a; doi = 1
        if not doi: break
    T = sum(phat(i, s[i], s) for i in range(n))
    if best is None or T < best[0]: best = (T, s[:])
s = best[1]; json.dump([V[i]['v'][s[i]] for i in range(n)], open(ra, 'w'))
gan = sorted((round(float(M[i, j][s[i], s[j]]), 1), V[j]['cum'], V[i]['cum']) for i, j in M if M[i, j][s[i], s[j]] < 11)
print('góc:', ' '.join(f"{V[i]['loai'][0]}{V[i]['v'][s[i]]}" for i in range(n))); print('còn quá gần:', len(gan)); [print('  ', *g) for g in gan]
H = {}
for i, c in enumerate(V):
    if c.get('ho') and c['v'][s[i]] < 20: H.setdefault(c['ho'], []).append(c['cum'])
print('cùng nơi, cùng người, cùng chữ (nên thay hình bằng tay):'); [print('  ', k[:46], '→', ' / '.join(x)) for k, x in H.items() if len(x) > 1]
