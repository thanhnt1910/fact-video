"""gan_trung.py <tập>…: tìm các cặp cảnh GẦN GIỐNG NHAU mà do_truoc.py/kiem_canh.py bỏ sót (cùng cảnh, chỉ dịch khung hoặc phóng to nhỏ chút ít), ngay trên ảnh nháp đã chọn góc.
So mảng giữa cảnh này trong cảnh kia, cho phép dịch tự do và phóng 0,85–1,18 lần. ANH=<thư mục>: lưu ảnh ghép từng cặp để soi bằng mắt.
Không tự kết luận: nền chung mà người/việc khác nhau thì vẫn được. Biến XN_TAM như do_truoc.py."""
import sys, os, json, numpy as np, cv2
cv2.setNumThreads(1); O = os.environ.get('XN_TAM', 'output/_tap'); ANH = os.environ.get('ANH')
for t in sys.argv[1:]:
    V = json.load(open(f'{O}/{t}/goc/ds.json')); G = json.load(open(f'xom_no_code/{t}_goc.json')); K = []
    for x, g in zip(V, G):
        f = f"{O}/{t}/goc/{x['j']}_{g}.png"
        if g is not None and os.path.exists(f): K.append((x['cum'], round(x['t']), cv2.resize(cv2.imread(f), (192, 108), interpolation=cv2.INTER_AREA)[10:84]))
    N = [cv2.resize(k[2], (96, 37), interpolation=cv2.INTER_AREA) for k in K]
    best = {}
    for i, a in enumerate(N):
        if a.std() < 12: continue
        for z in (.85, .92, 1, 1.08, 1.18):
            q = cv2.resize(a[5:31, 14:81], None, fx=z, fy=z, interpolation=cv2.INTER_AREA)
            for j, b in enumerate(N):
                if j != i:
                    s = float(cv2.matchTemplate(b, q, cv2.TM_CCOEFF_NORMED).max()); k = (min(i, j), max(i, j)); best[k] = max(s, best.get(k, 0))
    L = sorted([(round(s, 2), *k) for k, s in best.items() if s >= float(os.environ.get('NG', '.9'))], reverse=True)[:12]
    print(t, len(K), 'cảnh:', [(s, f'{K[a][0]}@{K[a][1]}', f'{K[b][0]}@{K[b][1]}') for s, a, b in L])
    if ANH and L:
        o = lambda i, s: cv2.putText(cv2.copyMakeBorder(K[i][2], 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(255, 255, 255)), f'{t} {K[i][1]} {s}', (4, 72), 0, .38, (0, 255, 255), 1)
        h = [np.vstack([o(a, s), o(b, '')]) for s, a, b in L]; cv2.imwrite(f'{ANH}/{t}.png', np.hstack(h + [np.zeros_like(h[0])] * (12 - len(h))))
