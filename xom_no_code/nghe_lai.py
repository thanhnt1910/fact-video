"""nghe_lai.py <thư mục mô hình sherpa> <tập…>: máy nghe lại giọng đã ghép, so từng cụm với lời kịch bản, in chỗ đọc khác chữ (để nghe lại bằng tai rồi vá hoặc đọc lại)."""
import json, sys, subprocess, re, difflib, glob, numpy as np, sherpa_onnx
d = sys.argv[1] + '/'; r = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d + 'encoder-epoch-12-avg-8.int8.onnx', decoder=d + 'decoder-epoch-12-avg-8.onnx', joiner=d + 'joiner-epoch-12-avg-8.int8.onnx', tokens=d + 'tokens.txt', num_threads=2)
sach = lambda s: re.sub(r'[^\wÀ-ỹ ]', ' ', s.lower()).split()
for t in sys.argv[2:]:
    f = glob.glob(f'assets/xom_no/{t}/fm93*fenrir.mp3')[0]; Y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); n = 0
    for m in json.load(open(f'xom_no_code/{t}_moc.json')):
        W = m['chu']; cum, k = [], []
        for w in W:
            k.append(w)
            if w[0][-1] in '.?!' and w[2] - k[0][2] > 7: cum.append(k); k = []
        if k: cum.append(k)
        for j, k in enumerate(cum):
            a = max(0, k[0][2] - .15); b = cum[j + 1][0][2] - .1 if j + 1 < len(cum) else m['kt'] + .1
            s = r.create_stream(); s.accept_waveform(16000, Y[int(a * 16000):int(b * 16000)]); r.decode_stream(s)
            A = [x for w in k for x in sach(w[0])]; B = sach(s.result.text)
            for o, i, i2, p, p2 in difflib.SequenceMatcher(None, A, B, False).get_opcodes():
                if o != 'equal': n += 1; print(f"{t} {k[min(i, len(k) - 1)][2]:.1f}", ' '.join(A[max(0, i - 2):i]), '[' + ' '.join(A[i:i2]) + '] → [' + ' '.join(B[p:p2]) + ']', ' '.join(A[i2:i2 + 2]))
    print(t, 'khác', n)
