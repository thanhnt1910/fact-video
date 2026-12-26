"""do_truoc.py <tập…>: dò cảnh sẽ bị kiem_canh.py báo trùng, NGAY TRÊN ẢNH NHÁP đã chọn góc (cùng thước đo, cùng ngưỡng 9), để không phải xuất rồi mới biết.
Biến XN_TAM: thư mục tạm (mặc định output/_tap). In các cặp dưới 9; mã thoát 1 nếu có."""
import sys, os, json, numpy as np
from PIL import Image
O = os.environ.get('XN_TAM', 'output/_tap'); co = 0
def khac(x, y): return min(np.abs(x[2 + dy:42 + dy, 3 + dx:93 + dx] - y[2:42, 3:93]).mean() for dy in (-2, 0, 2) for dx in (-3, 0, 3))
for t in sys.argv[1:]:
    V = json.load(open(f'{O}/{t}/goc/ds.json')); G = json.load(open(f'xom_no_code/{t}_goc.json')); K = []
    for x, g in zip(V, G):
        f = f"{O}/{t}/goc/{x['j']}_{g}.png"
        if g is not None and os.path.exists(f): K.append((x['cum'], round(x['t']), np.asarray(Image.open(f).convert('RGB').resize((96, 54), Image.BOX), np.float32)[:44]))
    L = [(round(float(khac(K[i][2], K[j][2])), 1), K[j][0], K[j][1], K[i][0], K[i][1]) for i in range(len(K)) for j in range(i) if K[i][2].std() > 6]
    L = sorted(q for q in L if q[0] < 9); co += len(L); print(t, len(L), L[:8])
sys.exit(1 if co else 0)
