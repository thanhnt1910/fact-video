#!/usr/bin/env python3
"""Kiểm kịch bản dựng Nếp Xưa (cổng C2). Dùng: python3 kiem-kich-ban-dung.py specs/e104.json
Báo: cặp cảnh liền kề cùng nền+cùng nhân vật, nhân vật có talk, cảnh chỉ khác camera."""
import json,sys
sp=json.load(open(sys.argv[1]))
fl=[(i,s) for i,g in enumerate(sp) for s in g]
def key(s):return (s['bg'],tuple(f[0] for f in s.get('f',[])),json.dumps(s.get('o',[]),sort_keys=True))
def kb(s):return (s['bg'],tuple(f[0] for f in s.get('f',[])))
same=[(a[0],b[0]) for a,b in zip(fl,fl[1:]) if kb(a[1])==kb(b[1])]
camonly=[(a[0],b[0]) for a,b in zip(fl,fl[1:]) if key(a[1])==key(b[1])]
talk=[i for i,s in fl for f in s.get('f',[]) if f[5].get('talk')]
print('tổng cảnh',len(fl))
print('cặp liền kề cùng nền+nhân vật (câu):',same)
print('cảnh chỉ khác camera (câu):',camonly)
print('nhân vật có talk ở các câu:',sorted(set(talk)))
bad=bool(camonly)
sys.exit(1 if bad else 0)
