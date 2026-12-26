"""kiem_canh.py <video.mp4> [--json ra.json]: rà một video Xóm Nợ đã xuất.
Báo: (1) màn hình tối sập rồi sáng lại (mắt thấy là nháy); (2) cảnh chen dưới 3 giây rồi quay lại hình cũ;
(3) HAI CẢNH TRÙNG HÌNH trong cùng video (chủ kênh cấm, 26/12/2026); (4) đoạn hình đứng yên từ 2,5 giây.
Mã thoát 1 nếu có (1), (2) hoặc (3)."""
import sys, subprocess, json, numpy as np
f = sys.argv[1]; W, H = 96, 54
r = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-skip_loop_filter', 'all', '-i', f, '-vf', f'scale={W}:{H}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
v = np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)[:, :44]; n = len(v)                      # bỏ vùng phụ đề
m = v.mean((1, 2, 3)); dt = np.array([np.abs(v[i + 1].astype(np.int16) - v[i]).mean() for i in range(n - 1)])
toi = []
for i in range(12, n - 60):
    w = m[i - 8:i + 9]
    if m[i] == w.min() and m[i] < 45 and m[i - 8:i - 4].max() - m[i] > 12 and m[i + 5:i + 9].max() - m[i] > 12 and (not toi or i - toi[-1] > 12): toi.append(i)
nen = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(dt, 12, mode='edge'), 25), axis=1)
cat, i = [], 6
while i < n - 6:                                                                              # chuyển cảnh: cắt thẳng hoặc hòa hình tối đa 8 khung
    a, b = v[i - 5].astype(np.int16), v[i + 5].astype(np.int16)
    if np.abs(a - b).mean() > 7 and dt[i - 1:i + 2].max() > 1.6 and dt[i - 1:i + 2].max() > 3 * nen[i]:
        j = i + int(np.argmax(dt[i:i + 6])); cat.append(j + 1); i = j + 12
    else: i += 1
def cung_canh(j):                                                                             # chỉ con số/chữ ở giữa nhảy, viền và nền y nguyên, không tối đi: vẫn là một cảnh đang chạy, không phải chuyển cảnh
    d = np.abs(v[j - 4].astype(np.int16) - v[j + 4]).mean(2); return (d > 20).mean() < .16 and max(d[:4].mean(), d[-4:].mean(), d[:, :6].mean(), d[:, -6:].mean()) < 2.5 and abs(m[j - 4] - m[j + 4]) < 3
cat = [j for j in cat if not cung_canh(j)]
c = sorted(set([0] + cat + [x for x in toi if all(abs(x - y) > 10 for y in cat)] + [n])); sh = [(a, b) for a, b in zip(c, c[1:]) if b - a > 14]
K = [v[(a + b) // 2].astype(np.float32) for a, b in sh]
def khac(x, y):                                                                               # so cả khi máy quay lệch nhẹ
    return min(np.abs(x[2 + dy:42 + dy, 3 + dx:93 + dx] - y[2:42, 3:93]).mean() for dy in (-2, 0, 2) for dx in (-3, 0, 3))
g = lambda x: round(x / 24, 1); trung, chen = [], []
for i in range(len(K)):
    for j in range(i):
        if K[i].std() > 6 and khac(K[i], K[j]) < 9: trung.append((g(sh[j][0]), g(sh[i][0]))); break
for k in range(1, len(sh) - 1):
    a, b = sh[k]
    if b - a <= 72 and khac(K[k - 1], K[k + 1]) < 9 < khac(K[k], K[k - 1]): chen.append((g(a), g(b - a)))
yen, i = [], 0
while i < n - 1:
    j = i
    while j < n - 1 and dt[j] < .06: j += 1
    if j - i >= 60: yen.append((g(i), g(j - i)))
    i = max(j, i + 1)
kq = dict(video=f.split('/')[-1], dai=round(n / 24), so_canh=len(sh), nhay_toi=[g(x) for x in toi], chen_ngan=chen, trung=trung, dung_yen=yen, giay_dung=round(sum(b for _, b in yen)), chuyen_dong=round(float(np.median(dt)), 2))
if '--json' in sys.argv: json.dump(kq, open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False)
print(kq['video'], kq['dai'], 'giây', kq['so_canh'], 'cảnh, chuyển động', kq['chuyen_dong'])
print(' tối sập:', kq['nhay_toi']); print(' chen ngắn:', chen); print(' trùng cảnh (lần đầu, lần sau):', len(trung), trung); print(' đứng yên:', yen)
sys.exit(1 if toi or chen or trung else 0)
