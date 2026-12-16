#!/usr/bin/env python3
# Sinh composition HyperFrames cho tập 25 (hướng B) từ mốc từ của giọng đọc.
import json, re, difflib, math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ASR = sys.argv[1] if len(sys.argv) > 1 else ''
LEAD = 0.5
ROWS = [
 "Cha vừa mất. Người con đứng giữa đồng, nhìn những thửa ruộng của nhà.",
 "Một thửa trong số đó được giữ lại riêng, chỉ để lo nhang đèn.",
 "Nghe lạ. Hãy theo người con về nhà xem.",
 "Người con đứng trước bàn thờ cha.",
 "Người xưa tin người đã khuất vẫn còn ở bên con cháu.",
 "Họ nói tổ tiên khi sống thì khôn, khi mất thì thiêng.",
 "Con cháu làm gì, ông bà đều thấy, có khi quở, có khi che chở.",
 "Nên nhà có việc lớn đều thắp nhang thưa với ông bà.",
 "Hương hỏa, nghĩa gốc là nhang và lửa đèn.",
 "Phần ruộng giữ lại để lo hai thứ ấy, nên mang chính tên ấy.",
 "Nếp này không phải mới có.",
 "Ở Việt Khê, người ta đào lên một ngôi mộ hai nghìn năm trăm tuổi.",
 "Quan tài đẽo hình chiếc thuyền, bên trong có một trăm linh bảy món chôn theo.",
 "Người ta cho rằng chiếc thuyền ấy để đưa hồn người mất sang bên kia.",
 "Từ rất xa xưa, người sống đã lo cho người đi trước từng món một.",
 "Về sau, luật cũ ghi hẳn chuyện giữ ruộng này.",
 "Phần ruộng ấy gọi là hương hỏa, để lo nhang đèn và giữ phần mộ.",
 "Còn tục thờ này có từ lúc nào thì có hai cách nói.",
 "Có nhà nghiên cứu cho rằng từ sách vở phương bắc truyền xuống. Có nhà nghiên cứu lại cho rằng dân ta thắp nhang từ trước khi có sách.",
 "Năm tháng trôi qua, người con tóc đã bạc.",
 "Có nhà bày mâm cao cỗ đầy, có nhà chỉ thắp một nén nhang.",
 "Nhà nào cũng làm theo cách của mình, và cách nào cũng là nhớ người đi trước.",
 "Giữ một thửa ruộng hay thắp một nén nhang, đều là giữ người đi trước ở lại bên mình.",
 "Nhà bạn đặt bàn thờ ở đâu?",
 "Ai là người thắp nén nhang đầu tiên trong nhà?",
 "Bình luận cho mình biết.",
]
N = len(ROWS)
norm = lambda w: re.sub(r'[^\w]', '', w.lower())

# ---------- mốc từ ----------
if ASR and os.path.exists(ASR):
    A = json.load(open(ASR))
else:  # giả lập để thử hình
    A = []; t = 0.0
    for r in ROWS:
        for w in r.split():
            A.append([round(t, 2), round(t + .3, 2), w]); t += .33
        t += .5
aw = [(norm(w), s, e, w) for s, e, w in A if norm(w)]
sw, sid = [], []
for i, r in enumerate(ROWS):
    for w in r.split():
        if norm(w): sw.append(norm(w)); sid.append(i)
sm = difflib.SequenceMatcher(None, sw, [x[0] for x in aw], autojunk=False)
first, last = {}, {}
for bl in sm.get_matching_blocks():
    for q in range(bl.size):
        i = sid[bl.a + q]; j = bl.b + q
        first.setdefault(i, aw[j][1]); last[i] = aw[j][2]
st = [first.get(i) for i in range(N)]; en = [last.get(i) for i in range(N)]
for i in range(N):
    if st[i] is None:
        p = max([j for j in range(i) if st[j] is not None], default=None)
        q = min([j for j in range(i + 1, N) if st[j] is not None], default=None)
        a0 = en[p] if p is not None else 0; b0 = st[q] if q is not None else a0 + 1
        st[i] = a0 + (b0 - a0) * .05; en[i] = b0 - .05
RS = [round(st[i] + LEAD, 2) for i in range(N)]
RE = [round(en[i] + LEAD + .05, 2) for i in range(N)]
TOTAL = round(aw[-1][2] + LEAD + 1.6, 2)
print('khớp', len(first), '/', N, 'tổng', TOTAL, file=sys.stderr)
REG = [0.0] + [round(RS[i] - .04, 2) for i in range(1, N)] + [TOTAL]

# ---------- từ cho phụ đề: chữ lấy từ lời kể, thời gian lấy từ giọng đọc ----------
TOK = []   # [chữ hiện, norm, thời bắt đầu, kết thúc]
for i, r in enumerate(ROWS):
    for w in r.split():
        TOK.append([w, norm(w), None, None])
idxmap = [k for k, t in enumerate(TOK) if t[1]]
for bl in sm.get_matching_blocks():
    for q in range(bl.size):
        k = idxmap[bl.a + q]; j = bl.b + q
        TOK[k][2] = aw[j][1] + LEAD; TOK[k][3] = aw[j][2] + LEAD
k = 0
while k < len(TOK):
    if TOK[k][2] is None:
        k2 = k
        while k2 < len(TOK) and TOK[k2][2] is None: k2 += 1
        p = TOK[k - 1][3] if k > 0 else 0.0
        q = TOK[k2][2] if k2 < len(TOK) else p + .4 * (k2 - k)
        step = (q - p) / (k2 - k)
        for m in range(k, k2):
            TOK[m][2] = p + step * (m - k); TOK[m][3] = p + step * (m - k + 1) - .02
        k = k2
    else: k += 1
WORDS = []
i = 0
while i < len(TOK):
    seq = [x[1] for x in TOK[i:i + 4]]
    if seq == ['hai', 'nghìn', 'năm', 'trăm']:
        WORDS.append(['2.500', TOK[i][2], TOK[i + 3][3]]); i += 4; continue
    if seq == ['một', 'trăm', 'linh', 'bảy']:
        WORDS.append(['107', TOK[i][2], TOK[i + 3][3]]); i += 4; continue
    WORDS.append([TOK[i][0], TOK[i][2], TOK[i][3]]); i += 1

# ---------- bộ dựng ----------
rnd = random.Random(7)
PAL = dict(gold='#ffd24a', red='#a0481c', cream='#fff3d6')

DEFS = '''
<linearGradient id="gDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ee9c62"/><stop offset=".3" stop-color="#f6c98a"/><stop offset=".55" stop-color="#fbe6b4"/><stop offset="1" stop-color="#9dba62"/></linearGradient>
<linearGradient id="gRoom" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#40120b"/><stop offset="1" stop-color="#1a0604"/></linearGradient>
<linearGradient id="gEarth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5630"/><stop offset="1" stop-color="#2e180c"/></linearGradient>
<linearGradient id="gNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1440"/><stop offset=".55" stop-color="#37396a"/><stop offset="1" stop-color="#10202e"/></linearGradient>
<linearGradient id="gDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2f5a"/><stop offset=".45" stop-color="#8a5a70"/><stop offset=".7" stop-color="#e0a070"/><stop offset="1" stop-color="#46583a"/></linearGradient>
<linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe98a"/><stop offset=".5" stop-color="#ffd24a"/><stop offset="1" stop-color="#e8a820"/></linearGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a6030"/><stop offset="1" stop-color="#6b3a1c"/></linearGradient>
<linearGradient id="gBrass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a6e1c"/><stop offset=".4" stop-color="#ecc25a"/><stop offset="1" stop-color="#9a6e1c"/></linearGradient>
<linearGradient id="gBeam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".5"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></linearGradient>
<radialGradient id="gGlow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffb040" stop-opacity=".6"/><stop offset="1" stop-color="#ffb040" stop-opacity="0"/></radialGradient>
<radialGradient id="gSun" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fffbe0"/><stop offset=".45" stop-color="#fff2c4"/><stop offset="1" stop-color="#fff2c4" stop-opacity="0"/></radialGradient>
<pattern id="riceP" width="46" height="30" patternUnits="userSpaceOnUse"><path d="M8 24 q3-12 -3-18 M8 24 q1-10 7-14 M8 24 q-1-8 2-15 M31 14 q3-12 -3-18 M31 14 q1-10 7-14 M31 14 q-1-8 2-15" stroke="#3f6a22" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/></pattern>
<pattern id="carve" width="44" height="60" patternUnits="userSpaceOnUse"><path d="M22 8 L38 30 L22 52 L6 30Z" fill="none" stroke="#d9b070" stroke-width="3"/><circle cx="22" cy="30" r="4" fill="#d9b070"/></pattern>
<filter id="soft"><feGaussianBlur stdDeviation="2.2"/></filter>
<polygon id="plotP" points="-190,-60 190,-60 235,60 -235,60"/>
<g id="manW"><ellipse cx="0" cy="2" rx="66" ry="11" fill="rgba(0,0,0,.3)"/>
 <ellipse cx="-24" cy="-5" rx="22" ry="9" fill="#2a1a10"/><ellipse cx="24" cy="-5" rx="22" ry="9" fill="#2a1a10"/>
 <path d="M-44 -206 Q-66 -110 -62 -12 L62 -12 Q66 -110 44 -206 Q0 -230 -44 -206Z" fill="#f6f1e6" stroke="#3a1a0c" stroke-width="4" stroke-linejoin="round"/>
 <path d="M0 -212 L0 -14" stroke="#d6cdb6" stroke-width="3"/><path d="M-26 -130 Q-34 -70 -32 -14 M26 -130 Q34 -70 32 -14" stroke="#e3dac4" stroke-width="3" fill="none"/>
 <path d="M-16 -216 L0 -188 L16 -216" fill="#ebe3d0" stroke="#bfb69c" stroke-width="3"/>
 <path d="M-44 -200 Q-82 -140 -66 -78 L-42 -76 Q-50 -130 -30 -176Z" fill="#f6f1e6" stroke="#3a1a0c" stroke-width="4" stroke-linejoin="round"/>
 <path d="M44 -200 Q82 -140 66 -78 L42 -76 Q50 -130 30 -176Z" fill="#f6f1e6" stroke="#3a1a0c" stroke-width="4" stroke-linejoin="round"/>
 <ellipse cx="-55" cy="-66" rx="12" ry="14" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="3"/><ellipse cx="55" cy="-66" rx="12" ry="14" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="3"/>
 <rect x="-10" y="-238" width="20" height="28" fill="#e8b88a"/>
 <circle cx="0" cy="-264" r="33" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="4"/>
 <ellipse cx="-33" cy="-260" rx="5" ry="8" fill="#e8b88a" stroke="#3a1a0c" stroke-width="2"/><ellipse cx="33" cy="-260" rx="5" ry="8" fill="#e8b88a" stroke="#3a1a0c" stroke-width="2"/>
 <path d="M-35 -268 Q-33 -306 0 -308 Q33 -306 35 -268 Q18 -288 0 -286 Q-18 -288 -35 -268Z" fill="#231510" stroke="#3a1a0c" stroke-width="3"/>
 <path d="M-36 -272 Q0 -288 36 -272 L36 -258 Q0 -274 -36 -258Z" fill="#fff" stroke="#c9c0a8" stroke-width="3"/>
 <path d="M30 -266 L56 -250 L42 -242Z" fill="#fff" stroke="#c9c0a8" stroke-width="3"/>
 <ellipse cx="-12" cy="-246" rx="3.4" ry="4.6" fill="#2a1a10"/><ellipse cx="12" cy="-246" rx="3.4" ry="4.6" fill="#2a1a10"/>
 <path d="M-20 -254 Q-12 -258 -5 -254 M5 -254 Q12 -258 20 -254" stroke="#2a1a10" stroke-width="2.6" fill="none" stroke-linecap="round"/>
 <path d="M-8 -232 Q0 -227 8 -232" stroke="#8a4a3a" stroke-width="3" fill="none" stroke-linecap="round"/>
 <circle cx="-20" cy="-238" r="6" fill="#f08a7a" opacity=".3"/><circle cx="20" cy="-238" r="6" fill="#f08a7a" opacity=".3"/></g>
<g id="manO"><ellipse cx="0" cy="2" rx="66" ry="11" fill="rgba(0,0,0,.3)"/>
 <ellipse cx="-24" cy="-5" rx="22" ry="9" fill="#2a1a10"/><ellipse cx="24" cy="-5" rx="22" ry="9" fill="#2a1a10"/>
 <path d="M-44 -206 Q-66 -110 -62 -12 L62 -12 Q66 -110 44 -206 Q0 -230 -44 -206Z" fill="#7a4a2a" stroke="#3a1a0c" stroke-width="4" stroke-linejoin="round"/>
 <path d="M0 -212 L0 -14" stroke="#5a3318" stroke-width="3"/><path d="M-30 -150 Q-38 -70 -34 -14 M30 -150 Q38 -70 34 -14" stroke="#946034" stroke-width="3" fill="none"/>
 <path d="M-16 -216 L0 -188 L16 -216" fill="#e8dcc0" stroke="#9a8a6a" stroke-width="3"/>
 <path d="M-44 -200 Q-82 -140 -66 -78 L-42 -76 Q-50 -130 -30 -176Z" fill="#7a4a2a" stroke="#3a1a0c" stroke-width="4" stroke-linejoin="round"/>
 <path d="M44 -200 Q82 -140 66 -78 L42 -76 Q50 -130 30 -176Z" fill="#7a4a2a" stroke="#3a1a0c" stroke-width="4" stroke-linejoin="round"/>
 <ellipse cx="-55" cy="-66" rx="12" ry="14" fill="#e0b88c" stroke="#3a1a0c" stroke-width="3"/><ellipse cx="55" cy="-66" rx="12" ry="14" fill="#e0b88c" stroke="#3a1a0c" stroke-width="3"/>
 <rect x="-10" y="-238" width="20" height="28" fill="#d8ae80"/>
 <circle cx="0" cy="-264" r="33" fill="#e0b88c" stroke="#3a1a0c" stroke-width="4"/>
 <path d="M-36 -274 Q-36 -316 0 -318 Q36 -316 36 -274 Q0 -292 -36 -274Z" fill="#1c1410" stroke="#3a1a0c" stroke-width="3"/><path d="M-30 -296 Q0 -304 30 -296 M-34 -284 Q0 -292 34 -284" stroke="#4a3a2a" stroke-width="3" fill="none"/>
 <ellipse cx="-12" cy="-258" rx="3.2" ry="3.4" fill="#2a1a10"/><ellipse cx="12" cy="-258" rx="3.2" ry="3.4" fill="#2a1a10"/>
 <path d="M-21 -266 Q-12 -271 -4 -266 M4 -266 Q12 -271 21 -266" stroke="#e8e4dc" stroke-width="4" fill="none" stroke-linecap="round"/>
 <path d="M-22 -244 Q0 -226 22 -244 Q12 -214 0 -208 Q-12 -214 -22 -244Z" fill="#ece8e0" stroke="#bbb4a6" stroke-width="2"/>
 <path d="M-7 -246 Q0 -242 7 -246" stroke="#8a4a3a" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>
<g id="ghostF"><path d="M-44 -206 Q-66 -110 -62 -12 L62 -12 Q66 -110 44 -206 Q0 -230 -44 -206Z" fill="#eceaff" stroke="#bdb8ff" stroke-width="4"/>
 <path d="M-44 -200 Q-82 -140 -66 -78 L-42 -76 Q-50 -130 -30 -176Z" fill="#eceaff" stroke="#bdb8ff" stroke-width="3"/><path d="M44 -200 Q82 -140 66 -78 L42 -76 Q50 -130 30 -176Z" fill="#eceaff" stroke="#bdb8ff" stroke-width="3"/>
 <circle cx="0" cy="-264" r="33" fill="#f4f2ff" stroke="#bdb8ff" stroke-width="3"/><path d="M-36 -274 Q-36 -316 0 -318 Q36 -316 36 -274 Q0 -292 -36 -274Z" fill="#cfcaf6"/>
 <path d="M-18 -250 Q-12 -246 -6 -250 M6 -250 Q12 -246 18 -250" stroke="#8a84c8" stroke-width="3" fill="none" stroke-linecap="round"/></g>
<g id="kid"><ellipse cx="0" cy="2" rx="46" ry="8" fill="rgba(0,0,0,.28)"/><ellipse cx="-16" cy="-4" rx="15" ry="7" fill="#2a1a10"/><ellipse cx="16" cy="-4" rx="15" ry="7" fill="#2a1a10"/>
 <path d="M-34 -150 Q-48 -70 -44 -10 L44 -10 Q48 -70 34 -150 Q0 -168 -34 -150Z" fill="#c0392b" stroke="#3a1a0c" stroke-width="4"/><path d="M-30 -60 L30 -60" stroke="#f4c84a" stroke-width="5"/><path d="M0 -150 L0 -12" stroke="#8a2418" stroke-width="3"/>
 <ellipse cx="-42" cy="-92" rx="9" ry="11" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="3"/><ellipse cx="42" cy="-92" rx="9" ry="11" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="3"/>
 <circle cx="0" cy="-196" r="30" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="4"/><circle cx="-26" cy="-222" r="12" fill="#231510" stroke="#3a1a0c" stroke-width="3"/><circle cx="26" cy="-222" r="12" fill="#231510" stroke="#3a1a0c" stroke-width="3"/>
 <path d="M-30 -204 Q0 -232 30 -204 Q0 -216 -30 -204Z" fill="#231510"/>
 <ellipse cx="-10" cy="-192" rx="3.4" ry="4.6" fill="#2a1a10"/><ellipse cx="10" cy="-192" rx="3.4" ry="4.6" fill="#2a1a10"/><path d="M-6 -178 Q0 -174 6 -178" stroke="#8a4a3a" stroke-width="3" fill="none" stroke-linecap="round"/>
 <circle cx="-19" cy="-184" r="5" fill="#f08a7a" opacity=".35"/><circle cx="19" cy="-184" r="5" fill="#f08a7a" opacity=".35"/></g>
<g id="altarT"><rect x="-390" y="0" width="780" height="40" rx="8" fill="url(#gWood)" stroke="#3a1a0c" stroke-width="4"/><rect x="-382" y="4" width="764" height="8" rx="4" fill="#c88a4a" opacity=".5"/>
 <rect x="-350" y="40" width="700" height="62" fill="#6b3a1c" stroke="#3a1a0c" stroke-width="3"/><rect x="-350" y="40" width="700" height="62" fill="url(#carve)"/>
 <path d="M-344 102 L-322 102 Q-326 250 -356 332 L-312 332 Q-300 250 -300 102Z" fill="#4d2812" stroke="#3a1a0c" stroke-width="3"/><path d="M344 102 L322 102 Q326 250 356 332 L312 332 Q300 250 300 102Z" fill="#4d2812" stroke="#3a1a0c" stroke-width="3"/>
 <rect x="-330" y="-5" width="660" height="11" fill="#b82a1e"/>
 <path d="M-180 40 L180 40 L180 210 Q0 244 -180 210Z" fill="#b82a1e" stroke="#7a1a10" stroke-width="4"/><path d="M-164 52 L164 52 L164 196 Q0 226 -164 196Z" fill="none" stroke="#ffd24a" stroke-width="4"/>
 <circle cx="0" cy="118" r="40" fill="none" stroke="#ffd24a" stroke-width="6"/><circle cx="0" cy="118" r="26" fill="#ffd24a" opacity=".85"/><path d="M-14 118 L14 118 M0 104 L0 132" stroke="#b82a1e" stroke-width="6"/></g>
<g id="bowlG"><path d="M-100 -74 Q0 -52 100 -74 L80 -8 Q0 6 -80 -8Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="4"/><path d="M-92 -50 Q0 -30 92 -50" stroke="#8a5e14" stroke-width="5" fill="none"/><path d="M-84 -26 Q0 -8 84 -26" stroke="#8a5e14" stroke-width="3" fill="none"/>
 <ellipse cx="0" cy="-74" rx="100" ry="18" fill="#e0b040" stroke="#5a3a0c" stroke-width="4"/><ellipse cx="0" cy="-74" rx="84" ry="11" fill="#3a2a1a"/><path d="M-60 -74 Q0 -70 60 -74" stroke="#6a5a4a" stroke-width="2" fill="none"/>
 <ellipse cx="-62" cy="0" rx="16" ry="8" fill="#8a5e14"/><ellipse cx="62" cy="0" rx="16" ry="8" fill="#8a5e14"/></g>
<g id="lampG"><path d="M-40 0 L-30 -42 L30 -42 L40 0Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/><ellipse cx="0" cy="-42" rx="30" ry="8" fill="#e0b040"/>
 <path d="M-22 -48 Q-26 -110 0 -124 Q26 -110 22 -48Z" fill="#fff6dc" opacity=".22" stroke="#e8dcc0" stroke-width="2"/></g>
<g id="vaseF"><path d="M-22 0 Q-40 -34 -18 -70 L-14 -92 L14 -92 L18 -70 Q40 -34 22 0Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/>
 <path d="M0 -92 L-26 -190 M0 -92 L4 -210 M0 -92 L30 -184" stroke="#4a7a2a" stroke-width="5" fill="none"/>
 <circle cx="-26" cy="-196" r="19" fill="#d9362a" stroke="#7a1a10" stroke-width="3"/><circle cx="-26" cy="-196" r="7" fill="#ffd24a"/><circle cx="4" cy="-216" r="19" fill="#ff9a3a" stroke="#8a4a10" stroke-width="3"/><circle cx="4" cy="-216" r="7" fill="#ffd24a"/><circle cx="30" cy="-190" r="19" fill="#d9362a" stroke="#7a1a10" stroke-width="3"/><circle cx="30" cy="-190" r="7" fill="#ffd24a"/></g>
<g id="fruitF"><ellipse cx="0" cy="0" rx="70" ry="14" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/>
 <circle cx="-34" cy="-26" r="22" fill="#d9362a" stroke="#7a1a10" stroke-width="3"/><circle cx="2" cy="-30" r="22" fill="#ff9a3a" stroke="#8a4a10" stroke-width="3"/><circle cx="36" cy="-24" r="21" fill="#8ac03a" stroke="#4a7a1a" stroke-width="3"/><circle cx="-14" cy="-58" r="21" fill="#ffd24a" stroke="#9a7a10" stroke-width="3"/><circle cx="20" cy="-58" r="20" fill="#b83a6a" stroke="#6a1a3a" stroke-width="3"/></g>
<g id="boatH"><path d="M-282 -76 Q-300 -100 -288 -136 Q-236 -70 -196 -44 L196 -44 Q236 -70 288 -136 Q300 -100 282 -76 Q226 44 0 56 Q-226 44 -282 -76Z" fill="#7a4a24" stroke="#3a1a0c" stroke-width="6" stroke-linejoin="round"/>
 <path d="M-262 -62 Q0 -92 262 -62 Q0 -18 -262 -62Z" fill="#2a1408" stroke="#3a1a0c" stroke-width="5"/>
 <path d="M-250 -18 Q0 26 250 -18 M-210 12 Q0 44 210 12" fill="none" stroke="#9a6a38" stroke-width="4" opacity=".7"/>
 <path d="M-240 -52 L-240 -40 M-200 -48 L-200 -36 M-160 -46 L-160 -34 M-120 -44 L-120 -32 M120 -44 L120 -32 M160 -46 L160 -34 M200 -48 L200 -36 M240 -52 L240 -40" stroke="#3a1a0c" stroke-width="4"/>
 <circle cx="-286" cy="-120" r="9" fill="#e0b040" stroke="#3a1a0c" stroke-width="3"/><circle cx="286" cy="-120" r="9" fill="#e0b040" stroke="#3a1a0c" stroke-width="3"/></g>
<g id="vase"><path d="M-18 0 Q-34 -40 -14 -70 L-12 -92 L12 -92 L14 -70 Q34 -40 18 0Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/><path d="M-26 -40 L26 -40 M-18 -62 L18 -62" stroke="#5a3a0c" stroke-width="3"/><ellipse cx="0" cy="-92" rx="14" ry="4" fill="#e0b040"/></g>
<g id="drumB"><path d="M-30 0 L-38 -30 L-46 -60 L46 -60 L38 -30 L30 0Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/><path d="M-40 -34 L40 -34" stroke="#5a3a0c" stroke-width="3"/><ellipse cx="0" cy="-60" rx="52" ry="12" fill="#e0b040" stroke="#5a3a0c" stroke-width="3"/><ellipse cx="0" cy="-60" rx="34" ry="7" fill="none" stroke="#5a3a0c" stroke-width="2"/><path d="M0 -66 L0 -54 M-14 -60 L14 -60 M-10 -65 L10 -55 M-10 -55 L10 -65" stroke="#5a3a0c" stroke-width="2"/><rect x="-62" y="-52" width="10" height="20" rx="4" fill="#c9922e" stroke="#5a3a0c" stroke-width="2"/><rect x="52" y="-52" width="10" height="20" rx="4" fill="#c9922e" stroke="#5a3a0c" stroke-width="2"/></g>
<g id="ringB"><circle r="26" fill="none" stroke="#5a3a0c" stroke-width="13"/><circle r="26" fill="none" stroke="url(#gBrass)" stroke-width="9"/></g>
<g id="bellB"><path d="M-24 0 Q-28 -42 0 -62 Q28 -42 24 0Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/><path d="M-4 0 L-4 -22 L4 -22 L4 0" fill="#3a2a10"/><circle cx="0" cy="-66" r="7" fill="none" stroke="#5a3a0c" stroke-width="4"/></g>
<g id="axeB"><rect x="-5" y="-82" width="10" height="82" fill="#8a5a30" stroke="#3a1a0c" stroke-width="2"/><path d="M-5 -74 L-40 -68 Q-48 -40 -5 -26Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="3"/><rect x="-9" y="-80" width="18" height="12" rx="3" fill="#c9922e" stroke="#5a3a0c" stroke-width="2"/></g>
'''

def palm(x, y, sc=1.0, col='#2f5a2a'):
    o = f'<path d="M{x} {y} Q{x+14*sc} {y-120*sc} {x+4*sc} {y-250*sc}" stroke="#5a3a1c" stroke-width="{12*sc:.0f}" fill="none" stroke-linecap="round"/>'
    for ang in (-150, -110, -70, -30, 10, 40):
        import math
        r = math.radians(ang); ex = x + 4*sc + math.cos(r) * 120 * sc; ey = y - 250*sc + math.sin(r) * 70 * sc + 30*sc
        o += f'<path d="M{x+4*sc} {y-250*sc} Q{(x+4*sc+ex)/2} {y-250*sc-60*sc} {ex} {ey}" stroke="{col}" stroke-width="{9*sc:.0f}" fill="none" stroke-linecap="round"/>'
    return o
def hut(x, y, sc=1.0):
    return (f'<polygon points="{x-60*sc},{y-30*sc} {x},{y-86*sc} {x+60*sc},{y-30*sc}" fill="#a07a3a" stroke="#3a1a0c" stroke-width="3"/>'
            f'<rect x="{x-46*sc}" y="{y-30*sc}" width="{92*sc}" height="{36*sc}" fill="#d8b878" stroke="#3a1a0c" stroke-width="3"/><rect x="{x-8*sc}" y="{y-20*sc}" width="{16*sc}" height="{26*sc}" fill="#4a2a14"/>')
def cloud(x, y, sc=1.0, op=.55):
    return f'<g opacity="{op}" fill="#fff6e0"><ellipse cx="{x}" cy="{y}" rx="{120*sc}" ry="{26*sc}"/><ellipse cx="{x-50*sc}" cy="{y-18*sc}" rx="{60*sc}" ry="{24*sc}"/><ellipse cx="{x+40*sc}" cy="{y-24*sc}" rx="{70*sc}" ry="{28*sc}"/></g>'
def field_rows(y0, rows, cols=6, sc=1.0, dusk=False):
    out = ''
    for r in range(rows):
        y = y0 + r * 150 * sc
        for c in range(-1, cols):
            x = 40 + c * 210 + (r % 2) * 70
            col = '#6f9a44' if (r + c) % 2 else '#88b054'
            if dusk: col = '#5a7a3a' if (r + c) % 2 else '#6a8a46'
            pts = f'{x},{y} {x+190},{y} {x+215},{y+120*sc} {x-25},{y+120*sc}'
            out += f'<polygon points="{pts}" fill="{col}"/><polygon points="{pts}" fill="url(#riceP)"/><polygon points="{pts}" fill="none" stroke="#d6c58a" stroke-width="6" stroke-linejoin="round"/>'
            if (r * 3 + c) % 4 == 0: out += f'<path d="M{x+30} {y+30} L{x+90} {y+30}" stroke="#fff" stroke-width="4" opacity=".35" stroke-linecap="round"/>'
    return out
def bg_field(n, kind='dawn'):
    g = 'gDawn' if kind == 'dawn' else 'gDusk'
    far = f'<rect x="-300" y="-300" width="1680" height="2600" fill="url(#{g})"/>'
    if kind == 'dawn':
        far += '<circle cx="820" cy="470" r="360" fill="url(#gSun)" opacity=".7"/><circle cx="820" cy="470" r="110" fill="#fffbe6"/>'
        far += ''.join(f'<path d="M820 470 L{820+math.cos(a)*1400:.0f} {470+math.sin(a)*1400:.0f} L{820+math.cos(a+.07)*1400:.0f} {470+math.sin(a+.07)*1400:.0f}Z" fill="#fff2c4" opacity=".07"/>' for a in [i * .45 for i in range(14)])
    else:
        far += '<circle cx="230" cy="400" r="150" fill="#f4eed8" opacity=".12"/><circle cx="230" cy="400" r="72" fill="#f4eed8"/>'
    far += cloud(240, 520, 1.1) + cloud(780, 640, .8, .45) + cloud(520, 400, .7, .4)
    far += '<path d="M-100 930 Q120 760 330 880 Q520 740 740 870 Q930 780 1180 900 L1180 1020 L-100 1020Z" fill="#7f9aa4" opacity=".55"/>'
    far += '<path d="M-100 960 Q200 850 470 940 T1180 920 L1180 1030 L-100 1030Z" fill="#5f8a5a" opacity=".85"/>'
    far += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.7:.0f}" fill="#3f6a3a"/>' for x, y, r in [(90, 990, 60), (200, 1000, 48), (880, 985, 66), (990, 1000, 50)])
    near = hut(150, 1010, .9) + hut(930, 1020, 1.0) + palm(300, 1020, .8) + palm(820, 1030, .9)
    near += field_rows(1020, 5, 6, 1.0, kind != 'dawn')
    return f'<g id="s{n}_far">{far}</g><g id="s{n}_near">{near}</g>'

def bg_room(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gRoom)"/>'
    for x in (-40, 1120):
        out += f'<rect x="{x-50}" y="-300" width="100" height="1340" fill="url(#gWood)" opacity=".85"/><path d="M{x-30} -300 L{x-30} 1040 M{x+8} -300 L{x+8} 1040" stroke="#4a2410" stroke-width="3" opacity=".5"/>'
    for x in (80, 1000):
        out += f'<rect x="{x-46}" y="240" width="92" height="600" rx="6" fill="#b82a1e" stroke="#ffd24a" stroke-width="5"/>'
        for k in range(5):
            out += f'<path d="M{x-14} {300+k*100} h28 M{x} {290+k*100} v36 M{x-14} {330+k*100} q14 20 28 0" stroke="#ffd24a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    out += '<rect x="-300" y="1040" width="1680" height="1100" fill="#2a0e08"/><rect x="-300" y="1030" width="1680" height="12" fill="#6b3a1c"/>'
    for k in range(8): out += f'<path d="M-300 {1090+k*120} L1380 {1090+k*120}" stroke="#3a160c" stroke-width="3" opacity=".7"/>'
    out += '<polygon points="140,-300 420,-300 760,1040 380,1040" fill="url(#gBeam)" opacity=".5"/><polygon points="520,-300 640,-300 920,1040 700,1040" fill="url(#gBeam)" opacity=".3"/>'
    out += f'<circle id="s{n}_glow" cx="540" cy="760" r="620" fill="url(#gGlow)"/></g>'
    return out

def bg_earth(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gEarth)"/>'
    out += '<rect x="-300" y="-300" width="1680" height="700" fill="url(#gDawn)"/><circle cx="820" cy="300" r="130" fill="url(#gSun)"/>'
    out += '<path d="M-300 392 Q300 340 540 382 T1380 370 L1380 440 L-300 440Z" fill="#6c8a4a"/>'
    for x in range(-280, 1380, 26): out += f'<path d="M{x} 392 q4 -26 10 -34 M{x+8} 392 q8 -22 14 -26" stroke="#4f7a2c" stroke-width="4" fill="none"/>'
    out += '<path d="M-300 520 Q300 480 640 540 T1380 520 L1380 1900 L-300 1900Z" fill="#7a4a28" opacity=".5"/><path d="M-300 800 Q300 760 700 830 T1380 790 L1380 1900 L-300 1900Z" fill="#5a3418" opacity=".5"/><path d="M-300 1120 Q300 1080 600 1150 T1380 1110 L1380 1900 L-300 1900Z" fill="#40240e" opacity=".55"/>'
    for i in range(80):
        x = rnd.randint(-100, 1180); y = rnd.randint(470, 2000); r = rnd.randint(4, 17)
        out += f'<ellipse cx="{x}" cy="{y}" rx="{r*1.4:.0f}" ry="{r}" fill="{rnd.choice(["#6a3e20","#9a6a3c","#4a2a14","#b08050"])}" opacity=".6"/>'
    for i in range(9):
        x = rnd.randint(0, 1080); y = rnd.randint(520, 1700)
        out += f'<polygon points="{x},{y} {x+22},{y-10} {x+36},{y+6} {x+14},{y+16}" fill="#c9a070" stroke="#5a3418" stroke-width="2" opacity=".8"/>'
    for i in range(8):
        x = rnd.randint(40, 1040); out += f'<path d="M{x} 440 q{rnd.randint(-30,30)} 90 {rnd.randint(-40,40)} {rnd.randint(140,300)}" stroke="#4a2a14" stroke-width="5" fill="none" opacity=".6"/>'
    return out + '</g>'

def bg_night(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/><circle cx="840" cy="340" r="190" fill="#f4eed8" opacity=".1"/><circle cx="840" cy="340" r="84" fill="#f6f0dc"/><circle cx="816" cy="322" r="14" fill="#e0d8bc"/><circle cx="858" cy="360" r="10" fill="#e0d8bc"/>'
    for i in range(46):
        out += f'<circle class="s{n}_star" cx="{rnd.randint(0,1080)}" cy="{rnd.randint(30,760)}" r="{rnd.choice([2,3,4])}" fill="#fff6d8" opacity=".{rnd.randint(4,9)}"/>'
    out += '<path d="M-100 800 Q150 700 420 780 T1180 760 L1180 900 L-100 900Z" fill="#1a2a44"/></g>'
    out += '<rect x="-300" y="860" width="1680" height="1300" fill="#17344c"/><rect x="760" y="860" width="160" height="1300" fill="#f4eed8" opacity=".12"/>'
    for i in range(14):
        y = 900 + i * 70
        out += f'<path class="s{n}_wv" d="M-100 {y} q 80 -24 160 0 t 160 0 t 160 0 t 160 0 t 160 0 t 160 0 t 160 0 t 160 0" fill="none" stroke="#7fb0d0" stroke-width="5" opacity=".{3+i%3}"/>'
    for x in (60, 150, 980):
        out += f'<path d="M{x} 900 Q{x-10} 780 {x-30} 700 M{x} 900 Q{x+6} 770 {x+26} 690 M{x} 900 Q{x} 790 {x+2} 680" stroke="#2a4a3a" stroke-width="7" fill="none" stroke-linecap="round"/>'
    out += '<rect x="-300" y="880" width="1680" height="80" fill="#cfe0f0" opacity=".08"/>'
    return out

def bg_dark(n):
    return '<rect x="-300" y="-300" width="1680" height="2600" fill="#120504"/>'

def smoke(n, x, y, k, tag='sm', col='#f4e8d0', h=420, op=.6):
    return (f'<path class="s{n}_{tag}" d="M{x} {y} C{x-50} {y-h*.2} {x+50} {y-h*.4} {x-4} {y-h*.6} C{x-44} {y-h*.8} {x+30} {y-h*.9} {x+8} {y-h}" '
            f'fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" opacity="{op}" stroke-dasharray="{h*1.4:.0f}" stroke-dashoffset="{h*1.4:.0f}"/>')

def sticks(n, x, y, cnt=3, lit=True, ln=250, tag='st'):
    out = ''
    offs = {1: [0], 2: [-22, 22], 3: [-34, 0, 34]}[cnt]
    for k, o in enumerate(offs):
        tx = x + o * 1.0 + (o / 34) * 14
        out += f'<line class="s{n}_{tag}" x1="{x+o}" y1="{y}" x2="{tx}" y2="{y-ln-(14 if k==1 else 0)}" stroke="#a0481c" stroke-width="9" stroke-linecap="round"/>'
        if lit: out += f'<circle class="s{n}_em" cx="{tx}" cy="{y-ln-(14 if k==1 else 0)}" r="11" fill="#ff7a2a"/>'
    return out

def altar(n, x, y, photo=True, lamp=True, bowl=True, rich=True):
    o = f'<use href="#altarT" x="{x}" y="{y}"/>'
    if photo:
        o += (f'<g transform="translate({x},{y})"><rect x="-82" y="-286" width="164" height="214" rx="10" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
              '<rect x="-68" y="-272" width="136" height="186" rx="6" fill="#2a1810"/><circle cx="0" cy="-206" r="30" fill="#d8cba8"/><path d="M-30 -226 Q0 -262 30 -226 Q0 -232 -30 -226Z" fill="#1c1410"/><path d="M-54 -88 Q0 -176 54 -88Z" fill="#d8cba8"/>'
              '<path d="M-14 -178 L0 -160 L14 -178" fill="none" stroke="#8a7a5a" stroke-width="3"/><polygon points="68,-272 68,-232 28,-272" fill="#111"/></g>')
    if rich:
        o += f'<use href="#vaseF" x="{x-200}" y="{y}"/><use href="#fruitF" x="{x+200}" y="{y}"/>'
    if bowl: o += f'<use href="#bowlG" x="{x}" y="{y}"/>'
    if lamp:
        for dx in (-300, 300):
            o += f'<use href="#lampG" x="{x+dx}" y="{y}"/><ellipse class="s{n}_fl" cx="{x+dx}" cy="{y-78}" rx="14" ry="34" fill="#ffb347"/><ellipse cx="{x+dx}" cy="{y-70}" rx="7" ry="18" fill="#fff0b0"/><circle cx="{x+dx}" cy="{y-72}" r="60" fill="url(#gGlow)" opacity=".6"/>'
    return o

# ---------- danh sách cảnh ----------
SCENES = []   # (row, weight, fn)
def fix(c):
    def rep(m):
        x, y, mid, sc = float(m.group(1)), float(m.group(2)), m.group(3), float(m.group(4))
        return f'x="{x/sc:.1f}" y="{y/sc:.1f}"{mid}transform="scale({sc})"'
    return re.sub(r'x="(-?[\d.]+)" y="(-?[\d.]+)"([^>]*?)transform="(?:translate\(0,0\) )?scale\(([\d.]+)\)"', rep, c)

# ---------- danh sách cảnh ----------
SCENES = []   # (row, weight, fn)
def shot(row, w=1.0, dy=0):
    def deco(f):
        SCENES.append((row, w, f, dy)); return f
    return deco

JS = []       # lệnh timeline
def js(s): JS.append(s)

def cam(n, a, d, mode, svgo='540 800'):
    z = {'in': (1, 1.12, 0, 0, 0, 0), 'out': (1.12, 1, 0, 0, 0, 0), 'panR': (1.08, 1.08, -26, 26, 0, 0), 'panL': (1.08, 1.08, 26, -26, 0, 0),
         'rise': (1.08, 1.08, 0, 0, 36, -36), 'fall': (1.08, 1.08, 0, 0, -36, 36), 'hold': (1.04, 1.06, 0, 0, 0, 0)}[mode]
    rt = {'in': (-.5, .4), 'out': (.4, -.4), 'panR': (-.3, .5), 'panL': (.3, -.5), 'rise': (0, .4), 'fall': (.2, -.3), 'hold': (-.2, .2)}[mode]
    js(f"gsap.set('#s{n}_cam',{{svgOrigin:'{svgo}'}});tl.fromTo('#s{n}_cam',{{scale:{z[0]},x:{z[2]},y:{z[4]},rotation:{rt[0]}}},{{scale:{z[1]},x:{z[3]},y:{z[5]},rotation:{rt[1]},duration:{d:.2f},ease:'power1.inOut'}},{a:.2f});")

def flames(n, a, d):
    js(f"tl.to('.s{n}_fl',{{scaleY:1.22,transformOrigin:'50% 100%',duration:.17,yoyo:true,repeat:{max(1,int(d/.17))},ease:'sine.inOut'}},{a:.2f});")
def embers(n, a, d):
    js(f"tl.to('.s{n}_em',{{opacity:.5,duration:.13,yoyo:true,repeat:{max(1,int(d/.13))},ease:'none'}},{a:.2f});")
def wave(n, a, d):
    js(f"tl.to('.s{n}_wv',{{x:-160,duration:{d:.2f},ease:'none'}},{a:.2f});")
def draw(n, tag, a, dur, stagger=.2):
    js(f"tl.to('.s{n}_{tag}',{{strokeDashoffset:0,duration:{dur:.2f},stagger:{stagger},ease:'sine.out'}},{a:.2f});")

# 1 Cha vừa mất... (hai cảnh)
@shot(0, 1.0)
def s_aerial(n, a, d):
    c = ''
    for r in range(6):
        for k in range(5):
            x = 120 + k * 210 + (r % 2) * 60; y = 340 + r * 150
            c += f'<polygon points="{x},{y} {x+180},{y} {x+210},{y+120} {x-30},{y+120}" fill="{"#7ea34a" if (r+k)%2 else "#93b858"}" stroke="#4f6e2c" stroke-width="4"/>'
    c += f'<g id="s{n}_fig"><use href="#manW" x="540" y="1000" transform="translate(0,0)"/></g>'
    cam(n, a, d, 'in', '540 900')
    js(f"tl.from('#s{n}_fig',{{opacity:0,y:-30,duration:.6,ease:'power2.out'}},{a+.4:.2f});")
    return c, 'dawn_nofield'
@shot(0, 1.2)
def s_figure_field(n, a, d):
    c = f'<g id="s{n}_fig"><use href="#manW" x="540" y="1040" transform="scale(1.5)"/></g>'
    c += '<use href="#plotP" x="300" y="1020" fill="#93b858" stroke="#4f6e2c" stroke-width="5"/><use href="#plotP" x="790" y="1020" fill="#7ea34a" stroke="#4f6e2c" stroke-width="5"/>'
    cam(n, a, d, 'panR', '540 800')
    return c, 'dawn'

@shot(1, 1.0)
def s_plot_gold(n, a, d):
    c = '<use href="#plotP" x="300" y="760" fill="#93b858" stroke="#4f6e2c" stroke-width="5"/><use href="#plotP" x="790" y="760" fill="#7ea34a" stroke="#4f6e2c" stroke-width="5"/>'
    c += f'<use id="s{n}_plot" href="#plotP" x="540" y="860" transform="translate(0,0) scale(1.35)" fill="url(#gGold)" stroke="#fff3c4" stroke-width="8" opacity="0"/>'
    c += f'<g id="s{n}_sign" opacity="0"><rect x="522" y="560" width="16" height="190" fill="#6b3a1c"/><rect x="460" y="520" width="140" height="70" rx="8" fill="#e8c88a" stroke="#6b3a1c" stroke-width="6"/><circle cx="530" cy="556" r="14" fill="#b82a1e"/></g>'
    c += f'<use id="s{n}_fig" href="#manW" x="270" y="1040" transform="scale(1)"/>'
    js(f"tl.to('#s{n}_plot',{{opacity:1,duration:.7,ease:'power2.out'}},{a+.3:.2f});tl.fromTo('#s{n}_sign',{{opacity:0,y:-120}},{{opacity:1,y:0,duration:.35,ease:'bounce.out'}},{a+1.4:.2f});")
    cam(n, a, d, 'in', '540 800')
    return c, 'dawn'

@shot(2, 1.0, dy=-290)
def s_plot_to_altar(n, a, d):
    c = f'<use id="s{n}_plot" href="#plotP" x="540" y="860" transform="scale(1.35)" fill="url(#gGold)" stroke="#fff3c4" stroke-width="8"/>'
    c += f'<g id="s{n}_room" opacity="0"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gRoom)"/><rect x="-300" y="1040" width="1680" height="1100" fill="#2a0e08"/><circle cx="540" cy="760" r="620" fill="url(#gGlow)"/>'
    c += f'<g id="s{n}_alt">{altar(n,540,980)}</g></g>'
    js(f"tl.to('#s{n}_room',{{opacity:1,duration:.5,ease:'power2.inOut'}},{a+d*.45:.2f});tl.to('#s{n}_plot',{{scale:1.7,opacity:0,duration:.5}},{a+d*.45:.2f});flame_{n}();")
    js(f"function flame_{n}(){{tl.to('.s{n}_fl',{{scaleY:1.22,transformOrigin:'50% 100%',duration:.17,yoyo:true,repeat:{max(1,int(d/.17))},ease:'sine.inOut'}},{a:.2f});}}")
    cam(n, a, d, 'out', '540 860')
    return c, 'dawn'

@shot(3, 1.0, dy=-290)
def s_altar_unlit(n, a, d):
    c = f'<g>{altar(n,540,1000,lamp=True)}</g>' + sticks(n, 540, 930, 3, lit=False, ln=210)
    c += f'<use href="#manW" x="300" y="1330" transform="scale(1.35)"/>'
    flames(n, a, d); cam(n, a, d, 'in', '540 850')
    return c, 'room'

@shot(4, 1.0, dy=-290)
def s_ghost_beside(n, a, d):
    c = altar(n, 540, 980) + '<use id="s%d_fig" href="#manW" x="330" y="1330" transform="scale(1.35)"/>' % n
    c += f'<use id="s{n}_gh" href="#ghostF" x="770" y="1330" opacity="0" transform="scale(1.35)"/>'
    js(f"tl.to('#s{n}_gh',{{opacity:.55,duration:1.1,ease:'sine.out'}},{a+.5:.2f});")
    flames(n, a, d); cam(n, a, d, 'panL', '540 900')
    return c, 'room'

@shot(5, 1.0, dy=-290)
def s_ghost_shoulder(n, a, d):
    c = altar(n, 540, 880) + f'<use href="#manW" x="440" y="1360" transform="scale(1.25)"/>'
    c += f'<use id="s{n}_gh" href="#ghostF" x="690" y="1360" opacity=".5" transform="scale(1.25)"/>'
    c += f'<path id="s{n}_arm" d="M640 1130 Q570 1090 520 1150" fill="none" stroke="#ece8ff" stroke-width="30" stroke-linecap="round" opacity="0"/>'
    js(f"tl.to('#s{n}_arm',{{opacity:.6,duration:.6}},{a+.8:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 1000')
    return c, 'room'

@shot(6, 1.0, dy=-290)
def s_bowl_drop(n, a, d):
    c = altar(n, 540, 900, photo=False)
    c += f'<use href="#kid" x="440" y="1360" transform="scale(1.6)"/>'
    c += f'<ellipse id="s{n}_bw" cx="380" cy="960" rx="46" ry="22" fill="#d9a840"/>'
    c += f'<use id="s{n}_gh" href="#ghostF" x="780" y="1360" opacity=".5" transform="scale(1.4)"/>'
    js(f"tl.fromTo('#s{n}_bw',{{y:0}},{{y:360,duration:.5,ease:'power2.in'}},{a+.6:.2f});tl.to('#s{n}_bw',{{rotation:40,svgOrigin:'380 1320',duration:.2}},{a+1.1:.2f});")
    flames(n, a, d); cam(n, a, d, 'hold', '540 900')
    return c, 'room'
@shot(6, 1.0, dy=-290)
def s_ghost_shield(n, a, d):
    c = altar(n, 540, 900, photo=False)
    c += f'<use href="#kid" x="500" y="1360" transform="scale(1.6)"/>'
    c += f'<use href="#ghostF" x="740" y="1360" opacity=".55" transform="scale(1.5)"/>'
    c += f'<path id="s{n}_arm" d="M690 1020 Q600 960 520 1040" fill="none" stroke="#ece8ff" stroke-width="34" stroke-linecap="round" opacity="0"/>'
    js(f"tl.to('#s{n}_arm',{{opacity:.7,duration:.5}},{a+.5:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 1000')
    return c, 'room'

@shot(7, 1.0, dy=-140)
def s_four_events(n, a, d):
    c = ''
    cells = [(300, 520, 'cưới'), (780, 520, 'sinh'), (300, 980, 'nhà'), (780, 980, 'đi')]
    for k, (x, y, t) in enumerate(cells):
        c += f'<g id="s{n}_c{k}" opacity="0"><rect x="{x-210}" y="{y-200}" width="420" height="400" rx="26" fill="#f4e4c0" stroke="#6b3a1c" stroke-width="8"/>'
        if t == 'cưới':
            c += f'<circle cx="{x-60}" cy="{y-20}" r="30" fill="#b82a1e"/><circle cx="{x+60}" cy="{y-20}" r="30" fill="#b82a1e"/><path d="M{x-100} {y+130} L{x-60} {y+10} L{x-20} {y+130}Z" fill="#b82a1e"/><path d="M{x+20} {y+130} L{x+60} {y+10} L{x+100} {y+130}Z" fill="#1c1410"/>'
        elif t == 'sinh':
            c += f'<path d="M{x-110} {y+30} Q{x} {y+130} {x+110} {y+30}Z" fill="#c9a06a" stroke="#6b3a1c" stroke-width="5"/><circle cx="{x}" cy="{y+10}" r="34" fill="#e8c49a"/>'
        elif t == 'nhà':
            c += f'<polygon points="{x-130},{y+20} {x},{y-90} {x+130},{y+20}" fill="#6b3a1c"/><rect x="{x-100}" y="{y+20}" width="200" height="110" fill="#c9a06a"/><rect x="{x-24}" y="{y+60}" width="48" height="70" fill="#3a2010"/>'
        else:
            c += f'<path d="M{x-130} {y+110} Q{x-20} {y+40} {x+120} {y-20}" fill="none" stroke="#9a6a3c" stroke-width="22" stroke-linecap="round"/><circle cx="{x+60}" cy="{y-40}" r="24" fill="#e8c49a"/><rect x="{x+44}" y="{y-16}" width="32" height="70" rx="10" fill="#4a5a3a"/>'
        c += sticks(n, x + 140, y + 190, 1, ln=110, tag='st') + '</g>'
        js(f"tl.fromTo('#s{n}_c{k}',{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:'back.out(2)'}},{a+.2+k*(d-.6)/4:.2f});")
    embers(n, a, d); cam(n, a, d, 'hold', '540 760')
    return c, 'room'

@shot(8, 1.0, dy=-120)
def s_nhang_light(n, a, d):
    c = bg_room(n) if False else ''
    c += f'<use href="#lampG" x="540" y="1000"/><ellipse class="s{n}_fl" cx="540" cy="928" rx="22" ry="48" fill="#ffb347"/><ellipse cx="540" cy="936" rx="10" ry="26" fill="#fff0b0"/>'
    c += f'<g id="s{n}_stk"><line x1="720" y1="460" x2="640" y2="800" stroke="#a0481c" stroke-width="14" stroke-linecap="round"/><circle id="s{n}_tip" cx="640" cy="800" r="14" fill="#6a3010"/></g>'
    c += smoke(n, 560, 870, 0, 'sm', h=500)
    js(f"tl.to('#s{n}_stk',{{x:-100,y:140,duration:.9,ease:'power2.inOut'}},{a+.2:.2f});tl.to('#s{n}_tip',{{fill:'#ff7a2a',attr:{{r:18}},duration:.3}},{a+1.2:.2f});")
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:2,ease:'sine.out'}},{a+1.4:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 850')
    return c, 'room'

@shot(9, 1.0)
def s_smoke_to_plot(n, a, d):
    c = '<rect x="-300" y="-300" width="1680" height="760" fill="#2a1008"/>'
    c += f'<rect x="300" y="360" width="480" height="560" rx="14" fill="#1c0705" stroke="#6b3a1c" stroke-width="16"/><rect x="330" y="390" width="420" height="500" fill="url(#gDawn)"/>'
    c += f'<use id="s{n}_plot" href="#plotP" x="540" y="700" fill="url(#gGold)" stroke="#fff3c4" stroke-width="6" transform="scale(.8)" opacity=".4"/>'
    c += f'<g id="s{n}_sign" opacity="0"><rect x="530" y="560" width="10" height="110" fill="#6b3a1c"/><rect x="480" y="530" width="110" height="52" rx="6" fill="#e8c88a" stroke="#6b3a1c" stroke-width="5"/></g>'
    c += smoke(n, 540, 1100, 0, 'sm', h=700, op=.8) + smoke(n, 470, 1100, 0, 'sm', h=620, op=.7)
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:1.8,stagger:.3,ease:'sine.out'}},{a+.2:.2f});tl.to('#s{n}_plot',{{opacity:1,duration:.8}},{a+1.4:.2f});tl.to('#s{n}_sign',{{opacity:1,duration:.4}},{a+2.2:.2f});")
    cam(n, a, d, 'in', '540 700')
    return c, 'room'

@shot(10, 1.0)
def s_ground_open(n, a, d):
    c = f'<use id="s{n}_plot" href="#plotP" x="540" y="560" fill="url(#gGold)" stroke="#fff3c4" stroke-width="6"/>'
    c += f'<rect id="s{n}_gap" x="-300" y="620" width="1680" height="0" fill="#2e180c"/>'
    js(f"tl.to('#s{n}_plot',{{scale:.45,y:-60,duration:{d:.2f},ease:'power2.inOut'}},{a:.2f});tl.to('#s{n}_gap',{{attr:{{height:700}},duration:{d*.8:.2f}}},{a+.2:.2f});")
    cam(n, a, d, 'fall', '540 900')
    return c, 'earth'

@shot(11, 1.0)
def s_dig(n, a, d):
    c = f'<use id="s{n}_boat" href="#boatH" x="540" y="1050" transform="scale(1.35)" opacity="0"/>'
    c += f'<g id="s{n}_cov"><rect x="-300" y="800" width="1680" height="500" fill="url(#gEarth)"/></g>'
    js(f"tl.to('#s{n}_boat',{{opacity:1,duration:.4}},{a+.4:.2f});tl.to('#s{n}_cov',{{y:520,duration:{d*.8:.2f},ease:'power1.inOut'}},{a+.4:.2f});")
    c += f'<text x="540" y="560" text-anchor="middle" font-size="120" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="10" paint-order="stroke" font-family="Noto Serif,serif" id="s{n}_yr" opacity="0">2.500 năm</text>'
    js(f"tl.to('#s{n}_yr',{{opacity:1,duration:.4}},{a+d*.55:.2f});")
    cam(n, a, d, 'in', '540 1000')
    return c, 'earth'

@shot(12, 1.0)
def s_boat_count(n, a, d):
    c = f'<use href="#boatH" x="540" y="1000" transform="scale(1.5)"/><use href="#boatH" x="540" y="1000" transform="scale(1.5)" opacity="0"/>'
    ids = ['drumB', 'vase', 'bellB', 'axeB', 'ringB']
    items = ''
    for k in range(14):
        x = 270 + (k % 7) * 90; y = 900 - (k // 7) * 70
        items += f'<use class="s{n}_it" href="#{ids[k % 5]}" x="{x}" y="{y}" transform="scale(1.35)" opacity="0"/>'
    c += items
    c += f'<text id="s{n}_cnt" x="540" y="560" text-anchor="middle" font-size="260" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="14" paint-order="stroke" font-family="Noto Serif,serif">0</text>'
    js(f"var c{n}={{v:0}};tl.to(c{n},{{v:107,duration:{d*.8:.2f},ease:'power1.out',onUpdate:function(){{document.getElementById('s{n}_cnt').textContent=Math.round(c{n}.v)}}}},{a+.2:.2f});")
    js(f"tl.to('.s{n}_it',{{opacity:1,duration:.2,stagger:{d*.7/14:.3f}}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 900')
    return c, 'earth'

@shot(13, 1.0)
def s_boat_river(n, a, d):
    c = f'<g id="s{n}_bt"><use href="#boatH" x="540" y="900" transform="scale(1.2)"/><circle class="s{n}_em" cx="540" cy="760" r="26" fill="#ffd27a"/><circle cx="540" cy="760" r="90" fill="url(#gGlow)"/></g>'
    js(f"tl.fromTo('#s{n}_bt',{{x:-520}},{{x:420,duration:{d:.2f},ease:'none'}},{a:.2f});")
    wave(n, a, d); embers(n, a, d); cam(n, a, d, 'panR', '540 900')
    return c, 'night'

@shot(14, 1.0)
def s_items_glow(n, a, d):
    c = ''
    ids = ['drumB', 'vase', 'bellB', 'axeB', 'ringB']
    for k in range(12):
        x = 180 + (k % 6) * 140; y = 700 + (k // 6) * 220
        c += f'<g class="s{n}_it" opacity="0"><circle cx="{x}" cy="{y-30}" r="80" fill="url(#gGlow)"/><use href="#{ids[k%5]}" x="{x}" y="{y}" transform="translate(0,0) scale(1.4)"/></g>'
    js(f"tl.to('.s{n}_it',{{opacity:1,duration:.3,stagger:{d*.6/12:.3f}}},{a+.2:.2f});tl.to('#s{n}_dk',{{opacity:1,duration:{d*.4:.2f}}},{a+d*.6:.2f});")
    c += f'<rect id="s{n}_dk" x="-300" y="-300" width="1680" height="2600" fill="#0a0302" opacity="0"/>'
    cam(n, a, d, 'out', '540 800')
    return c, 'dark'

@shot(15, 1.0, dy=-100)
def s_boat_to_seal(n, a, d):
    c = f'<use id="s{n}_boat" href="#boatH" x="540" y="780" transform="scale(1.3)" fill="#ffd24a"/>'
    c += f'<use id="s{n}_plot" href="#plotP" x="540" y="780" fill="url(#gGold)" stroke="#fff3c4" stroke-width="6" opacity="0" transform="scale(1.1)"/>'
    c += f'<g id="s{n}_sc" opacity="0"><rect x="250" y="560" width="580" height="700" rx="20" fill="#f1e2bd" stroke="#8a5a34" stroke-width="10"/>'
    for k in range(7): c += f'<rect x="300" y="{620+k*70}" width="{440 if k%3 else 380}" height="12" rx="6" fill="#8a7a5a"/>'
    c += '</g>'
    c += f'<g id="s{n}_seal" opacity="0"><rect x="470" y="400" width="140" height="140" rx="14" fill="#b82a1e"/><rect x="500" y="540" width="80" height="60" fill="#8a1a10"/></g>'
    c += f'<rect id="s{n}_st" x="425" y="1000" width="230" height="170" rx="10" fill="#b82a1e" opacity="0"/>'
    js(f"tl.to('#s{n}_boat',{{opacity:0,duration:.4}},{a+.2:.2f});tl.to('#s{n}_plot',{{opacity:1,duration:.4}},{a+.2:.2f});tl.to('#s{n}_plot',{{opacity:0,duration:.3}},{a+.9:.2f});tl.to('#s{n}_sc',{{opacity:1,duration:.4}},{a+.8:.2f});")
    js(f"tl.fromTo('#s{n}_seal',{{opacity:0,y:-200}},{{opacity:1,y:0,duration:.35,ease:'power3.in'}},{a+1.5:.2f});tl.to('#s{n}_st',{{opacity:.9,duration:.05}},{a+1.85:.2f});")
    cam(n, a, d, 'in', '540 800')
    return c, 'room'

@shot(16, 1.0, dy=-60)
def s_plot_sign_lamp(n, a, d):
    c = f'<use href="#plotP" x="540" y="1000" fill="url(#gGold)" stroke="#fff3c4" stroke-width="6" transform="scale(1.4)"/>'
    c += f'<rect x="525" y="640" width="16" height="190" fill="#6b3a1c"/><rect x="450" y="600" width="170" height="80" rx="8" fill="#e8c88a" stroke="#6b3a1c" stroke-width="6"/><circle cx="535" cy="640" r="16" fill="#b82a1e"/>'
    c += f'<use href="#lampG" x="250" y="1010"/><ellipse class="s{n}_fl" cx="250" cy="942" rx="16" ry="38" fill="#ffb347"/>'
    c += '<path d="M770 1010 Q800 880 880 880 Q960 880 980 1010Z" fill="#8a8e96" stroke="#4a4e56" stroke-width="6"/><rect x="800" y="990" width="170" height="26" fill="#4a4e56"/>'
    flames(n, a, d); cam(n, a, d, 'in', '540 800')
    return c, 'dawn'

@shot(17, 1.0, dy=-250)
def s_two_arrows(n, a, d):
    c = altar(n, 540, 940, photo=False, lamp=True) + sticks(n, 540, 870, 2, ln=180)
    c += f'<path class="s{n}_ar" d="M470 720 Q260 600 150 420" fill="none" stroke="#ffd24a" stroke-width="22" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/><polygon id="s{n}_h1" points="110,380 190,396 138,450" fill="#ffd24a" opacity="0"/>'
    c += f'<path class="s{n}_ar" d="M610 720 Q820 600 930 420" fill="none" stroke="#ffd24a" stroke-width="22" stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520"/><polygon id="s{n}_h2" points="970,380 890,396 942,450" fill="#ffd24a" opacity="0"/>'
    js(f"tl.to('.s{n}_ar',{{strokeDashoffset:0,duration:.8,stagger:.25,ease:'power2.out'}},{a+.4:.2f});tl.to('#s{n}_h1',{{opacity:1,duration:.1}},{a+1.15:.2f});tl.to('#s{n}_h2',{{opacity:1,duration:.1}},{a+1.4:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'in', '540 800')
    return c, 'room'

@shot(18, 1.0, dy=-290)
def s_north_book(n, a, d):
    c = altar(n, 540, 1000, photo=False, lamp=False)
    c += f'<path class="s{n}_ar" d="M540 200 L540 620" fill="none" stroke="#c9a06a" stroke-width="20" stroke-dasharray="460" stroke-dashoffset="460" stroke-linecap="round"/>'
    c += f'<g id="s{n}_bk"><rect x="440" y="300" width="200" height="140" rx="10" fill="#f1e2bd" stroke="#8a5a34" stroke-width="8"/><line x1="540" y1="300" x2="540" y2="440" stroke="#8a5a34" stroke-width="6"/></g>'
    js(f"tl.to('.s{n}_ar',{{strokeDashoffset:0,duration:.6}},{a+.2:.2f});tl.fromTo('#s{n}_bk',{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.3}},{a+.2:.2f});tl.to('#s{n}_bk',{{y:540,duration:.8,ease:'power2.in'}},{a+.9:.2f});")
    cam(n, a, d, 'in', '540 800')
    return c, 'room'
@shot(18, 1.0, dy=-290)
def s_incense_first(n, a, d):
    c = altar(n, 540, 1000, photo=False, lamp=True) + sticks(n, 540, 930, 3, ln=220) + smoke(n, 506, 700, 0, 'sm', h=420) + smoke(n, 574, 700, 0, 'sm', h=420)
    c += f'<g id="s{n}_bk" opacity="0"><rect x="440" y="170" width="200" height="140" rx="10" fill="#f1e2bd" stroke="#8a5a34" stroke-width="8"/></g>'
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:1.4,stagger:.2}},{a:.2f});tl.fromTo('#s{n}_bk',{{y:-200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},{a+d*.6:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'out', '540 800')
    return c, 'room'

@shot(19, 1.0)
def s_old_field(n, a, d):
    c = '<use href="#plotP" x="540" y="900" fill="url(#gGold)" stroke="#fff3c4" stroke-width="6" transform="scale(1.3)"/>'
    c += '<use href="#plotP" x="140" y="840" fill="#93b858" stroke="#4f6e2c" stroke-width="4"/><use href="#plotP" x="940" y="840" fill="#7ea34a" stroke="#4f6e2c" stroke-width="4"/>'
    c += f'<use id="s{n}_fig" href="#manO" x="330" y="1040" transform="scale(1.3)"/>'
    js(f"tl.from('#s{n}_fig',{{opacity:0,duration:.8}},{a+.2:.2f});")
    cam(n, a, d, 'panR', '540 800')
    return c, 'dusk'

@shot(20, 1.0, dy=-290)
def s_feast_to_stick(n, a, d):
    c = f'<use href="#altarT" x="540" y="1000"/>'
    feast = f'<g id="s{n}_fe">' + ''.join(f'<ellipse cx="{300+k*120}" cy="{970 - (k%2)*10}" rx="52" ry="20" fill="#e8d4a0" stroke="#8a5a34" stroke-width="4"/><circle cx="{300+k*120}" cy="{940-(k%2)*10}" r="30" fill="{["#b82a1e","#8aa84a","#d9a840"][k%3]}"/>' for k in range(5)) + '</g>'
    c += feast + sticks(n, 540, 800, 1, ln=250) + smoke(n, 540, 540, 0, 'sm', h=400)
    js(f"tl.to('#s{n}_fe',{{opacity:0,duration:{d*.5:.2f}}},{a+d*.3:.2f});tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:1.5}},{a+.8:.2f});")
    embers(n, a, d); cam(n, a, d, 'in', '540 820')
    return c, 'room'

@shot(21, 1.0, dy=-230)
def s_three_altars(n, a, d):
    c = ''
    for k, (x, cnt) in enumerate([(200, 1), (540, 3), (880, 2)]):
        c += f'<g transform="translate({x},0) scale(.42) translate({-x/.42+x/.42*0},0)"></g>'
    out = ''
    for k, (x, cnt) in enumerate([(200, 1), (540, 3), (880, 2)]):
        out += f'<g transform="translate({x-540*.36},{780-1000*.36}) scale(.36)">{altar(n, 540, 1000, photo=(k!=1), lamp=True)}{sticks(n, 540, 930, cnt, ln=220)}</g>'
        out += smoke(n, x, 620, 0, 'sm', h=260)
    c = out
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:1.6,stagger:.3}},{a+.3:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'hold', '540 800')
    return c, 'room'

@shot(22, 1.0, dy=-290)
def s_old_altar(n, a, d):
    c = altar(n, 540, 920) + sticks(n, 540, 850, 3, ln=200) + smoke(n, 506, 640, 0, 'sm', h=340) + smoke(n, 574, 640, 0, 'sm', h=340)
    c += f'<use href="#manO" x="360" y="1330" transform="scale(1.4)"/><use id="s{n}_gh" href="#ghostF" x="730" y="1330" opacity=".45" transform="scale(1.4)"/>'
    c += '<rect x="940" y="380" width="200" height="300" rx="12" fill="url(#gDawn)" stroke="#6b3a1c" stroke-width="10"/><use href="#plotP" x="1040" y="620" fill="url(#gGold)" stroke="#fff3c4" stroke-width="3" transform="translate(0,0) scale(.35)"/>'
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:1.6,stagger:.3}},{a+.3:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'panL', '540 900')
    return c, 'room'

@shot(23, 1.0, dy=-100)
def s_house_q(n, a, d):
    c = '<polygon points="140,420 540,200 940,420" fill="#6b3a1c"/><rect x="170" y="420" width="740" height="660" fill="#c9a06a" stroke="#6b3a1c" stroke-width="8"/>'
    for k, x in enumerate((180, 420, 660)):
        c += f'<rect class="s{n}_rm" x="{x+10}" y="450" width="220" height="610" fill="#3a0f0a" stroke="#6b3a1c" stroke-width="6"/><rect x="{x+60}" y="900" width="120" height="30" fill="#6b3a1c"/><ellipse class="s{n}_rl" cx="{x+120}" cy="880" rx="14" ry="30" fill="#ffb347" opacity="0"/>'
    c += f'<text id="s{n}_q" x="540" y="960" text-anchor="middle" font-size="260" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="14" paint-order="stroke" font-family="Noto Serif,serif" opacity="0">?</text>'
    js(f"tl.to('.s{n}_rl',{{opacity:1,duration:.3,stagger:.5}},{a+.3:.2f});tl.to('#s{n}_q',{{opacity:1,duration:.3}},{a+d*.5:.2f});")
    cam(n, a, d, 'in', '540 800')
    return c, 'dusk'

@shot(24, 1.0, dy=-290)
def s_three_bowl(n, a, d):
    c = altar(n, 540, 1000, photo=False, lamp=False)
    c += '<use href="#manO" x="230" y="1330" transform="scale(1.3)"/><use href="#manW" x="540" y="1330" transform="scale(1.3)"/><use href="#kid" x="850" y="1330" transform="scale(1.7)"/>'
    c += f'<text id="s{n}_q" x="540" y="620" text-anchor="middle" font-size="230" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="14" paint-order="stroke" font-family="Noto Serif,serif" opacity="0">?</text>'
    js(f"tl.to('#s{n}_q',{{opacity:1,duration:.3}},{a+.6:.2f});")
    cam(n, a, d, 'in', '540 900')
    return c, 'room'

@shot(25, 1.0)
def s_end_comment(n, a, d):
    c = '<use href="#manW" x="540" y="1040" transform="scale(1.3)"/>'
    c += f'<g id="s{n}_bb"><rect x="190" y="360" width="700" height="190" rx="50" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><polygon points="500,548 560,548 520,620" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><rect x="496" y="542" width="70" height="14" fill="#fff3d6"/>'
    c += '<text x="540" y="475" text-anchor="middle" font-size="86" font-weight="900" fill="#4a1814" font-family="Noto Serif,serif">Bình luận nhé!</text></g>'
    js(f"tl.from('#s{n}_bb',{{scale:.5,opacity:0,svgOrigin:'540 600',duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800')
    return c, 'dusk'

BGS = {'dawn': lambda n: bg_field(n, 'dawn'), 'dawn_nofield': lambda n: '<rect x="-300" y="-300" width="1680" height="2600" fill="#93b858"/>', 'dusk': lambda n: bg_field(n, 'dusk'),
       'room': bg_room, 'earth': bg_earth, 'night': bg_night, 'dark': bg_dark}

# ---------- ghép ----------
def build():
    # chia cảnh
    byrow = {}
    for r, w, f, dy in SCENES: byrow.setdefault(r, []).append((w, f, dy))
    plan = []
    for r in range(N):
        shots = byrow.get(r, [])
        if not shots: raise SystemExit(f'thiếu cảnh cho câu {r+1}')
        a0, b0 = REG[r], REG[r + 1]
        tw = sum(x[0] for x in shots); t = a0
        for w, f, dy in shots:
            dd = (b0 - a0) * w / tw
            plan.append((r, round(t, 2), round(dd, 2), f, dy)); t += dd
    htmls = []
    for k, (r, a, d, f, dy) in enumerate(plan):
        n = k + 1
        content, bgk = f(n, a, d)
        content += ''.join(f'<circle class="s{n}_mt" cx="{rnd.randint(60,1020)}" cy="{rnd.randint(520,1000)}" r="{rnd.choice([2,3,4,5])}" fill="#ffe9a8" opacity=".{rnd.randint(2,5)}"/>' for _ in range(14))
        js(f"tl.to('.s{n}_mt',{{y:-300,x:'+=26',duration:{d+.4:.2f},ease:'none',stagger:.05}},{max(0,a-.2):.2f});")
        js(f"if(document.getElementById('s{n}_far'))tl.fromTo('#s{n}_far',{{x:14}},{{x:-24,duration:{d+.3:.2f},ease:'none'}},{max(0,a-.1):.2f});if(document.getElementById('s{n}_near'))tl.fromTo('#s{n}_near',{{x:-8}},{{x:10,duration:{d+.3:.2f},ease:'none'}},{max(0,a-.1):.2f});")
        if f'id="s{n}_gh"' in content: js(f"tl.to('#s{n}_gh',{{y:-14,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});")
        bgsvg = BGS[bgk if bgk != 'dawn_nofield' else 'dawn_nofield'](n)
        if bgk == 'dawn_nofield': bgsvg = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDawn)"/>{cloud(300,200,1.2,.5)}</g><g id="s{n}_near">' + field_rows(300, 8, 6, 1.0) + '</g>'
        sA = max(0, a - .14); sD = round(d + (.28 if a > 0 else .14), 2)
        if a + d >= TOTAL - .05: sD = round(TOTAL - sA, 2)
        htmls.append(f'''  <div id="s{n}" class="scene clip" data-start="{sA:.2f}" data-duration="{sD:.2f}" data-track-index="{n % 2}">
    <svg viewBox="0 0 1080 1920"><g id="s{n}_cam">{bgsvg}<g transform="translate(0,{dy})">{fix(content)}</g></g></svg>
  </div>''')
        fi = 0 if a == 0 else .14
        js(f"tl.fromTo('#s{n}',{{opacity:{0 if a>0 else 1}}},{{opacity:1,duration:{fi:.2f}}},{sA:.2f});tl.to('#s{n}',{{opacity:0,duration:.14}},{a+d:.2f});" if a + d < TOTAL - .05 else f"tl.fromTo('#s{n}',{{opacity:0}},{{opacity:1,duration:.14}},{sA:.2f});")
    return htmls, plan

BRK = set('là thì nên bị khỏi ra và cho để còn nhưng vì với khi rồi chứ mà sang từ trong ở'.split())
def chunks(words):
    out = []; cur = []
    clen = lambda c: sum(len(x[0]) for x in c) + len(c) - 1
    for w in words:
        if cur and clen(cur + [w]) > 16: out.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.,?!]$', w[0]): out.append(cur); cur = []
    if cur: out.append(cur)
    m = []
    for c in out:
        if m and len(c) == 1 and clen(m[-1] + c) <= 18: m[-1] += c
        else: m.append(c)
    if len(m) > 1 and len(m[0]) == 1 and clen(m[0] + m[1]) <= 18: m[1] = m[0] + m[1]; m = m[1:]
    return m

htmls, plan = build()
CH = chunks(WORDS)
cap_html = ''.join('<div class="chunk" id="ck%d">%s</div>' % (ci, ''.join('<span class="w" id="w%d_%d">%s</span>' % (ci, wi, w[0]) for wi, w in enumerate(ch))) for ci, ch in enumerate(CH))
cap_js = []
for ci, ch in enumerate(CH):
    a0 = ch[0][1]; b0 = max(ch[-1][2] + .15, a0 + .55)
    if ci + 1 < len(CH): b0 = min(b0, CH[ci + 1][0][1] - .03)
    cap_js.append(f"tl.set('#ck{ci}',{{opacity:1}},{a0:.2f});tl.fromTo('#ck{ci}',{{y:26}},{{y:0,duration:.16,ease:'power3.out'}},{a0:.2f});tl.set('#ck{ci}',{{opacity:0}},{b0:.2f});")
    for wi, w in enumerate(ch):
        cap_js.append(f"tl.to('#w{ci}_{wi}',{{color:'#ffd24a',scale:1.1,duration:.09,ease:'power2.out'}},{w[1]:.2f});tl.to('#w{ci}_{wi}',{{color:'#fff8e6',scale:1,duration:.16}},{max(w[2]-.02,w[1]+.1):.2f});")

doc = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="gsap.min.js"></script>
<style>
  :root{{--ground:#2a0c08;--ink:#fff8e6;--gold:#ffd24a}}
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--ground)}}
  #root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Noto Sans",sans-serif}}
  .scene{{position:absolute;inset:0;overflow:hidden}}
  .scene svg{{position:absolute;inset:0;width:1080px;height:1920px}}
  #vig{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 42%,rgba(30,8,4,0) 48%,rgba(30,8,4,.5) 100%)}}
  #grain{{position:absolute;inset:0;pointer-events:none;opacity:.08;mix-blend-mode:overlay;background-size:220px;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='4'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}}
  #title{{position:absolute;left:100px;right:100px;top:380px;text-align:center;font-family:"Noto Sans",sans-serif;font-weight:900;color:#fff3d6;text-shadow:-5px -5px 0 #2a0c08,5px -5px 0 #2a0c08,-5px 5px 0 #2a0c08,5px 5px 0 #2a0c08,0 10px 24px rgba(0,0,0,.6)}}
  #title .t1{{font-size:78px;line-height:1.2}}#title .t2{{font-size:112px;line-height:1.15;color:#ffd24a}}
  #warm{{position:absolute;inset:0;pointer-events:none;background:rgba(255,170,70,.05)}}
  #caps{{position:absolute;left:120px;right:300px;top:1100px;height:200px}}
  .chunk{{position:absolute;left:0;right:0;top:0;text-align:center;opacity:0;font-weight:800;font-size:64px;line-height:1.24;color:var(--ink)}}
  .w{{display:inline-block;margin:0 .16em;color:#d9ceb4;text-shadow:-4px -4px 0 #140604,4px -4px 0 #140604,-4px 4px 0 #140604,4px 4px 0 #140604,0 6px 14px rgba(0,0,0,.75)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>
  <audio id="voice" src="assets/voice.mp3" data-start="{LEAD}" data-duration="98.4" data-track-index="9" data-volume="1"></audio>
  <audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
{chr(10).join(htmls)}
  <div id="warm"></div><div id="vig"></div><div id="grain"></div>
  <div id="title" class="clip" data-start="0" data-duration="2.6" data-track-index="6"><div class="t1">Vì sao người Việt</div><div class="t2">THỜ TỔ TIÊN?</div></div>
  <div id="caps" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="5">{cap_html}</div>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(JS)}
{chr(10).join(cap_js)}
tl.fromTo('#title',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:'power3.out'}},.05);tl.to('#title',{{opacity:0,y:-20,duration:.5}},2.1);
window.__timelines=window.__timelines||{{}};window.__timelines['main']=tl;tl.seek(0);
</script>
</body>
</html>
'''
open(os.path.join(HERE, 'index.html'), 'w').write(doc)
json.dump({'total': TOTAL, 'lead': LEAD, 'plan': [(r, a, d, f.__name__) for r, a, d, f, dy in plan], 'rows': list(zip(RS, RE))}, open(os.path.join(HERE, 'timing.json'), 'w'), ensure_ascii=False)
print('ok', len(plan), 'cảnh', TOTAL, 's', file=sys.stderr)
