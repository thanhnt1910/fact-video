# doi_trung.py <tập…>: hai cảnh cùng phông cùng khung, chỉ khác món đồ/tư thế, vẫn là "một cảnh hiện hai lần".
# Tìm các cặp ấy (trung vị độ lệch điểm ảnh rất nhỏ) rồi đổi khung máy của một cảnh, giữ nguyên hành động. Chạy sau chon_goc.
import json, os, re, sys, numpy as np
from PIL import Image
S = os.environ.get('XN_TAM', '/tmp/claude-0/s/109112141039/scratchpad/v/tap') + '/'
KHUNG = [1, 2, 4, 6, 8, 10, 11, 13, 14, 40, 41, 42, 43, 44, 45, 46, 47, 48]          # đổi khung máy của chính bức vẽ gốc
XAU = (0, 15, 20, 21, 22, 23, 25, 27, 28, 29, 31, 32, 33, 60, 61, 62, 63)
KHOA = json.load(open('xom_no_code/goc_khoa.json')) if os.path.exists('xom_no_code/goc_khoa.json') else {}
def anh(t, x, g): return np.asarray(Image.open(f"{S}{t}/goc/{x['j']}_{g}.png").convert('RGB').reduce(2), np.float32)[2:42, 3:93].reshape(-1)
def giong(a, b):
    e = np.abs(a - b); m = float(e.mean()); return m < 11.5 or (m < 28 and float(np.median(e)) <= 6)
for t in sys.argv[1:]:
    V = json.load(open(f'{S}{t}/goc/ds.json')); f = f'xom_no_code/{t}_goc.json'; G = json.load(open(f))
    for x in V: x['v'] = [v for v in x['v'] if v not in x.get('cat', [])]
    ma = open(f'xom_no_code/{t}.js').read().split('\n')      # người đang nói thì phải thấy mặt: không quay lưng, không bóng đen
    noi = {x['cum'] for x in V for l in ma if f"'{x['cum']}'" in l and '=>' in l and re.search(r'\bnoi:|NOI\(', l)}
    for x in V: x['v'] = [v for v in x['v'] if v != 25 and not (x['loai'] == 'mat' and x['cum'] in noi and v in (23, 29))]
    mat = [x['cum'] for x, g in zip(V, G) if g not in x['v']]; G = [g if g in x['v'] else 0 for x, g in zip(V, G)]      # góc cắt đầu người: trả về hình gốc rồi chọn lại
    co = [len(x["v"]) > 4 for x in V]; R = [anh(t, x, g) if g in x['v'] else None for x, g in zip(V, G)]; doi = 0; con = []
    def dem(i, a): return sum(1 for j, r in enumerate(R) if j != i and r is not None and co[j] and giong(a, r))
    for vong in range(3):
        for i in sorted(range(len(V)), key=lambda i: KHOA.get(t, {}).get(V[i]['cum']) == G[i]):      # cảnh đã chốt góc thì đổi sau cùng
            if not co[i] or R[i] is None or not dem(i, R[i]): continue
            for du in ((), (21, 28), (22, 27, 31)):      # góc thấy rõ mặt trước; hết cách mới dùng góc người nhỏ
                ds = []
                for g in (KHUNG if V[i]['loai'] == 'rong' and G[i] in KHUNG + [0] else [h for h in V[i]['v'] if (h not in XAU and not du) or h in du]):
                    if g not in V[i]['v'] or g == G[i]: continue
                    a = anh(t, V[i], g); ds.append((dem(i, a), -min(float(np.abs(a - r).mean()) for j, r in enumerate(R) if j != i and r is not None), g))
                if ds and min(ds)[0] < dem(i, R[i]) and -min(ds)[1] > (11.5 if min(ds)[0] == 0 else 9): G[i] = min(ds)[2]; R[i] = anh(t, V[i], G[i]); doi += 1
                if not dem(i, R[i]): break
    for i in range(len(V)):
        for j in range(i):
            if co[i] and co[j] and R[i] is not None and R[j] is not None and giong(R[i], R[j]): con.append(f"{V[j]['cum']}/{V[i]['cum']}")
    json.dump(G, open(f + '.t', 'w')); os.replace(f + '.t', f); print(t, 'bỏ góc cắt đầu', len(mat), 'đổi khung', doi, 'cảnh; còn giống', len(con), con)
