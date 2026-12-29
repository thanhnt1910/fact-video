"""nghe_ky.py <thư mục mô hình sherpa> <tập…>: như nghe_lai.py, nhưng mỗi chữ lệch được nghe lại nhiều lượt (cắt rộng hẹp khác nhau, chậm 8%);
chỉ in chữ mà KHÔNG lượt nào nghe ra, sau khi bỏ qua âm gần nhau (x/s, tr/ch, r/d/gi, hỏi/ngã, sai dấu một chữ). Còn lại mới đáng nghe bằng tai."""
import json, sys, subprocess, re, difflib, glob, unicodedata, numpy as np, sherpa_onnx
d = sys.argv[1] + '/'; r = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d + 'encoder-epoch-12-avg-8.int8.onnx', decoder=d + 'decoder-epoch-12-avg-8.onnx', joiner=d + 'joiner-epoch-12-avg-8.int8.onnx', tokens=d + 'tokens.txt', num_threads=1)
sach = lambda s: re.sub(r'[^\w ]', ' ', s.lower()).split()
def am(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.replace('đ', 'd')) if not unicodedata.combining(c))
    for a, b in (('tr', 'ch'), ('gi', 'd'), ('r', 'd'), ('v', 'd'), ('x', 's'), ('ngh', 'ng'), ('gh', 'g'), ('qu', 'k'), ('ph', 'f'), ('c', 'k'), ('y', 'i')): w = re.sub('^' + a, b, w) if a != 'y' else w.replace('y', 'i')
    return w
def gan(a, b): a, b = am(a), am(b); return a == b or difflib.SequenceMatcher(None, a, b).ratio() >= .6
def nghe(x):
    s = r.create_stream(); s.accept_waveform(16000, np.concatenate([np.zeros(4800, np.float32), x, np.zeros(4800, np.float32)])); r.decode_stream(s); return sach(s.result.text)
def cham(x, k): n = int(len(x) * k); return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
NHANH = 'lap' in sys.argv   # thêm chữ 'lap' ở cuối lệnh: chỉ dò thừa chữ / lặp câu (nhanh)
for t in [x for x in sys.argv[2:] if x != 'lap']:
    f = glob.glob(f'assets/xom_no/{t}/fm93*fenrir.mp3')[0]; Y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); n = so = 0
    for m in json.load(open(f'xom_no_code/{t}_moc.json')):
        W = m['chu']; cum, k = [], []
        for w in W:
            k.append(w)
            if w[0][-1] in '.?!' and w[2] - k[0][2] > 7: cum.append(k); k = []
        if k: cum.append(k)
        for q, k in enumerate(cum):
            U = [(x, w) for w in k for x in sach(w[0])]; A = [x for x, _ in U]; a = max(0, k[0][2] - .15); b = (cum[q + 1][0][2] if q + 1 < len(cum) else m['kt'] + .3)
            H = nghe(Y[int(a * 16000):int(b * 16000)])
            for op, i, j, p, z in difflib.SequenceMatcher(None, A, H, autojunk=False).get_opcodes():
                if op == 'equal' or op == 'replace' and j - i == z - p and all(gan(x, y) for x, y in zip(A[i:j], H[p:z])): continue
                if op != 'delete' and (z - p) - (j - i) >= 3: n += 1; so += 1; print(t, f'{U[min(i, len(U) - 1)][1][2]:.1f}', 'THỪA CHỮ / LẶP CÂU →', ' '.join(H[max(0, p - 2):z + 2]), flush=True); continue
                if NHANH: continue
                n += 1; g0 = U[min(i, len(U) - 1)][1][2]; j_ = min(j, len(U) - 1); g1 = U[j_][1][2]; ra = []; can = A[max(0, i - 1):j + 1] if op == 'insert' else A[i:j]; ok = 0
                for x, y, v in ((1.2, 1.2, 1), (.6, .8, 1), (2, 2, 1.08), (.9, 1.5, 1.08), (3, .6, 1)):
                    c0, c1 = max(0, g0 - x), min(len(Y) / 16000, g1 + y); h = nghe(cham(Y[int(c0 * 16000):int(c1 * 16000)], v)); ra.append(' '.join(h))
                    if op == 'insert':
                        L_ = len(can); ok = any(all(gan(e, o) for e, o in zip(can, h[s_:s_ + L_])) for s_ in range(len(h) - L_ + 1))
                    else: ok = any(all(gan(e, o) for e, o in zip(can, h[s_:s_ + len(can)])) for s_ in range(len(h) - len(can) + 1))
                    if ok: break
                if not ok: so += 1; print(t, f'{g0:.1f}', ' '.join(A[max(0, i - 2):i]), '[' + ' '.join(A[i:j]) + '] →', '[' + ' '.join(H[p:z]) + ']', ' '.join(A[j:j + 2]), '|', ra[0], '|', ra[2], flush=True)
    print(t, 'lệch', n, 'còn nghi', so, flush=True)
