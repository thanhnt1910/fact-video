"""kiem_nhap.py <thư mục ảnh nháp k_<giây>.jpg>: bắt cảnh trùng TRƯỚC khi xuất video.
Mỗi cảnh một ảnh chụp (still) ở quãng giữa; so từng cặp bằng cùng thước đo với kiem_canh.py nhưng chặt hơn một chút. Mã thoát 1 nếu còn cặp trùng."""
import sys, re, glob, subprocess, numpy as np
F = sorted(((float(re.search(r'k_([\d.]+)\.jpg', f)[1]), f) for f in glob.glob(sys.argv[1] + '/**/k_*.jpg', recursive=True)))
def doc(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=96:54:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(54, 96, 3)[:44].astype(np.float32)
K = [doc(f) for _, f in F]
khac = lambda x, y: min(np.abs(x[2 + dy:42 + dy, 3 + dx:93 + dx] - y[2:42, 3:93]).mean() for dy in (-2, 0, 2) for dx in (-3, 0, 3))
r = [(round(float(khac(K[i], K[j])), 1), F[j][0], F[i][0]) for i in range(len(K)) for j in range(i)]
loi = sorted(x for x in r if x[0] < 11)
print(len(K), 'cảnh; cặp trùng (độ khác, giây trước, giây sau):', len(loi)); [print(' ', *x) for x in loi]
sys.exit(1 if loi else 0)
