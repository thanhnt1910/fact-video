#!/usr/bin/env python3
# Sinh composition HyperFrames cho tập 10 tên xấu (hướng B) từ mốc từ của giọng đọc.
import json, re, difflib, math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ASR = sys.argv[1] if len(sys.argv) > 1 else ''
LEAD = 0.5
ROWS = [
 "Trưa nắng, bé Bin nằm ngủ trên chiếc phản, hai chân quay thẳng ra cửa.",
 "Bà đi ngang, thấy vậy liền khẽ xoay bé lại, cho chân quay vào trong.",
 "Bin tỉnh giấc, dụi mắt hỏi, bà ơi, sao bà xoay con?",
 "Bà cười, ông bà dặn rồi, ngủ chân quay ra cửa là không nên.",
 "Người xưa bảo ngủ như vậy dễ gặp ác mộng, giấc ngủ không yên.",
 "Tin hay không tùy mỗi nhà, nhưng bà còn một lý do đời thường nữa.",
 "Cửa là lối ra vào, nằm chân ra cửa là nằm ngay giữa dòng gió.",
 "Trưa nắng, gió lùa qua cửa, thổi thẳng vào hai bàn chân.",
 "Ngủ một lúc, chân lạnh buốt, tỉnh dậy dễ mỏi và nhức.",
 "Bà bảo, còn nữa, chân nằm sát cửa thì người đi qua dễ vấp phải.",
 "Nhất là ông đang bưng nồi canh nóng đi qua, không thấy bàn chân bé nhô ra.",
 "Vấp một cái là canh đổ, bé bỏng, ông cũng ngã.",
 "Bin nghe vậy, nhớ ra lần trước ngủ chân ra cửa, tỉnh dậy lạnh cả chân.",
 "Bà bảo, nằm quay chân vào trong, gió khỏi lùa, người đi qua khỏi vấp.",
 "Bin tự xoay người, kéo chăn đắp kín hai chân.",
 "Bà kéo tấm rèm, khép bớt cánh cửa, nắng dịu hẳn.",
 "Bin hỏi, vậy lúc nào ngủ cũng phải quay chân vào trong ạ?",
 "Bà bảo, nhà nào cũng có chỗ riêng, cứ chọn chỗ nằm tránh luồng gió và lối đi.",
 "Nằm trong góc, chân hướng vào tường, vừa ấm vừa yên.",
 "Bin lại nhắm mắt, hơi thở đều đều.",
 "Bà ngồi quạt cho bé, mỉm cười.",
 "Lời dặn tránh chân ra cửa là quan niệm cũ về giấc ngủ yên, và cũng giữ cho chân khỏi gió, người đi qua khỏi vấp.",
 "Nhà bạn có ai dặn không nằm quay chân ra cửa không?",
 "Bình luận cho mình biết."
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
for _k in range(len(TOK) - 1):
    if TOK[_k][1] == 'bốn' and TOK[_k + 1][1] == 'nỗi': TOK[_k][0] = '4'
    if TOK[_k][1] == 'hai' and TOK[_k + 1][1] == 'ngón': TOK[_k][0] = '2'
while i < len(TOK):
    seq = [x[1] for x in TOK[i:i + 2]]
    rep = {('mùng', 'bốn'): 'mùng 4', ('mùng', 'bảy'): 'mùng 7', ('tháng', 'bảy'): 'tháng 7', ('một', 'trăm'): '100', ('hai', 'kỳ'): '2 kỳ'}
    if tuple(seq) in rep:
        t = tuple(seq)
        if t == ('hai', 'kỳ') or t[0] in ('mùng', 'tháng'):
            WORDS.append([rep[t], TOK[i][2], TOK[i + 1][3]]); i += 2; continue
        if t == ('một', 'trăm') and i + 2 < len(TOK) and TOK[i + 2][1] == 'năm':
            WORDS.append(['100', TOK[i][2], TOK[i + 1][3]]); i += 2; continue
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

def bg_street(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDusk)"/>'
    out += '<circle cx="880" cy="300" r="140" fill="#f4eed8" opacity=".12"/><circle cx="880" cy="300" r="66" fill="#f4eed8"/>' + cloud(240, 360, 1.0, .4)
    cols = ['#7a4a30', '#8a5236', '#6e4430']
    for k, x in enumerate((-20, 330, 700)):
        w = 380 if k != 1 else 370
        out += f'<rect x="{x}" y="640" width="{w}" height="400" fill="{cols[k]}" stroke="#2a1408" stroke-width="6"/><rect x="{x-8}" y="620" width="{w+16}" height="34" fill="#3a1a0c"/>'
        out += f'<path d="M{x+10} 654 L{x+w-10} 654 L{x+w-40} 760 L{x+40} 760Z" fill="{"#c0392b" if k != 1 else "#d8a030"}" stroke="#2a1408" stroke-width="5"/>'
        out += f'<rect x="{x+50}" y="790" width="{w-100}" height="250" fill="#2a1208" stroke="#1a0a04" stroke-width="5"/><rect x="{x+70}" y="810" width="{w-140}" height="210" fill="#ffd488" opacity=".35"/>'
        out += f'<circle cx="{x+w//2}" cy="805" r="14" fill="#c0392b"/><circle cx="{x+w//2}" cy="805" r="50" fill="url(#gGlow)"/>'
    out += '<rect x="330" y="560" width="370" height="64" rx="6" fill="#c0392b" stroke="#ffd24a" stroke-width="6"/>'
    out += '<text x="515" y="606" text-anchor="middle" font-family="Noto Sans" font-weight="800" font-size="44" fill="#ffd24a">ĐỒ MÃ</text></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#4a3a38"/><rect x="-300" y="1040" width="1680" height="26" fill="#8a7a70"/>'
    for k in range(9): near += f'<path d="M-300 {1110+k*110} L1380 {1110+k*110}" stroke="#3a2c2a" stroke-width="4" opacity=".7"/>'
    for x in range(-200, 1300, 220): near += f'<path d="M{x} 1066 L{x-60} 2100" stroke="#3a2c2a" stroke-width="4" opacity=".5"/>'
    return out + f'<g id="s{n}_near">{near}</g>'

def bg_yard(n, night=False):
    sky = 'gNight' if night else 'gDawn'
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#{sky})"/>'
    if not night:
        out += '<circle cx="860" cy="380" r="200" fill="url(#gSun)" opacity=".7"/><circle cx="860" cy="380" r="70" fill="#fffbe6"/>' + cloud(240, 420, 1.0)
    else:
        out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{60+(k*97)%520}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(36))
    wall = '#6a4a38' if night else '#d9b98a'; roof = '#2a1e1a' if night else '#7a3a24'; edge = '#1a0e08'
    out += f'<rect x="-40" y="700" width="1160" height="340" fill="{wall}" stroke="{edge}" stroke-width="6"/>'
    out += f'<path d="M-80 700 L120 600 L960 600 L1160 700Z" fill="{roof}" stroke="{edge}" stroke-width="6"/>'
    for k in range(14): out += f'<path d="M{-40+k*88} 612 L{-60+k*88} 696" stroke="{edge}" stroke-width="3" opacity=".4"/>'
    for x in (150, 780): out += f'<rect x="{x}" y="760" width="150" height="150" fill="{"#ffd488" if night else "#4a2a18"}" opacity="{".5" if night else ".85"}" stroke="{edge}" stroke-width="5"/><path d="M{x+75} 760 v150 M{x} 835 h150" stroke="{edge}" stroke-width="4"/>'
    out += f'<rect x="450" y="710" width="180" height="330" fill="#3a1e10" stroke="{edge}" stroke-width="6"/><path d="M540 780 v260" stroke="{edge}" stroke-width="4"/><circle cx="520" cy="920" r="8" fill="#ffd24a"/><circle cx="560" cy="920" r="8" fill="#ffd24a"/>'
    out += '</g>'
    gr = '#4a3a34' if night else '#c9a574'; ln = '#2e221e' if night else '#9a7a50'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{gr}"/><rect x="-300" y="1040" width="1680" height="20" fill="{ln}"/>'
    for k in range(9): near += f'<path d="M-300 {1110+k*110} L1380 {1110+k*110}" stroke="{ln}" stroke-width="4" opacity=".6"/>'
    for x in range(-200, 1300, 200): near += f'<path d="M{x} 1060 L{x-50} 2100" stroke="{ln}" stroke-width="4" opacity=".4"/>'
    return out + f'<g id="s{n}_near">{near}</g>'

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


# ===== ký hiệu mới cho tập 28 =====
_m = re.search(r'<g id="manO">(.*?)</g>', DEFS, re.S).group(1)
_tho = (_m.replace('#7a4a2a', '#4f7a4a').replace('#946034', '#6a9a64').replace('#5a3318', '#3a5a36')
        .replace('fill="#ece8e0" stroke="#bbb4a6"', 'fill="none" stroke="none"').replace('stroke="#e8e4dc"', 'stroke="#2a1a10"'))
_quan = (_m.replace('#7a4a2a', '#9a2a1e').replace('#946034', '#c04a38').replace('#5a3318', '#6a1810').replace('#ece8e0', '#2a1a14').replace('#bbb4a6', '#1a1008')
         + '<path d="M-40 -296 Q0 -334 40 -296 L40 -284 L-40 -284Z" fill="#1c1410" stroke="#3a1a0c" stroke-width="3"/><rect x="-88" y="-314" width="52" height="10" rx="5" fill="#1c1410"/><rect x="36" y="-314" width="52" height="10" rx="5" fill="#1c1410"/>')
DEFS += f'''
<g id="tho">{_tho}</g><g id="quan">{_quan}</g>
<g id="paperM"><rect x="-50" y="-130" width="100" height="130" rx="4" fill="#f3d36a" stroke="#8a5a14" stroke-width="4"/><rect x="-36" y="-116" width="72" height="102" fill="none" stroke="#c0392b" stroke-width="3"/><circle cx="0" cy="-82" r="20" fill="none" stroke="#c0392b" stroke-width="3"/><rect x="-8" y="-90" width="16" height="16" fill="#c0392b"/><path d="M-26 -42 h52 M-26 -30 h52" stroke="#c0392b" stroke-width="3"/></g>
<g id="ingotP"><path d="M-60 0 L-44 -44 Q0 -66 44 -44 L60 0Z" fill="url(#gGold)" stroke="#8a5a14" stroke-width="4"/><path d="M-50 -46 Q0 -92 50 -46 Q0 -64 -50 -46Z" fill="#ffe58a" stroke="#8a5a14" stroke-width="3"/></g>
<g id="barG"><path d="M-70 0 L-54 -50 L54 -50 L70 0Z" fill="url(#gGold)" stroke="#8a5a14" stroke-width="4"/><path d="M-50 -42 H50" stroke="#fff3c4" stroke-width="4" opacity=".8"/></g>
<g id="furn"><path d="M-80 0 L-64 -130 L64 -130 L80 0Z" fill="#8a4a2a" stroke="#3a1a0c" stroke-width="5"/><path d="M-30 0 Q-30 -80 0 -88 Q30 -80 30 0Z" fill="#1a0a06"/><rect x="-72" y="-142" width="144" height="16" rx="6" fill="#6a3a1c" stroke="#3a1a0c" stroke-width="4"/><path d="M-60 -64 h120" stroke="#6a3a1c" stroke-width="3"/></g>
<g id="pot"><path d="M-40 0 Q-60 -50 -34 -84 L-26 -100 L26 -100 L34 -84 Q60 -50 40 0Z" fill="#b87a4a" stroke="#4a2a14" stroke-width="4"/><path d="M-50 -40 Q0 -28 50 -40" stroke="#7a4a2a" stroke-width="4" fill="none"/><ellipse cx="0" cy="-100" rx="28" ry="7" fill="#7a4a2a"/></g>
<g id="horseW"><rect x="-50" y="-62" width="90" height="36" rx="14" fill="#a06a3a" stroke="#3a1a0c" stroke-width="4"/><path d="M30 -60 L56 -106 L74 -96 L58 -56Z" fill="#a06a3a" stroke="#3a1a0c" stroke-width="4"/><rect x="-44" y="-28" width="12" height="30" fill="#8a5a2a" stroke="#3a1a0c" stroke-width="3"/><rect x="18" y="-28" width="12" height="30" fill="#8a5a2a" stroke="#3a1a0c" stroke-width="3"/><circle cx="64" cy="-98" r="3" fill="#2a1408"/></g>
<g id="figN"><path d="M-22 0 L-16 -70 L16 -70 L22 0Z" fill="#e8c88a" stroke="#3a1a0c" stroke-width="3"/><circle cx="0" cy="-90" r="18" fill="#f0d8b0" stroke="#3a1a0c" stroke-width="3"/><circle cx="-6" cy="-92" r="2.4" fill="#2a1408"/><circle cx="6" cy="-92" r="2.4" fill="#2a1408"/><path d="M-8 -82 Q0 -77 8 -82" stroke="#8a3a2a" stroke-width="2.4" fill="none"/><rect x="-15" y="-112" width="30" height="11" rx="4" fill="#2a1a10"/></g>
<g id="chest"><rect x="-60" y="-70" width="120" height="70" rx="6" fill="#9a2a1e" stroke="#3a1a0c" stroke-width="4"/><path d="M-60 -48 H60" stroke="#ffd24a" stroke-width="4"/><rect x="-10" y="-56" width="20" height="18" fill="#ffd24a" stroke="#3a1a0c" stroke-width="2"/></g>
<g id="cloth"><path d="M-40 -70 L-14 -80 Q0 -66 14 -80 L40 -70 L56 -30 L32 -22 L28 -50 L28 0 L-28 0 L-28 -50 L-32 -22 L-56 -30Z" fill="#c0392b" stroke="#3a1a0c" stroke-width="4"/><path d="M-14 -80 L0 -52 L14 -80" fill="none" stroke="#ffd24a" stroke-width="4"/></g>
<g id="blanket"><rect x="-60" y="-40" width="120" height="40" rx="8" fill="#3a6a9a" stroke="#1a2a4a" stroke-width="4"/><path d="M-60 -24 H60" stroke="#fff" stroke-width="3" opacity=".5"/></g>
<g id="bowlS"><path d="M-34 -40 Q0 -2 34 -40Z" fill="#f0f0ff" stroke="#3a4a8a" stroke-width="4"/><path d="M-28 -30 Q0 -14 28 -30" stroke="#3a4a8a" stroke-width="3" fill="none"/></g>
<g id="dogP"><ellipse cx="0" cy="-40" rx="44" ry="26" fill="#d8b070" stroke="#3a1a0c" stroke-width="4"/><circle cx="46" cy="-58" r="22" fill="#d8b070" stroke="#3a1a0c" stroke-width="4"/><path d="M36 -76 L30 -98 L52 -80Z" fill="#a07a3a" stroke="#3a1a0c" stroke-width="3"/><circle cx="53" cy="-62" r="3" fill="#2a1408"/><rect x="-36" y="-20" width="12" height="22" fill="#c09a58" stroke="#3a1a0c" stroke-width="3"/><rect x="22" y="-20" width="12" height="22" fill="#c09a58" stroke="#3a1a0c" stroke-width="3"/><path d="M-44 -50 Q-72 -70 -62 -92" stroke="#a07a3a" stroke-width="8" fill="none" stroke-linecap="round"/></g>
<g id="catP"><ellipse cx="0" cy="-34" rx="36" ry="24" fill="#8a8a98" stroke="#2a2a3a" stroke-width="4"/><circle cx="34" cy="-52" r="20" fill="#8a8a98" stroke="#2a2a3a" stroke-width="4"/><path d="M22 -66 L20 -90 L36 -72Z M44 -70 L58 -90 L52 -64Z" fill="#8a8a98" stroke="#2a2a3a" stroke-width="3"/><circle cx="40" cy="-54" r="3" fill="#2a1408"/><path d="M-34 -30 Q-74 -40 -58 -80" stroke="#8a8a98" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="-24" y="-16" width="10" height="18" fill="#7a7a88"/><rect x="16" y="-16" width="10" height="18" fill="#7a7a88"/></g>
<g id="mansion"><rect x="-120" y="-150" width="240" height="150" fill="#f2e4b8" stroke="#3a1a0c" stroke-width="5"/><rect x="-100" y="-290" width="200" height="140" fill="#f6ecc8" stroke="#3a1a0c" stroke-width="5"/><polygon points="-140,-150 -110,-190 110,-190 140,-150" fill="#c0392b" stroke="#3a1a0c" stroke-width="5"/><polygon points="-118,-290 0,-352 118,-290" fill="#c0392b" stroke="#3a1a0c" stroke-width="5"/><rect x="-24" y="-80" width="48" height="80" fill="#8a4a2a" stroke="#3a1a0c" stroke-width="3"/><rect x="-92" y="-122" width="40" height="40" fill="#8ac0e0" stroke="#3a1a0c" stroke-width="3"/><rect x="52" y="-122" width="40" height="40" fill="#8ac0e0" stroke="#3a1a0c" stroke-width="3"/><rect x="-24" y="-262" width="48" height="50" fill="#8ac0e0" stroke="#3a1a0c" stroke-width="3"/></g>
<g id="carP"><path d="M-110 0 L-110 -50 Q-100 -64 -70 -66 L-40 -100 Q-30 -110 -10 -110 L50 -110 Q70 -110 80 -92 L96 -66 Q112 -60 112 -44 L112 0Z" fill="#c0392b" stroke="#3a1a0c" stroke-width="5"/><path d="M-30 -96 L-52 -66 L-4 -66 L-4 -96Z M6 -96 L6 -66 L66 -66 L52 -96Z" fill="#cfe6f2" stroke="#3a1a0c" stroke-width="3"/><circle cx="-62" cy="0" r="26" fill="#2a2a2a" stroke="#1a1a1a" stroke-width="3"/><circle cx="-62" cy="0" r="11" fill="#aaa"/><circle cx="64" cy="0" r="26" fill="#2a2a2a" stroke="#1a1a1a" stroke-width="3"/><circle cx="64" cy="0" r="11" fill="#aaa"/></g>
<g id="bookO"><path d="M-110 0 Q-55 -22 0 0 L0 -140 Q-55 -162 -110 -140Z" fill="#f1e2bd" stroke="#6b4a24" stroke-width="5"/><path d="M110 0 Q55 -22 0 0 L0 -140 Q55 -162 110 -140Z" fill="#f6ecc8" stroke="#6b4a24" stroke-width="5"/><path d="M-90 -112 h66 M-90 -92 h66 M-90 -72 h66 M-90 -52 h50 M24 -112 h66 M24 -92 h66 M24 -72 h66 M24 -52 h46" stroke="#8a6a44" stroke-width="4" opacity=".7"/></g>
<g id="coinS"><circle r="22" fill="#dfe3ee" stroke="#6a7080" stroke-width="4"/><circle r="11" fill="none" stroke="#6a7080" stroke-width="3"/></g>
<g id="coinG"><circle r="22" fill="url(#gGold)" stroke="#8a5a14" stroke-width="4"/><rect x="-7" y="-7" width="14" height="14" fill="none" stroke="#8a5a14" stroke-width="3"/></g>
<g id="bulb"><circle cx="0" cy="-70" r="34" fill="#ffe58a" stroke="#8a6a14" stroke-width="5"/><rect x="-16" y="-38" width="32" height="26" rx="4" fill="#9a9a9a" stroke="#4a4a4a" stroke-width="4"/><path d="M-14 -72 Q0 -50 14 -72" stroke="#8a6a14" stroke-width="4" fill="none"/></g>
<g id="heart"><path d="M0 0 C-70 -50 -60 -110 -24 -110 C-8 -110 0 -98 0 -90 C0 -98 8 -110 24 -110 C60 -110 70 -50 0 0Z" fill="#e0453a" stroke="#7a1a10" stroke-width="5"/></g>
<g id="bubbleS"><ellipse cx="0" cy="-60" rx="70" ry="52" fill="#fff3d6" stroke="#6b3a1c" stroke-width="5"/><path d="M-14 -12 L-26 18 L12 -10Z" fill="#fff3d6" stroke="#6b3a1c" stroke-width="5"/><rect x="-14" y="-16" width="40" height="12" fill="#fff3d6"/></g>
'''

# ===== nhân vật cử động được: tách thân, tay, đầu, mắt, mày, miệng =====
PEOPLE = []   # (uid, kind, x, y, s) của cảnh đang dựng
_PCNT = [0]
PKINDS = ('manO', 'manW', 'kid', 'tho', 'quan')
_PCACHE = {}
def _parts(kind):
    if kind in _PCACHE: return _PCACHE[kind]
    mk = {'manO': _m, 'tho': _tho, 'quan': _quan}.get(kind) or re.search(rf'<g id="{kind}">(.*?)</g>', DEFS, re.S).group(1)
    tags = re.findall(r'<(?:ellipse|circle|path|rect|polygon)\b[^>]*?/>', mk)
    hand = lambda t: re.search(r'<ellipse cx="(-?(?:55|42))" cy="(?:-66|-92)"', t)
    lasth = max(i for i, t in enumerate(tags) if hand(t))
    shadow, feet, body, aL, aR, head = [], [], [], [], [], []
    for i, t in enumerate(tags):
        if 'rgba(0,0,0' in t: shadow.append(t)
        elif re.search(r'<ellipse cx="-?\d+" cy="-[45]" rx="(?:15|22)"', t): feet.append(t)
        elif t.startswith('<path d="M-44 -200'): aL.append(t)
        elif t.startswith('<path d="M44 -200'): aR.append(t)
        elif hand(t): (aL if hand(t).group(1).startswith('-') else aR).append(t)
        elif i > lasth: head.append(t)
        else: body.append(t)
    eyeY = -192 if kind == 'kid' else (-246 if kind == 'manW' else -258)
    mouthY = -178 if kind == 'kid' else (-232 if kind == 'manW' else -246)
    typ = []
    for t in head:
        if re.search(r'<ellipse cx="-?1[02]" cy="-(?:258|246|192)" rx="3', t): typ.append('e')
        elif re.match(r'<path d="M-2[01] -2[56]\d Q', t): typ.append('b')
        elif 'stroke="#8a4a3a"' in t: typ.append('m')
        else: typ.append('x')
    if kind == 'kid':
        k = typ.index('m'); head.insert(k, '<path d="M-16 -205 Q-10 -209 -4 -205 M4 -205 Q10 -209 16 -205" stroke="#2a1a10" stroke-width="3" fill="none" stroke-linecap="round"/>'); typ.insert(k, 'b')
    _PCACHE[kind] = dict(shadow=shadow, feet=feet, body=body, aL=aL, aR=aR, head=head, typ=typ, eyeY=eyeY, mouthY=mouthY, neck=(-170 if kind == 'kid' else -236),
                         sh=((-34, -140), (34, -140)) if kind == 'kid' else ((-44, -196), (44, -196)))
    return _PCACHE[kind]
def person(i, x, y, s):
    _PCNT[0] += 1; uid = f'pp{_PCNT[0]}'; P = _parts(i)
    PEOPLE.append((uid, i, x, y, s))
    out = {'e': '', 'b': '', 'm': '', 'x': ''}; seq = []
    for t, k in zip(P['head'], P['typ']):
        if k == 'x': seq.append(t)
        else:
            if k not in seq: seq.append(k)
            out[k] += t
    my = P['mouthY']; sk = '#8a4a3a'
    alt = (f'<g id="{uid}_ms" opacity="0"><path d="M-10 {my-2} Q0 {my+9} 10 {my-2}" stroke="{sk}" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
           f'<g id="{uid}_mf" opacity="0"><path d="M-8 {my+3} Q0 {my-5} 8 {my+3}" stroke="{sk}" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
           f'<g id="{uid}_mo" opacity="0"><ellipse cx="0" cy="{my+3}" rx="6" ry="8" fill="#6a2a22" stroke="#3a1a0c" stroke-width="2"/></g>')
    h = ''
    for t in seq:
        if t == 'e': h += f'<g id="{uid}_e">{out["e"]}</g>'
        elif t == 'b': h += f'<g id="{uid}_b">{out["b"]}</g>'
        elif t == 'm': h += f'<g id="{uid}_m">{out["m"]}</g>' + alt
        else: h += t
    return (f'<g id="{uid}" transform="translate({x},{y}) scale({s})">' + ''.join(P['shadow'] + P['feet']) + f'<g id="{uid}_t">' + ''.join(P['body'])
            + f'<g id="{uid}_aL">' + ''.join(P['aL']) + '</g>' + f'<g id="{uid}_aR">' + ''.join(P['aR']) + '</g>' + f'<g id="{uid}_h">' + h + '</g></g></g>')
def U(i, x, y, s=1, ex=''):
    if i in PKINDS and not ex: return person(i, x, y, s)
    return f'<use href="#{i}" x="{x}" y="{y}"{ex} transform="scale({s})"/>'
def G(n, i, inner, ex=''): return f'<g id="s{n}_{i}"{ex}>{inner}</g>'
def pop(n, i, t, dur=.4, dy=40, ease='back.out(1.7)'): js(f"tl.from('#s{n}_{i}',{{opacity:0,y:{dy},duration:{dur},ease:'{ease}'}},{t:.2f});")
def fadein(n, i, t, dur=.4): js(f"tl.from('#s{n}_{i}',{{opacity:0,duration:{dur}}},{t:.2f});")
def gone(n, i, t, dur=.4): js(f"tl.to('#s{n}_{i}',{{opacity:0,duration:{dur}}},{t:.2f});")
def txt(x, y, s, size=120, fill='#ffd24a', ex=''): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="900" fill="{fill}" stroke="#2a1008" stroke-width="{max(4, size // 9)}" paint-order="stroke" font-family="Noto Sans,sans-serif"{ex}>{s}</text>'
def furnace(n, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><use href="#furn" x="0" y="0"/><ellipse class="s{n}_fl" cx="0" cy="-34" rx="24" ry="48" fill="#ffb347"/><ellipse class="s{n}_fl" cx="0" cy="-28" rx="12" ry="26" fill="#fff0b0"/>'
            f'<circle cx="0" cy="-60" r="110" fill="url(#gGlow)" opacity=".5"/></g>')
def rising(n, cls, xs, y0, a, rise=330, dur=1.6, gap=.28):
    for k, x in enumerate(xs): pass
    js(f"tl.fromTo('.s{n}_{cls}',{{y:0,opacity:0,rotation:0}},{{y:-{rise},opacity:.95,rotation:14,duration:{dur},stagger:{gap},ease:'power1.out'}},{a:.2f});tl.to('.s{n}_{cls}',{{opacity:0,duration:.35,stagger:{gap}}},{a+dur-.3:.2f});")
def sheets(n, cls, xs, y, sc=.55): return ''.join(f'<g class="s{n}_{cls}" opacity="0">{U("paperM", x, y, sc)}</g>' for x in xs)
def smoke_up(n, x, y0, h=420, cls='sm'): return smoke(n, x, y0, 0, cls, h=h)

def slider(n, a, d, q=False):
    c = '<rect x="140" y="940" width="800" height="26" rx="13" fill="#5a3418" stroke="#2a1008" stroke-width="5"/>'
    c += U('paperM', 140, 900, .8) + U('mansion', 940, 900, .5)
    c += f'<circle id="s{n}_kn" cx="540" cy="953" r="48" fill="url(#gGold)" stroke="#fff3c4" stroke-width="7"/><circle cx="540" cy="953" r="110" fill="url(#gGlow)" opacity=".6"/>'
    js(f"tl.fromTo('#s{n}_kn',{{x:-300}},{{keyframes:[{{x:-300,duration:0}},{{x:240,duration:{d*.3:.2f}}},{{x:-100,duration:{d*.3:.2f}}},{{x:{0 if q else 60},duration:{d*.3:.2f}}}],ease:'sine.inOut'}},{a:.2f});")
    if q: c += txt(540, 780, '?', 220)
    return c

# ===== bộ nhân vật mới (đầu to, mắt biểu cảm, trang phục Việt), cử động được =====
_src = open(os.path.join(HERE, 'sheet2_src.py')).read().split('B=700')[0]
_ns = {}
exec(_src, _ns)
OLc = _ns['OL']
OLx = OLc
def _me_b(x, y):
    return (f'<path d="M{x-96} {y-30} Q{x-132} {y+90} {x-84} {y+190} Q{x-70} {y+120} {x-62} {y+40}Z" fill="url(#g_hair)" stroke="{OLx}" stroke-width="4.5"/>'
            f'<path d="M{x+96} {y-30} Q{x+132} {y+90} {x+84} {y+190} Q{x+70} {y+120} {x+62} {y+40}Z" fill="url(#g_hair)" stroke="{OLx}" stroke-width="4.5"/>'
            f'<ellipse cx="{x}" cy="{y-8}" rx="108" ry="102" fill="url(#g_hair)" stroke="{OLx}" stroke-width="4.5"/>')
def _me_f(x, y):
    return (f'<path d="M{x-104} {y-10} Q{x-112} {y-122} {x} {y-120} Q{x+112} {y-122} {x+104} {y-10} Q{x+90} {y-70} {x+26} {y-84} Q{x-30} {y-66} {x-60} {y-30} Q{x-84} {y-40} {x-104} {y-10}Z" fill="url(#g_hair)" stroke="{OLx}" stroke-width="4.5"/>'
            f'<path d="M{x-70} {y-98} Q{x-10} {y-116} {x+50} {y-98}" stroke="#7a6a60" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M{x-106} {y-64} Q{x} {y-132} {x+106} {y-64}" stroke="#e0453a" stroke-width="12" fill="none" stroke-linecap="round"/>')
def _ba2_b(x, y):
    return (f'<circle cx="{x+60}" cy="{y-96}" r="40" fill="#cfcac2" stroke="{OLx}" stroke-width="4.5"/><ellipse cx="{x}" cy="{y-8}" rx="108" ry="102" fill="#cfcac2" stroke="{OLx}" stroke-width="4.5"/>')
def _ba2_f(x, y):
    return (f'<path d="M{x-100} {y-20} Q{x-104} {y-104} {x} {y-110} Q{x+104} {y-104} {x+100} {y-20} Q{x+84} {y-62} {x} {y-68} Q{x-84} {y-62} {x-100} {y-20}Z" fill="#cfcac2" stroke="{OLx}" stroke-width="4.5"/>'
            f'<path d="M{x-92} {y-44} Q{x} {y-120} {x+92} {y-44} Q{x} {y-84} {x-92} {y-44}Z" fill="#4a2a1e" stroke="{OLx}" stroke-width="4.5" stroke-linejoin="round"/>')
def _bin_b(x, y):
    return f'<ellipse cx="{x}" cy="{y-8}" rx="104" ry="98" fill="url(#g_hair)" stroke="{OLx}" stroke-width="4.5"/>'
def _bin_f(x, y):
    return (f'<path d="M{x-102} {y-4} Q{x-112} {y-118} {x} {y-116} Q{x+112} {y-118} {x+102} {y-4} Q{x+90} {y-52} {x+50} {y-58} L{x+30} {y-74} L{x+6} {y-56} L{x-18} {y-76} L{x-40} {y-56} Q{x-86} {y-52} {x-102} {y-4}Z" fill="url(#g_hair)" stroke="{OLx}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M{x+4} {y-118} q10 -30 34 -34" stroke="{OLx}" stroke-width="5" fill="none" stroke-linecap="round"/>')
_ns['bin_b'] = _bin_b; _ns['bin_f'] = _bin_f
_ns['me_b'] = _me_b; _ns['me_f'] = _me_f; _ns['ba2_b'] = _ba2_b; _ns['ba2_f'] = _ba2_f

_gdefs = _ns['defs']().replace('<defs>', '').replace('</defs>', '')
DEFS += _gdefs
SCALES = {}
PKINDS = ('manO', 'manW', 'kid', 'bin', 'ba', 'me')
_CS = {
 'manO': dict(fill='url(#g_ong)', cuff='#e8dcc0', pants='#e8e2d6', hb='ong_b', hf='ong_f', sc=1.0, sandal='#3a2a22', tired=True, beard=True),
 'ba': dict(fill='url(#g_ba)', cuff='#a8794e', pants='#2a2420', hb='ba2_b', hf='ba2_f', sc=.94, sandal='#2a2420', tired=True, beard=False),
 'me': dict(fill='#3f8f86', cuff='#e8dcc0', pants='#2a2a38', hb='me_b', hf='me_f', sc=1.0, sandal='#2a2420', tired=False, beard=False),
 'manW': dict(fill='url(#g_bo)', cuff='#a0c0d8', pants='#2a2a38', hb='bo_b', hf='bo_f', sc=1.0, sandal='#3a2a22', tired=False, beard=False),
 'bin': dict(fill='#4a8ad8', cuff='#cfe2f8', pants='#5a4a40', hb='bin_b', hf='bin_f', sc=.78, sandal='#3a2a22', tired=False, beard=False),
 'kid': dict(fill='url(#g_be)', cuff='#fbe0d6', pants='#6a5a60', hb='be_b', hf='be_f', sc=.78, sandal='#3a2a22', tired=False, beard=False),
}
for _k, _v in _CS.items():
    _PCACHE[_k] = dict(neck=-282, eyeY=-366, sh=((-60, -248), (60, -248)))
def _acc(kind):
    if kind == 'manO':
        return '<path d="M-30 -262 Q10 -200 46 -90" stroke="%s" stroke-width="3.5" fill="none"/>' % OLc + ''.join(f'<circle cx="{i*14-26}" cy="{-238+i*34}" r="5" fill="#e8c860" stroke="{OLc}" stroke-width="2.5"/>' for i in range(4))
    if kind == 'me':
        return f'<path d="M-40 -262 Q0 -222 40 -262" stroke="#f6efe0" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-30 -150 h60" stroke="#f2c864" stroke-width="4"/>'
    if kind == 'ba':
        return f'<path d="M-44 -262 Q0 -214 44 -262 L34 -120 Q0 -98 -34 -120Z" fill="#c8503a" stroke="{OLc}" stroke-width="4" stroke-linejoin="round"/><path d="M-26 -176 h52" stroke="#f2c864" stroke-width="4"/>'
    if kind == 'manW':
        return '<path d="M0 -262 L0 -90" stroke="#264a64" stroke-width="3.5"/>' + ''.join(f'<circle cx="9" cy="{-232+i*38}" r="5" fill="#f0e8d0" stroke="{OLc}" stroke-width="2.5"/>' for i in range(4))
    return '<path d="M-40 -246 Q0 -216 40 -246" stroke="#fbe0d6" stroke-width="10" fill="none" stroke-linecap="round"/>'
def _legsvg(cx, c):
    return (f'<rect x="{cx-17}" y="-110" width="34" height="96" rx="12" fill="{c["pants"]}" stroke="{OLc}" stroke-width="4"/>'
            f'<path d="M{cx-24} -12 Q{cx} -30 {cx+26} -12 L{cx+28} 2 L{cx-26} 2Z" fill="{c["sandal"]}" stroke="{OLc}" stroke-width="4" stroke-linejoin="round"/>')
def _sitsvg(cx, c, uid, side):
    return (f'<g id="{uid}_sit{side}"><rect x="{cx-15}" y="-64" width="30" height="52" rx="10" fill="{c["pants"]}" stroke="{OLc}" stroke-width="4"/>'
            f'<path d="M{cx-22} -12 Q{cx} -30 {cx+24} -12 L{cx+26} 2 L{cx-24} 2Z" fill="{c["sandal"]}" stroke="{OLc}" stroke-width="4" stroke-linejoin="round"/></g>'
            f'<rect x="{cx-25}" y="-94" width="50" height="38" rx="17" fill="{c["pants"]}" stroke="{OLc}" stroke-width="4"/>') if False else (
            f'<g id="{uid}_sit{side}"><rect x="{cx-15}" y="-64" width="30" height="52" rx="10" fill="{c["pants"]}" stroke="{OLc}" stroke-width="4"/>'
            f'<path d="M{cx-22} -12 Q{cx} -30 {cx+24} -12 L{cx+26} 2 L{cx-24} 2Z" fill="{c["sandal"]}" stroke="{OLc}" stroke-width="4" stroke-linejoin="round"/></g>'
            f'<rect x="{cx-25}" y="-94" width="50" height="38" rx="17" fill="{c["pants"]}" stroke="{OLc}" stroke-width="4"/>')
def person(i, x, y, s):
    _PCNT[0] += 1; uid = f'pp{_PCNT[0]}'; c = _CS[i]
    PEOPLE.append((uid, i, x, y + 30, s))
    ey = -366
    hb = _ns[c['hb']](0, -376); hf = _ns[c['hf']](0, -376)
    beard = _ns['ong_beard'](0, -376) if c['beard'] else ''
    ears = ''.join(f'<ellipse cx="{sg*100}" cy="-366" rx="14" ry="20" fill="url(#g_face)" stroke="{OLc}" stroke-width="4"/>' for sg in (-1, 1))
    headc = f'<ellipse cx="0" cy="-376" rx="104" ry="96" fill="url(#g_face)" stroke="{OLc}" stroke-width="4.5"/>'
    eyes = _ns['eye'](-36, ey, 'tired' if c['tired'] else 'n') + _ns['eye'](36, ey, 'tired' if c['tired'] else 'n')
    bc = '#bdb8ae' if c['tired'] else OLc
    brows = f'<path d="M-54 {ey-26} Q-36 {ey-36} -16 {ey-28} M54 {ey-26} Q36 {ey-36} 16 {ey-28}" stroke="{bc}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    nose = f'<path d="M-4 {ey+16} Q0 {ey+22} 4 {ey+16}" stroke="#c99a7a" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="-62" cy="{ey+28}" rx="20" ry="12" fill="#f58f84" opacity=".5"/><ellipse cx="62" cy="{ey+28}" rx="20" ry="12" fill="#f58f84" opacity=".5"/>'
    my = ey + 40
    m0 = f'<path d="M-14 {my} Q0 {my+9} 14 {my}" stroke="{OLc}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    alt = (f'<g id="{uid}_ms" opacity="0"><path d="M-20 {my-6} Q0 {my+26} 20 {my-6}Z" fill="#d4584e" stroke="{OLc}" stroke-width="4" stroke-linejoin="round"/></g>'
           f'<g id="{uid}_mf" opacity="0"><path d="M-14 {my+8} Q0 {my-2} 14 {my+8}" stroke="{OLc}" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
           f'<g id="{uid}_mo" opacity="0"><ellipse cx="0" cy="{my+4}" rx="11" ry="15" fill="#8a2a22" stroke="{OLc}" stroke-width="4"/><ellipse cx="0" cy="{my+10}" rx="6" ry="5" fill="#d4584e"/></g>')
    head = hb + ears + headc + beard + hf + nose + f'<g id="{uid}_e">{eyes}</g><g id="{uid}_b">{brows}</g><g id="{uid}_m">{m0}</g>' + alt
    arms = ''
    for sg, side in ((-1, 'L'), (1, 'R')):
        arms += (f'<g id="{uid}_a{side}"><path d="M{sg*60} -248 Q{sg*96} -200 {sg*90} -128 L{sg*58} -128 Q{sg*62} -200 {sg*50} -236Z" fill="{c["fill"]}" stroke="{OLc}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<rect x="{sg*74-17}" y="-136" width="34" height="14" rx="6" fill="{c["cuff"]}" stroke="{OLc}" stroke-width="3.5"/>'
                 f'<ellipse cx="{sg*74}" cy="-108" rx="17" ry="19" fill="url(#g_face)" stroke="{OLc}" stroke-width="4"/></g>')
    bodyp = (f'<rect x="-18" y="-282" width="36" height="34" fill="#f1d2b4" stroke="{OLc}" stroke-width="4"/>'
             f'<path d="M-66 -250 Q-80 -150 -66 -84 Q0 -68 66 -84 Q80 -150 66 -250 Q0 -272 -66 -250Z" fill="{c["fill"]}" stroke="{OLc}" stroke-width="4.5" stroke-linejoin="round"/>' + _acc(i))
    sc = s * .46 * c['sc']; SCALES[uid] = sc
    return (f'<g id="{uid}" transform="translate({x},{y + 30})"><g id="{uid}_s" transform="scale({sc})"><ellipse cx="0" cy="4" rx="96" ry="14" fill="#3a2410" opacity=".22"/>'
            f'<g id="{uid}_stool" opacity="0"><path d="M-78 -62 L-96 2 M78 -62 L96 2" stroke="#4a2410" stroke-width="12" stroke-linecap="round"/><rect x="-108" y="-82" width="216" height="26" rx="12" fill="#b8763a" stroke="#4a2410" stroke-width="6"/></g>'
            f'<g id="{uid}_lL">{_legsvg(-30, c)}</g><g id="{uid}_lR">{_legsvg(30, c)}</g>'
            f'<g id="{uid}_t">{bodyp}{arms}<g id="{uid}_h">{head}</g></g>'
            f'<g id="{uid}_sit" opacity="0">{_sitsvg(-30, c, uid, "L")}{_sitsvg(30, c, uid, "R")}</g></g></g>')
# ===== cảnh tập 9: huýt sáo ban đêm =====
def bg_vill(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>'
    out += '<circle cx="800" cy="330" r="200" fill="#f4eed8" opacity=".1"/><circle cx="800" cy="330" r="86" fill="#f6f0dc"/><circle cx="776" cy="312" r="16" fill="#e2dcc4" opacity=".6"/>'
    out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%560}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(40))
    out += '<path d="M-100 1000 Q150 880 420 960 T1180 930 L1180 1060 L-100 1060Z" fill="#16243a"/>'
    out += '<path d="M-100 1020 Q250 940 560 1010 T1180 990 L1180 1060 L-100 1060Z" fill="#1c2e3e"/></g>'
    near = '<rect x="-300" y="1036" width="1680" height="1100" fill="#14221e"/><rect x="-300" y="1036" width="1680" height="14" fill="#2a3e34"/>'
    for k in range(9): near += f'<path d="M-300 {1100+k*110} L1380 {1100+k*110}" stroke="#1e3228" stroke-width="4" opacity=".7"/>'
    return out + f'<g id="s{n}_near">{near}</g>'
def bg_inn(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="#2a2036"/>'
    for x in range(-60, 1200, 120): out += f'<path d="M{x} -300 V1040" stroke="#3a2c48" stroke-width="5"/>'
    out += '<rect x="120" y="380" width="200" height="260" fill="#16244a" stroke="#6a4a2a" stroke-width="12"/><circle cx="240" cy="470" r="46" fill="#f4eed8" opacity=".85"/><path d="M220 380 V640 M120 510 H320" stroke="#6a4a2a" stroke-width="8"/>'
    out += '<polygon points="120,640 320,640 640,1040 240,1040" fill="#bcd0f0" opacity=".08"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#1a1220"/><rect x="-300" y="1030" width="1680" height="14" fill="#5a3c24"/>'
    for k in range(8): near += f'<path d="M-300 {1090+k*120} L1380 {1090+k*120}" stroke="#2a1c30" stroke-width="3" opacity=".7"/>'
    return out + f'<g id="s{n}_near">{near}</g>'
BGS_NEW = {'vill': bg_vill, 'inn': bg_inn}

def house(n, x, y, s, k, lit=False):
    o = f'<polygon points="{x-170*s},{y-220*s} {x},{y-340*s} {x+170*s},{y-220*s}" fill="#4a3624" stroke="#1a0e08" stroke-width="5"/>'
    o += f'<rect x="{x-130*s}" y="{y-220*s}" width="{260*s}" height="{220*s}" fill="#7a6048" stroke="#1a0e08" stroke-width="5"/>'
    for j in range(5): o += f'<path d="M{x-130*s+j*65*s} {y-220*s} V{y}" stroke="#5a4430" stroke-width="3" opacity=".7"/>'
    o += f'<rect x="{x-92*s}" y="{y-190*s}" width="{54*s}" height="{190*s}" fill="#2a1a10" stroke="#1a0e08" stroke-width="4"/>'
    o += f'<circle id="s{n}_wg{k}" cx="{x+60*s}" cy="{y-140*s}" r="{110*s}" fill="url(#gGlow)" opacity="{.9 if lit else 0}"/>'
    o += f'<rect id="s{n}_wn{k}" x="{x+30*s}" y="{y-170*s}" width="{62*s}" height="{58*s}" fill="#ffd488" stroke="#1a0e08" stroke-width="4" opacity="{.95 if lit else .1}"/>'
    return o
def light(n, k, t): js(f"tl.to('#s{n}_wn{k}',{{opacity:.95,duration:.15}},{t:.2f});tl.to('#s{n}_wg{k}',{{opacity:.9,duration:.25}},{t:.2f});")
def rings(n, x, y, a, d, col='#bfe0ff', cnt=3, cls='rg', R=120, sw=8):
    c = ''.join(f'<circle class="s{n}_{cls}" cx="{x}" cy="{y}" r="{R}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="0"/>' for _ in range(cnt))
    js(f"tl.fromTo('.s{n}_{cls}',{{scale:.15,opacity:.9,svgOrigin:'{x} {y}'}},{{scale:3.2,opacity:0,duration:1.3,stagger:.38,repeat:{max(0, int(d / 1.5))},ease:'power1.out'}},{a:.2f});")
    return c
def snake(n, x, y, s=1.0, tag='sn'):
    b = 'M0 0 q40 -70 80 0 t80 0 t80 0 t80 0'
    return (f'<g id="s{n}_{tag}"><g transform="translate({x},{y}) scale({s})"><path d="{b}" fill="none" stroke="#2f5a22" stroke-width="34" stroke-linecap="round"/><path d="{b}" fill="none" stroke="#6aa84a" stroke-width="22" stroke-linecap="round"/>'
            '<path d="M0 0 q40 -70 80 0 t80 0 t80 0 t80 0" fill="none" stroke="#d8d060" stroke-width="5" stroke-dasharray="6 22" stroke-linecap="round" opacity=".7"/>'
            '<ellipse cx="338" cy="2" rx="34" ry="24" fill="#6aa84a" stroke="#2f5a22" stroke-width="5"/><circle cx="346" cy="-6" r="6" fill="#fff"/><circle cx="348" cy="-6" r="3" fill="#111"/><path d="M370 4 l30 -4 m-30 4 l28 10" stroke="#d63a2a" stroke-width="4" stroke-linecap="round"/></g></g>')
def thief(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46 0 Q-52 -90 -36 -150 L36 -150 Q52 -90 46 0Z" fill="#14141e" stroke="#7a7aa0" stroke-width="4"/>'
            '<circle cx="0" cy="-186" r="38" fill="#14141e" stroke="#7a7aa0" stroke-width="4"/><rect x="-26" y="-196" width="52" height="16" rx="8" fill="#e8e0c0"/><circle cx="-10" cy="-188" r="4" fill="#111"/><circle cx="10" cy="-188" r="4" fill="#111"/>'
            '<path d="M-46 -140 Q-76 -100 -60 -60 M46 -140 Q76 -100 60 -60" stroke="#14141e" stroke-width="16" fill="none" stroke-linecap="round"/></g>')
def bed(n, x, y, k, startle=None):
    o = f'<rect x="{x-190}" y="{y-60}" width="380" height="60" rx="10" fill="#6a3a1c" stroke="#1a0e08" stroke-width="5"/><rect x="{x-180}" y="{y}" width="14" height="40" fill="#4a2a14"/><rect x="{x+166}" y="{y}" width="14" height="40" fill="#4a2a14"/>'
    hd = f'<g id="s{n}_sl{k}"><circle cx="{x-120}" cy="{y-100}" r="38" fill="#e0b88c" stroke="#1a0e08" stroke-width="4"/><path d="M{x-158} {y-108} Q{x-156} {y-148} {x-120} {y-148} Q{x-84} {y-148} {x-82} {y-108} Q{x-100} {y-126} {x-120} {y-124} Q{x-140} {y-126} {x-158} {y-108}Z" fill="#1c1410"/>'
    hd += f'<path d="M{x-136} {y-100} q8 6 16 0 M{x-112} {y-100} q8 6 16 0" stroke="#2a1a10" stroke-width="3" fill="none" stroke-linecap="round" id="s{n}_cl{k}"/></g>'
    o += hd + f'<rect x="{x-80}" y="{y-96}" width="262" height="58" rx="14" fill="#3a6a9a" stroke="#1a2a4a" stroke-width="5"/><path d="M{x-80} {y-72} H{x+182}" stroke="#fff" stroke-width="3" opacity=".4"/>'
    if startle is not None:
        js(f"tl.to('#s{n}_sl{k}',{{y:-46,rotation:-10,svgOrigin:'{x-120} {y-60}',duration:.25,ease:'back.out(2)'}},{startle:.2f});")
        o += f'<g id="s{n}_ex{k}" opacity="0">{txt(x-120, y-190, "!", 110, "#ff8a5a")}</g>'
        js(f"tl.fromTo('#s{n}_ex{k}',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.25}},{startle:.2f});")
    return o
def fearbox(n, x, y, num, s=1.0, tag='bx'):
    return (f'<g id="s{n}_{tag}{num}" transform="translate({x},{y}) scale({s})"><rect x="-100" y="-100" width="200" height="200" rx="16" fill="#b82a1e" stroke="#ffd24a" stroke-width="7"/>'
            '<rect x="-14" y="-100" width="28" height="200" fill="#ffd24a"/><rect x="-100" y="-14" width="200" height="28" fill="#ffd24a"/>'
            '<path d="M0 -100 Q-50 -170 -70 -120 Q-30 -100 0 -100 Q30 -100 70 -120 Q50 -170 0 -100Z" fill="#ffd24a" stroke="#8a5a14" stroke-width="4"/>'
            f'<circle cx="0" cy="0" r="46" fill="#fff3d6" stroke="#8a5a14" stroke-width="5"/><text x="0" y="28" text-anchor="middle" font-size="76" font-weight="900" fill="#b82a1e" font-family="Noto Sans,sans-serif">{num}</text></g>')
def badge(n, num, y=330):
    return G(n, 'bd', f'<circle cx="540" cy="{y}" r="110" fill="url(#gGold)" stroke="#fff3c4" stroke-width="9"/>' + txt(540, y + 48, str(num), 150, '#8a1c10'))
def mouthsign(n, x, y, r=130):
    return (f'<g id="s{n}_ms"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff3d6" stroke="#d63a2a" stroke-width="18"/><ellipse cx="{x}" cy="{y+6}" rx="52" ry="24" fill="#d8504a" stroke="#6a1a10" stroke-width="5"/><ellipse cx="{x}" cy="{y+6}" rx="10" ry="8" fill="#4a0e0a"/>'
            f'<path d="M{x+60} {y-40} q24 -18 24 -44 M{x+80} {y-20} q34 -22 36 -60" stroke="#4a4a6a" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7}" stroke="#d63a2a" stroke-width="18" stroke-linecap="round"/></g>')
def slash(n, x, y, r, tag='sl'): return G(n, tag, f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#d63a2a" stroke-width="26"/><path d="M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7}" stroke="#d63a2a" stroke-width="26" stroke-linecap="round"/>')

def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 -{h/2} L-40 -{h/2+60} M60 -{h/2} L40 -{h/2+60}" stroke="#5a3a1c" stroke-width="6" fill="none"/>'
             f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="url(#gWood)" stroke="#2a1008" stroke-width="7"/><rect x="{-w/2+10}" y="{-h/2+10}" width="{w-20}" height="{h-20}" rx="10" fill="none" stroke="#e8c88a" stroke-width="3" opacity=".6"/>'
             f'<text x="0" y="{size*.34:.0f}" text-anchor="middle" font-size="{size}" font-weight="900" fill="#fff3d6" stroke="#2a1008" stroke-width="{max(3,size//14)}" paint-order="stroke" font-family="Noto Sans,sans-serif">{text}</text></g>')

def baby(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="40" rx="88" ry="110" fill="#f6ecc8" stroke="#a8683a" stroke-width="5"/>'
            '<path d="M-80 20 Q0 70 80 20 M-84 70 Q0 120 84 70" stroke="#d8c898" stroke-width="5" fill="none"/>'
            '<circle cx="0" cy="-70" r="62" fill="#f8d4b8" stroke="#a8683a" stroke-width="5"/><path d="M-26 -78 q10 8 20 0 M6 -78 q10 8 20 0" stroke="#3a2a22" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<circle cx="-34" cy="-52" r="12" fill="#f4a8a0" opacity=".7"/><circle cx="34" cy="-52" r="12" fill="#f4a8a0" opacity=".7"/><path d="M-10 -44 q10 10 20 0" stroke="#c0493a" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M-14 -130 q14 -26 28 0" stroke="#3a2a22" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
def burst(x, y, r, n, tag, cols=('#ffd24a','#ff6a4a','#fff3c4')):
    import math
    o=''
    for k in range(n):
        a=2*math.pi*k/n; o+=f'<path d="M{x+math.cos(a)*r*.35:.0f} {y+math.sin(a)*r*.35:.0f} L{x+math.cos(a)*r:.0f} {y+math.sin(a)*r:.0f}" stroke="{cols[k%3]}" stroke-width="10" stroke-linecap="round"/>'
    return o


# ===== cảnh tập 13: mâm ngũ quả =====
def fruit(k, x, y, s=1.0):
    S = '#3a2410'
    if k == 'chuoi':
        o = ''.join(f'<path d="M-86 {-i*20+14} Q-10 {70-i*20} 92 {-26-i*20} Q10 {26-i*20} -86 {-i*20+14}Z" fill="#f4d03a" stroke="{S}" stroke-width="6" stroke-linejoin="round"/><circle cx="92" cy="{-26-i*20}" r="6" fill="#6a4a10"/>' for i in range(3))
        o += f'<path d="M-96 18 q-14 -10 -6 -30 l22 8z" fill="#7a8a3a" stroke="{S}" stroke-width="5"/>'
    elif k == 'buoi':
        o = f'<circle r="62" fill="#e6cf4a" stroke="{S}" stroke-width="6"/><path d="M-36 -34 Q-6 -52 26 -40" stroke="#fff3b0" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M0 -62 q4 -22 20 -26 q-2 18 -20 26z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    elif k == 'mangcau':
        o = f'<circle r="46" fill="#a8c860" stroke="{S}" stroke-width="6"/>' + ''.join(f'<path d="M{-26+(j%3)*26} {-20+(j//3)*24} q10 -10 20 0" stroke="#5a7a2a" stroke-width="4" fill="none"/>' for j in range(9))
    elif k == 'dua':
        o = f'<ellipse rx="42" ry="48" fill="#8aa04a" stroke="{S}" stroke-width="6"/><path d="M-20 -30 Q-4 -46 18 -34" stroke="#c8d88a" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-10 -48 l-8 -16 M0 -50 l0 -20 M10 -48 l8 -16" stroke="#5a7a2a" stroke-width="5" stroke-linecap="round"/>'
    elif k == 'dudu':
        o = f'<ellipse rx="36" ry="58" fill="#f2a23a" stroke="{S}" stroke-width="6"/><path d="M-14 -34 Q-2 -50 14 -38" stroke="#ffe0a0" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M0 -58 v-14" stroke="#5a7a2a" stroke-width="7" stroke-linecap="round"/>'
    elif k == 'xoai':
        o = f'<g transform="rotate(-24)"><ellipse rx="52" ry="36" fill="#f4b83a" stroke="{S}" stroke-width="6"/><ellipse cx="18" cy="8" rx="26" ry="18" fill="#f08a5a" opacity=".55"/></g><path d="M-18 -40 q10 -20 30 -16 q-6 18 -30 16z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    elif k == 'sung':
        o = f'<ellipse rx="26" ry="30" fill="#b04a6a" stroke="{S}" stroke-width="5"/><path d="M-8 -30 q8 -14 16 0" stroke="#5a7a2a" stroke-width="5" fill="none"/><circle cx="-8" cy="-6" r="5" fill="#e8a0b0" opacity=".6"/>'
    elif k == 'cam':
        o = f'<circle r="42" fill="#f08a28" stroke="{S}" stroke-width="6"/><path d="M0 -42 q8 -16 22 -16 q-4 14 -22 16z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    elif k == 'quyt':
        o = f'<circle r="34" fill="#f4a030" stroke="{S}" stroke-width="6"/><path d="M0 -34 q8 -14 20 -14 q-4 12 -20 14z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'
def table(x=540, y=940, w=400):
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="28" rx="6" fill="url(#gWood)" stroke="#2a1008" stroke-width="6"/><rect x="{x-w/2+24}" y="{y+28}" width="22" height="{1040-y-28}" fill="#6a4020" stroke="#2a1008" stroke-width="5"/><rect x="{x+w/2-46}" y="{y+28}" width="22" height="{1040-y-28}" fill="#6a4020" stroke="#2a1008" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y-4}" rx="{w*.47:.0f}" ry="24" fill="#f0dcb0" stroke="#7a5a2a" stroke-width="6"/>')
def pl_fruits(n, tag, x, y, kinds, s=1.0):
    return G(n, tag, ''.join(fruit(k, x + dx * s, y + dy * s, sc * s) for k, dx, dy, sc in kinds))
SOUTH5 = [('dudu', 0, -60, .9), ('mangcau', -110, -20, .9), ('sung', -50, -36, .9), ('dua', 55, -26, .9), ('xoai', 120, -14, .9)]
NORTH = [('chuoi', 0, 6, 1.0), ('buoi', 0, -60, .9)]

def peeled(f): return f

# ===== bản dựng lại: người đi, mang quả, đặt lên mâm đúng lúc lời kể =====
def bag(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 0 Q-70 -90 -34 -120 L34 -120 Q70 -90 60 0Z" fill="#b8905a" stroke="#3a2410" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-34 -120 Q0 -92 34 -120" fill="#8a6a3a" stroke="#3a2410" stroke-width="5"/><path d="M-30 -112 Q0 -140 30 -112" stroke="#d8b878" stroke-width="6" fill="none"/></g>')
def carry(n, tag, a, t, dx, dur):   # quả đi cùng người
    js(f"tl.from('#s{n}_{tag}',{{x:{dx},duration:{dur},ease:'none'}},{a+t:.2f});")
def moveto(n, tag, a, t, dx, dy, dur=.6, rot=0):
    js(f"tl.to('#s{n}_{tag}',{{x:{dx},y:{dy},rotation:{rot},svgOrigin:'540 900',duration:{dur},ease:'power2.inOut'}},{a+t:.2f});")
def flyfrom(n, tag, a, t, fx, fy, dur=.7):
    js(f"tl.from('#s{n}_{tag}',{{x:{fx},y:{fy},opacity:0,duration:{dur},ease:'power2.out'}},{a+t:.2f});")
def appear(n, tag, a, t):
    js(f"tl.set('#s{n}_{tag}',{{opacity:0}},{a:.2f});tl.set('#s{n}_{tag}',{{opacity:1}},{a+t:.2f});")

# ===== ngoại cảnh sân vườn (thay bg_yard) =====
import random as _rd
_E = '#2f4a2a'
def _leaf(x, y, L, ang, col, w=None, drop=None, rib=True):
    w = w if w is not None else L * .2; drop = drop if drop is not None else L * .12
    o = f'<g transform="translate({x},{y}) rotate({ang})"><path d="M0 0 Q{L*.35:.0f} {-w:.0f} {L:.0f} {drop:.0f} Q{L*.4:.0f} {w*.8:.0f} 0 0Z" fill="{col}" stroke="{_E}" stroke-width="5" stroke-linejoin="round"/>'
    if rib: o += f'<path d="M0 0 Q{L*.5:.0f} {drop*.2:.0f} {L*.94:.0f} {drop*.92:.0f}" stroke="{_E}" stroke-width="3" fill="none" opacity=".6"/>'
    return o + '</g>'
def banana_tree(n, tag, x, top, s=1.0):
    o = f'<rect x="{x-24*s}" y="{top}" width="{48*s}" height="{1040-top}" rx="14" fill="#a9c27a" stroke="{_E}" stroke-width="5"/>'
    for k in range(5): o += f'<path d="M{x-24*s} {top+60+k*50} q{24*s} 10 {48*s} 0" stroke="{_E}" stroke-width="3" fill="none" opacity=".5"/>'
    cols = ['#5c9a48', '#6eaa52', '#4f8a42']
    lv = ''.join(_leaf(x, top, 300 * s, a, cols[i % 3], drop=34 * s) for i, a in enumerate([-172, -140, -108, -72, -38, -6]))
    return f'<g id="s{n}_{tag}">{o}<g id="s{n}_{tag}L">{lv}</g></g>'
def palm(n, tag, x, top, s=1.0):
    o = f'<path d="M{x+40} 1040 Q{x-30} 800 {x} {top} L{x+34} {top} Q{x+10} 800 {x+96} 1040Z" fill="#a98a5a" stroke="{_E}" stroke-width="5"/>'
    for k in range(9): o += f'<path d="M{x+4+k*0} {top+70+k*80} q30 12 52 0" stroke="{_E}" stroke-width="3" fill="none" opacity=".45"/>'
    lv = ''.join(_leaf(x + 16, top, 270 * s, a, '#3f7a3a', w=34 * s, drop=60 * s) for a in (-176, -150, -122, -92, -62, -32, -6, 22))
    nuts = ''.join(f'<circle cx="{x+16+dx}" cy="{top+22+dy}" r="20" fill="#8a6a30" stroke="{_E}" stroke-width="4"/>' for dx, dy in ((-20, 8), (16, 14), (0, 36)))
    return f'<g id="s{n}_{tag}">{o}{nuts}<g id="s{n}_{tag}L">{lv}</g></g>'
def bamboo(n, tag, x, top):
    o = ''
    for i, (dx, tp) in enumerate(((0, top), (46, top + 90), (-44, top + 150))):
        bx = x + dx
        o += f'<rect x="{bx-13}" y="{tp}" width="26" height="{1040-tp}" fill="#9cba5c" stroke="{_E}" stroke-width="4"/>'
        for k in range(tp + 60, 1030, 90): o += f'<path d="M{bx-13} {k} h26" stroke="{_E}" stroke-width="4"/>'
        for k in range(3): o += _leaf(bx, tp + 30 + k * 60, 120, [-60, 20, -150][k % 3], '#6aa04a', w=14, drop=20, rib=False)
    return f'<g id="s{n}_{tag}">{o}</g>'
def bush(x, y, r):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r*1.5}" ry="{r}" fill="#5c9a48" stroke="{_E}" stroke-width="5"/><ellipse cx="{x-r*.5}" cy="{y-r*.3}" rx="{r*.7}" ry="{r*.45}" fill="#74b05a" opacity=".8"/>'
def lantern(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -60 V0" stroke="#2a1008" stroke-width="4"/><ellipse cx="0" cy="40" rx="34" ry="42" fill="#d63a2a" stroke="#2a1008" stroke-width="5"/>'
            '<path d="M-14 0 Q-20 40 -14 80 M14 0 Q20 40 14 80" stroke="#8a1a10" stroke-width="4" fill="none"/><rect x="-14" y="-4" width="28" height="10" fill="#f2c864" stroke="#2a1008" stroke-width="3"/><rect x="-14" y="76" width="28" height="10" fill="#f2c864" stroke="#2a1008" stroke-width="3"/><path d="M0 86 v30" stroke="#f2c864" stroke-width="5"/></g>')
def chicken(n, tag, x, y, s=1.0, col='#c9873a'):
    return (f'<g id="s{n}_{tag}"><g transform="translate({x},{y}) scale({s})"><g id="s{n}_{tag}b"><ellipse cx="0" cy="0" rx="46" ry="34" fill="{col}" stroke="#3a2410" stroke-width="5"/>'
            f'<path d="M-46 -6 q-30 -30 -14 -50 q22 14 30 42Z" fill="#8a5a24" stroke="#3a2410" stroke-width="4"/><ellipse cx="6" cy="6" rx="24" ry="16" fill="#e8b868" opacity=".7"/>'
            '<circle cx="46" cy="-30" r="20" fill="#f0c070" stroke="#3a2410" stroke-width="5"/><path d="M60 -32 l22 6 l-22 8Z" fill="#f2a020" stroke="#3a2410" stroke-width="4"/>'
            '<path d="M38 -50 q6 -16 14 -2 q6 -14 12 2Z" fill="#d63a2a" stroke="#3a2410" stroke-width="3"/><circle cx="52" cy="-34" r="4" fill="#2a1008"/></g>'
            '<path d="M-10 32 v28 M16 32 v28" stroke="#d08a20" stroke-width="6" stroke-linecap="round"/></g></g>')
def pot_quat(x, y, s=1.0):
    o = f'<path d="M-60 0 L60 0 L48 90 L-48 90Z" fill="#b8553a" stroke="#3a1a10" stroke-width="5"/><rect x="-66" y="-12" width="132" height="22" rx="6" fill="#c8654a" stroke="#3a1a10" stroke-width="5"/>'
    o += '<circle cx="0" cy="-90" r="96" fill="#4f8a42" stroke="#2f4a2a" stroke-width="5"/>'
    for i in range(14):
        a = i * 2.4; o += f'<circle cx="{70*__import__("math").cos(a)*(.4+i%3*.25):.0f}" cy="{-90+70*__import__("math").sin(a)*(.4+i%3*.25):.0f}" r="13" fill="#f2a020" stroke="#3a2410" stroke-width="3"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'
def pot_dao(x, y, s=1.0):
    o = f'<path d="M-52 0 L52 0 L42 80 L-42 80Z" fill="#8a5a3a" stroke="#3a1a10" stroke-width="5"/><path d="M0 0 Q-20 -90 -90 -150 M0 0 Q10 -120 20 -210 M0 0 Q30 -80 100 -130" stroke="#5a3420" stroke-width="10" fill="none" stroke-linecap="round"/>'
    for i, (fx, fy) in enumerate(((-90, -150), (-60, -120), (-40, -90), (20, -210), (10, -170), (24, -130), (100, -130), (70, -100), (50, -70), (-70, -160), (40, -190))):
        o += f'<circle cx="{fx}" cy="{fy}" r="18" fill="#f6a8c0" stroke="#a83a5a" stroke-width="3"/><circle cx="{fx}" cy="{fy}" r="5" fill="#f2c840"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'

def bg_garden(n):
    r = _rd.Random(n * 13 + 5)
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDawn)"/>'
    out += '<circle cx="860" cy="380" r="200" fill="url(#gSun)" opacity=".7"/><circle cx="860" cy="380" r="70" fill="#fffbe6"/>' + cloud(240, 420, 1.0) + cloud(700, 520, .7)
    out += bamboo(n, 'bb', 60, 430) + palm(n, 'pm', 880, 480, 1.0)
    edge = '#1a0e08'
    out += f'<rect x="-40" y="700" width="1160" height="340" fill="#d9b98a" stroke="{edge}" stroke-width="6"/><path d="M-80 700 L120 600 L960 600 L1160 700Z" fill="#7a3a24" stroke="{edge}" stroke-width="6"/>'
    for k in range(14): out += f'<path d="M{-40+k*88} 612 L{-60+k*88} 696" stroke="{edge}" stroke-width="3" opacity=".4"/>'
    for x in (150, 780): out += f'<rect x="{x}" y="760" width="150" height="150" fill="#4a2a18" opacity=".85" stroke="{edge}" stroke-width="5"/><path d="M{x+75} 760 v150 M{x} 835 h150" stroke="{edge}" stroke-width="4"/>'
    out += f'<rect x="450" y="710" width="180" height="330" fill="#3a1e10" stroke="{edge}" stroke-width="6"/><path d="M540 780 v260" stroke="{edge}" stroke-width="4"/><circle cx="520" cy="920" r="8" fill="#ffd24a"/><circle cx="560" cy="920" r="8" fill="#ffd24a"/>'
    out += f'<g id="s{n}_ln1">{lantern(330, 700, .8)}</g><g id="s{n}_ln2">{lantern(750, 700, .8)}</g>'
    out += bush(250, 1010, 50) + bush(120, 1020, 44) + bush(840, 1012, 50) + bush(960, 1022, 44)
    out += banana_tree(n, 'bt1', 70, 720) + banana_tree(n, 'bt2', 1010, 760, .9)
    out += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#c9a574"/><rect x="-300" y="1040" width="1680" height="22" fill="#7cae52" stroke="#4a7a36" stroke-width="4"/>'
    for k in range(9): near += f'<path d="M-300 {1110+k*110} L1380 {1110+k*110}" stroke="#9a7a50" stroke-width="4" opacity=".5"/>'
    for x in range(-200, 1300, 200): near += f'<path d="M{x} 1060 L{x-50} 2100" stroke="#9a7a50" stroke-width="4" opacity=".35"/>'
    for i in range(26):
        px, py = r.randint(20, 1060), r.randint(1100, 1900)
        near += f'<ellipse cx="{px}" cy="{py}" rx="{r.randint(9,20)}" ry="{r.randint(5,9)}" fill="{r.choice(["#b89864","#a8885a","#d8bc88"])}" stroke="#8a6a40" stroke-width="3"/>'
    for i in range(14):
        gx, gy = r.randint(20, 1060), r.randint(1100, 1880)
        near += f'<path d="M{gx} {gy} q-6 -26 -14 -34 M{gx} {gy} q2 -30 4 -42 M{gx} {gy} q8 -22 18 -30" stroke="#5a9a3a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    near += f'<g id="s{n}_pt1">{pot_quat(140, 1760, 1.0)}</g><g id="s{n}_pt2">{pot_dao(940, 1790, 1.0)}</g>'
    near += chicken(n, 'ck1', 160, 1470, .9) + chicken(n, 'ck2', 700, 1590, .7, '#e8d8a8')
    near += ''.join(f'<ellipse class="s{n}_pet" cx="{r.randint(30,1050)}" cy="{r.randint(-100,200)}" rx="11" ry="7" fill="{r.choice(["#f6a8c0","#f2c840","#f8d0dc"])}" stroke="#a83a5a" stroke-width="2" opacity=".9"/>' for _ in range(16))
    return out + f'<g id="s{n}_near">{near}</g>'
BGS_GARDEN = bg_garden

def garden_anim(n, a, d):
    js(f"['bt1L','bt2L','pmL'].forEach(function(t,i){{if(document.getElementById('s{n}_'+t))tl.fromTo('#s{n}_'+t,{{rotation:-1.6}},{{rotation:1.8,svgOrigin:(t=='pmL'?'896 480':(t=='bt1L'?'70 720':'1010 760')),duration:1.4+i*.3,yoyo:true,repeat:{max(1,int(d/1.4))+1},ease:'sine.inOut'}},{a:.2f});}});")
    js(f"tl.fromTo('#s{n}_ln1',{{rotation:-4}},{{rotation:4,svgOrigin:'330 640',duration:1.1,yoyo:true,repeat:{max(1,int(d/1.1))+1},ease:'sine.inOut'}},{a:.2f});tl.fromTo('#s{n}_ln2',{{rotation:4}},{{rotation:-4,svgOrigin:'750 640',duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))+1},ease:'sine.inOut'}},{a:.2f});")
    dirn = 1 if n % 2 else -1
    js(f"tl.fromTo('#s{n}_ck1',{{x:{-80 if dirn>0 else 300}}},{{x:{420 if dirn>0 else -150},duration:{d+.4:.2f},ease:'none'}},{a:.2f});tl.fromTo('#s{n}_ck1b',{{y:0}},{{y:-8,duration:.28,yoyo:true,repeat:{int((d+.4)/.28)+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('#s{n}_ck2',{{x:{300 if dirn>0 else -120}}},{{x:{-200 if dirn>0 else 350},duration:{d+.4:.2f},ease:'none'}},{a:.2f});tl.fromTo('#s{n}_ck2b',{{y:0}},{{y:-6,duration:.22,yoyo:true,repeat:{int((d+.4)/.22)+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_pet',{{y:0,x:0}},{{y:1900,x:'+=60',duration:{d+.4:.2f},ease:'none',stagger:.12}},{a:.2f});")



# ===== tập 24: bình phong =====
import math as _m
SKIN = '#f0c9a0'
_KS = {'manO': 1.0, 'ba': .94, 'me': 1.0, 'manW': 1.0, 'kid': .78}
def facexy(kind, x, y, s):
    sc = s * .46 * _KS[kind]; b = y + 30
    return dict(sc=sc, ey=b - 366 * sc, ny=b - 350 * sc, my=b - 326 * sc, top=b - 476 * sc, hand=b - 108 * sc)

# ---------- nền ----------
def bg_hien(n):
    r = _rd.Random(n * 17 + 3)
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>'
    out += '<circle cx="860" cy="250" r="190" fill="#f4eed8" opacity=".09"/><circle cx="860" cy="250" r="78" fill="#f6f0dc"/><circle cx="836" cy="232" r="14" fill="#e2dcc4" opacity=".6"/><circle cx="880" cy="270" r="10" fill="#e2dcc4" opacity=".5"/>'
    out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%420}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(36))
    out += '<path d="M-100 560 Q150 470 420 540 T1180 510 L1180 700 L-100 700Z" fill="#14223a"/>'
    for bx, bs in ((40, 1.0), (1040, .9)):
        out += f'<g id="s{n}_bbs{bx}">' + ''.join(f'<path d="M{bx+dx*bs} 700 Q{bx+dx*bs+bend*bs} 520 {bx+dx*bs+bend*2*bs} {320+k*40}" stroke="#0f2a24" stroke-width="{18*bs:.0f}" fill="none" stroke-linecap="round"/>' for k, (dx, bend) in enumerate(((-40, -20), (0, 10), (40, 30), (-14, 40)))) + ''.join(_leaf(bx + bend * 2 * bs + dx * bs, 320 + k * 40, 110 * bs, ang, '#14382c', w=14, drop=12, rib=False) for k, (dx, bend) in enumerate(((-40, -20), (0, 10), (40, 30), (-14, 40))) for ang in (-150, -30, -100)) + '</g>'
    edge = '#120a06'
    out += f'<rect x="-40" y="640" width="1160" height="400" fill="#5a4030" stroke="{edge}" stroke-width="6"/>'
    for k in range(10): out += f'<path d="M{-40+k*120} 640 V1040" stroke="#4a3426" stroke-width="3" opacity=".7"/>'
    out += f'<path d="M-80 640 L120 510 L960 510 L1160 640Z" fill="#241a16" stroke="{edge}" stroke-width="6"/>'
    out += f'<circle id="s{n}_wg0" cx="195" cy="810" r="190" fill="url(#gGlow)" opacity="0"/><rect id="s{n}_wn0" x="120" y="740" width="150" height="150" fill="#ffd488" stroke="{edge}" stroke-width="5" opacity=".08"/><path d="M195 740 v150 M120 815 h150" stroke="{edge}" stroke-width="5"/>'
    out += f'<rect x="700" y="690" width="170" height="350" fill="#3a1e10" stroke="{edge}" stroke-width="6"/><rect id="s{n}_dg" x="712" y="702" width="146" height="338" fill="#ffd488" opacity="0"/><path d="M785 760 v280" stroke="{edge}" stroke-width="4"/><circle cx="762" cy="920" r="8" fill="#ffd24a"/><circle cx="808" cy="920" r="8" fill="#ffd24a"/>'
    out += f'<path d="M540 520 V580" stroke="{edge}" stroke-width="4"/><ellipse cx="540" cy="624" rx="34" ry="44" fill="#8a3a2a" stroke="{edge}" stroke-width="5" opacity=".7"/><rect x="526" y="576" width="28" height="10" fill="#6a4a1a"/>'
    out += ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(560,980)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(10))
    out += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="300" fill="#4a3426"/><rect x="-300" y="1032" width="1680" height="14" fill="#6a4a34"/>'
    for k in range(5): near += f'<path d="M-300 {1090+k*58} L1380 {1090+k*58}" stroke="#34241a" stroke-width="4" opacity=".8"/>'
    near += '<rect x="-300" y="1340" width="1680" height="900" fill="#26382c"/><rect x="-300" y="1336" width="1680" height="12" fill="#3a4e3a"/>'
    for i in range(18): near += f'<ellipse cx="{r.randint(20,1060)}" cy="{r.randint(1400,1900)}" rx="{r.randint(9,20)}" ry="{r.randint(5,9)}" fill="#3a4a3a" stroke="#1a2a1e" stroke-width="3"/>'
    return out + f'<g id="s{n}_near">{near}</g>'

def bg_dong(n, mood='night'):
    r = _rd.Random(n * 7 + 3)
    cfg = {'night': ('url(#gNight)', '#16243a', '#1c2e3e', '#1d3328', '#2f4a3a', '#46473c', '#12202a'),
           'day': (f'url(#gDay{n})', '#7fa86a', '#8fb878', '#8fb858', '#5d8a3e', '#d2b27c', '#4a7a3a'),
           'dawn': ('url(#gDawn)', '#6a8a5a', '#7a9a62', '#a9bf6a', '#6a8a3a', '#cfae7a', '#4a6a3a')}[mood]
    sky, h1, h2, gro, edge, path, tree = cfg
    out = f'<g id="s{n}_far"><defs><linearGradient id="gDay{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ec0ee"/><stop offset=".6" stop-color="#bfe2f4"/><stop offset="1" stop-color="#e8f4e0"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="{sky}"/>'
    if mood == 'night':
        out += '<circle cx="800" cy="330" r="200" fill="#f4eed8" opacity=".1"/><circle cx="800" cy="330" r="86" fill="#f6f0dc"/><circle cx="776" cy="312" r="16" fill="#e2dcc4" opacity=".6"/>'
        out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%560}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(40))
    elif mood == 'day':
        out += '<circle cx="840" cy="330" r="190" fill="url(#gSun)" opacity=".7"/><circle cx="840" cy="330" r="70" fill="#fffbe6"/>'
        out += '<circle cx="230" cy="380" r="46" fill="#f4f0e0" opacity=".7"/><circle cx="250" cy="370" r="40" fill="#bfe2f4" opacity=".95"/>' + cloud(450, 260, .8, .5)
    else:
        out += '<circle cx="860" cy="430" r="200" fill="url(#gSun)" opacity=".7"/><circle cx="860" cy="430" r="70" fill="#fffbe6"/>' + cloud(240, 360, 1.0)
    out += f'<path d="M-100 1000 Q150 880 420 960 T1180 930 L1180 1060 L-100 1060Z" fill="{h1}"/><path d="M-100 1020 Q250 940 560 1010 T1180 990 L1180 1060 L-100 1060Z" fill="{h2}"/>'
    for x in (80, 300, 700, 960): out += f'<ellipse cx="{x}" cy="{960+(x%3)*14}" rx="90" ry="64" fill="{tree}" opacity=".9"/>'
    if mood == 'night': out += '<g opacity=".7">' + hut(210, 1020, 1.2) + hut(640, 1018, 1.0) + '</g><rect x="196" y="990" width="16" height="14" fill="#ffd488"/><rect x="632" y="992" width="14" height="12" fill="#ffd488"/>'
    out += '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{gro}"/><rect x="-300" y="1040" width="1680" height="14" fill="{edge}"/>'
    near += f'<polygon points="340,1042 740,1042 1180,2100 -100,2100" fill="{path}" opacity=".85"/>'
    for k in range(7): near += f'<path d="M-300 {1110+k*130} L1380 {1110+k*130}" stroke="{edge}" stroke-width="4" opacity=".35"/>'
    for i in range(16):
        gx, gy = r.randint(20, 1060), r.randint(1100, 1900)
        near += f'<path d="M{gx} {gy} q-6 -26 -14 -34 M{gx} {gy} q2 -30 4 -42 M{gx} {gy} q8 -22 18 -30" stroke="{tree}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for i in range(14): near += f'<ellipse cx="{r.randint(20,1060)}" cy="{r.randint(1100,1900)}" rx="{r.randint(8,18)}" ry="{r.randint(4,8)}" fill="{path}" stroke="{edge}" stroke-width="2"/>'
    if mood == 'night': near += ''.join(f'<circle class="s{n}_ff s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(1100,1700)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(12))
    return out + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'hien': bg_hien, 'dong_n': lambda n: bg_dong(n, 'night'), 'dong_d': lambda n: bg_dong(n, 'day'), 'dong_m': lambda n: bg_dong(n, 'dawn')})

def night_anim(n, a, d, bgk):
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
    for bx in (40, 1040):
        js(f"if(document.getElementById('s{n}_bbs{bx}'))tl.fromTo('#s{n}_bbs{bx}',{{rotation:-1.2}},{{rotation:1.4,svgOrigin:'{bx} 700',duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});")

# ---------- đồ vật ----------
def tre_back(n, tag, x, y, s=1.0):
    o = ''
    cs = [(-150, -1, 520), (-100, -.6, 640), (-50, -.3, 700), (0, 0, 740), (50, .3, 690), (100, .6, 620), (150, 1, 500), (-20, -.15, 600), (25, .2, 560)]
    for i, (dx, bend, h) in enumerate(cs):
        h *= s; bx = x + dx * s; cx = bx + bend * 30 * s; cy = y - h * .6; tx = bx + bend * 90 * s; ty = y - h
        o += f'<path d="M{bx} {y} Q{cx} {cy} {tx} {ty}" stroke="#2f4a2a" stroke-width="{22*s:.0f}" fill="none" stroke-linecap="round"/><path d="M{bx} {y} Q{cx} {cy} {tx} {ty}" stroke="#8a9a42" stroke-width="{15*s:.0f}" fill="none" stroke-linecap="round"/>'
        for t in (.25, .45, .65, .85):
            px = (1 - t) ** 2 * bx + 2 * t * (1 - t) * cx + t * t * tx; py = (1 - t) ** 2 * y + 2 * t * (1 - t) * cy + t * t * ty
            o += f'<path d="M{px-9*s:.0f} {py:.0f} h{18*s:.0f}" stroke="#3a4a1a" stroke-width="4"/><path d="M{px+8*s:.0f} {py:.0f} l{16*s:.0f} {-8*s:.0f} l{-8*s:.0f} {16*s:.0f}Z" fill="#6a4a1a" stroke="#2f2a10" stroke-width="2"/>'
        for ang in (-150, -100, -40, -70):
            o += _leaf(tx, ty, 130 * s, ang + bend * 10, '#5f9a44', w=16 * s, drop=12 * s, rib=False)
    return G(n, tag, o)
def tre_front(n, tag, x, y, s=1.0):
    o = f'<ellipse cx="{x}" cy="{y+30}" rx="{270*s}" ry="{120*s}" fill="#3f6a34" stroke="{_E}" stroke-width="5"/><ellipse cx="{x-60*s}" cy="{y}" rx="{150*s}" ry="{70*s}" fill="#5c9a48" opacity=".8"/>'
    for k, ang in enumerate((-176, -150, -125, -100, -75, -50, -26, -4)):
        o += _leaf(x - 230 * s + k * 66 * s, y + 10, 150 * s, ang, ['#4f8a42', '#5f9a44', '#3f7a3a'][k % 3], w=18 * s, drop=14 * s, rib=False)
    for k in range(7): o += f'<path d="M{x-210*s+k*70*s:.0f} {y+30} l{12*s:.0f} {-30*s:.0f} l{12*s:.0f} {30*s:.0f}Z" fill="#6a4a1a" stroke="#2f2a10" stroke-width="2"/>'
    return G(n, tag, o)
def torch(n, tag, x, y, s=1.0):
    o = f'<path d="M{x} {y} L{x+10*s} {y-170*s}" stroke="#6a4020" stroke-width="{12*s:.0f}" stroke-linecap="round"/><circle cx="{x+12*s}" cy="{y-210*s}" r="{120*s}" fill="url(#gGlow)" opacity=".8"/>'
    o += f'<g id="s{n}_{tag}f"><path d="M{x+10*s} {y-160*s} Q{x-18*s} {y-210*s} {x+10*s} {y-270*s} Q{x+42*s} {y-210*s} {x+10*s} {y-160*s}Z" fill="#ff8a2a" stroke="#8a2a10" stroke-width="3"/><path d="M{x+10*s} {y-170*s} Q{x-4*s} {y-205*s} {x+10*s} {y-235*s} Q{x+24*s} {y-205*s} {x+10*s} {y-170*s}Z" fill="#ffd45a"/></g>'
    return G(n, tag, o)
def flick(n, tag, a, d):
    js(f"tl.fromTo('#s{n}_{tag}f',{{scaleY:.92,scaleX:1.05,transformOrigin:'50% 100%'}},{{scaleY:1.12,scaleX:.94,transformOrigin:'50% 100%',duration:.18,yoyo:true,repeat:{int(d/.18)+1}}},{a:.2f});")
def bench(n, x, y, w):
    return (f'<rect x="{x-w/2}" y="{y-58}" width="{w}" height="70" rx="10" fill="url(#gWood)" stroke="#1a0e08" stroke-width="6"/><path d="M{x-w/2+14} {y-34} H{x+w/2-14}" stroke="#e8c88a" stroke-width="3" opacity=".4"/>'
            f'<rect x="{x-w/2+24}" y="{y+10}" width="22" height="80" fill="#5a3a1c" stroke="#1a0e08" stroke-width="5"/><rect x="{x+w/2-46}" y="{y+10}" width="22" height="80" fill="#5a3a1c" stroke="#1a0e08" stroke-width="5"/>')
def oillamp(n, x, y, s=1.0):
    o = f'<circle id="s{n}_gl" cx="{x}" cy="{y-60*s}" r="{300*s}" fill="url(#gGlow)" opacity="0"/>'
    o += f'<ellipse cx="{x}" cy="{y}" rx="{34*s}" ry="{10*s}" fill="#8a5a2a" stroke="#2a1008" stroke-width="4"/><path d="M{x-30*s} {y} Q{x-44*s} {y-44*s} {x} {y-48*s} Q{x+44*s} {y-44*s} {x+30*s} {y}Z" fill="#c8a050" stroke="#2a1008" stroke-width="4"/>'
    o += f'<path d="M{x-16*s} {y-46*s} Q{x-24*s} {y-100*s} {x} {y-120*s} Q{x+24*s} {y-100*s} {x+16*s} {y-46*s}Z" fill="#fff3d0" opacity=".35" stroke="#2a1008" stroke-width="4"/>'
    o += f'<g id="s{n}_fl" opacity="0"><path d="M{x} {y-50*s} Q{x-12*s} {y-76*s} {x} {y-104*s} Q{x+12*s} {y-76*s} {x} {y-50*s}Z" fill="#ff9a2a" stroke="#8a2a10" stroke-width="2"/><path d="M{x} {y-52*s} Q{x-6*s} {y-70*s} {x} {y-86*s} Q{x+6*s} {y-70*s} {x} {y-52*s}Z" fill="#ffe27a"/></g>'
    return o
def bottle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-22 -90 L-22 -40 Q-52 -20 -52 40 L-52 80 Q-52 96 -36 96 L36 96 Q52 96 52 80 L52 40 Q52 -20 22 -40 L22 -90Z" fill="#8ac0a0" stroke="#1a2a20" stroke-width="6" stroke-linejoin="round"/>'
            '<rect x="-24" y="-108" width="48" height="22" rx="6" fill="#c8a040" stroke="#1a2a20" stroke-width="5"/><rect x="-40" y="10" width="80" height="50" fill="#f4eed8" stroke="#1a2a20" stroke-width="4"/></g>')
def phone(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-38" y="-70" width="76" height="130" rx="12" fill="#1a1e2a" stroke="#0a0c12" stroke-width="5"/><rect x="-30" y="-58" width="60" height="100" rx="6" fill="#7ad0f0"/>'
            '<path d="M-30 -20 Q-10 -30 4 -12 T30 -14" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/><path d="M0 -4 q-14 -22 0 -34 q14 12 0 34Z" fill="#e0453a" stroke="#6a1a10" stroke-width="3"/><circle cx="0" cy="-26" r="5" fill="#fff"/></g>')
def flashlight(n, tag, x, y, s=1.0):
    return G(n, tag, f'<g transform="translate({x},{y}) scale({s})"><rect x="-14" y="-62" width="28" height="86" rx="8" fill="#c04a3a" stroke="#2a1008" stroke-width="5"/><path d="M-22 -62 L22 -62 L30 -86 L-30 -86Z" fill="#9aa0a8" stroke="#2a1008" stroke-width="5" stroke-linejoin="round"/><ellipse cx="0" cy="-86" rx="30" ry="9" fill="#fff3b0" stroke="#2a1008" stroke-width="4"/></g>')
def gps(n, tag, x, y, s=1.0):
    o = f'<rect x="{x-24*s}" y="{y-16*s}" width="{48*s}" height="{32*s}" rx="6" fill="#2a3a4a" stroke="#0a1018" stroke-width="4"/><circle cx="{x-10*s}" cy="{y}" r="{5*s}" fill="#5af08a"/><path d="M{x+10*s} {y-16*s} V{y-44*s}" stroke="#0a1018" stroke-width="5"/>'
    o += f'<path d="M{x-14*s} {y-62*s} q{14*s} {-14*s} {28*s} 0 M{x-26*s} {y-76*s} q{26*s} {-24*s} {52*s} 0" stroke="#7ad0f0" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return G(n, tag, o)
def satellite(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-20)"><rect x="-26" y="-20" width="52" height="40" rx="6" fill="#c8ccd4" stroke="#2a2e3a" stroke-width="5"/><rect x="-110" y="-16" width="76" height="32" fill="#2a5aa0" stroke="#2a2e3a" stroke-width="4"/><rect x="34" y="-16" width="76" height="32" fill="#2a5aa0" stroke="#2a2e3a" stroke-width="4"/>'
            '<path d="M-72 -16 V16 M-50 -16 V16 M50 -16 V16 M72 -16 V16" stroke="#8ab0e0" stroke-width="3"/><circle cx="0" cy="0" r="8" fill="#e0453a"/></g>')
def stopsign(n, x, y, r=150, tag='st'):
    pts = ' '.join(f'{x+r*_m.cos(_m.radians(22.5+45*k)):.0f},{y+r*_m.sin(_m.radians(22.5+45*k)):.0f}' for k in range(8))
    return G(n, tag, f'<polygon points="{pts}" fill="#d63a2a" stroke="#fff3d6" stroke-width="10"/>' + txt(x, y + 30, 'DỪNG', 84, '#fff3d6'))
def fist(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-100" y="-60" width="200" height="150" rx="46" fill="{SKIN}" stroke="#3a1a0c" stroke-width="7"/>'
    o += ''.join(f'<rect x="{-100+i*50}" y="-96" width="48" height="76" rx="22" fill="{SKIN}" stroke="#3a1a0c" stroke-width="6"/>' for i in range(4))
    o += '<rect x="-64" y="-6" width="128" height="46" rx="23" fill="#ffd24a" opacity=".55" stroke="#c0801a" stroke-width="5" stroke-dasharray="10 8"/>'
    o += '<path d="M120 20 H72" stroke="#d63a2a" stroke-width="10" stroke-linecap="round"/><path d="M92 -2 L70 20 L92 42" stroke="#d63a2a" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return o
def cloud_g(x, y, sc=1.0, op=.96):
    return f'<g opacity="{op}" fill="#8a94a8" stroke="#5a6478" stroke-width="4"><ellipse cx="{x}" cy="{y}" rx="{150*sc}" ry="{40*sc}"/><ellipse cx="{x-70*sc}" cy="{y-26*sc}" rx="{80*sc}" ry="{34*sc}"/><ellipse cx="{x+50*sc}" cy="{y-34*sc}" rx="{96*sc}" ry="{40*sc}"/></g>'
def bubble(n, tag, x, y, rx, ry, tx, ty):
    return G(n, tag, f'<path d="M{x-40} {y+ry-20} L{tx} {ty} L{x+50} {y+ry-30}Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="7" stroke-linejoin="round"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/><ellipse cx="{x}" cy="{y}" rx="{rx-16}" ry="{ry-16}" fill="#e8f0e0" opacity=".6"/>')
def lit(n, x=540, y=900, r=560, op=.5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gGlow)" opacity="{op}"/>'
def slide(n, tag, a, t, dx, dur): js(f"tl.to('#s{n}_{tag}',{{x:{dx},duration:{dur:.2f},ease:'none'}},{a+t:.2f});")
def drawline(n, tag, a, t, dur): js(f"tl.fromTo('#s{n}_{tag}',{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{dur:.2f},ease:'none'}},{a+t:.2f});")
def pline(n, tag, d_attr, col='#ffd24a', w=10):
    return f'<path id="s{n}_{tag}" d="{d_attr}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

# ---------- nền mới tập 15 (không dùng lại nền tập trước) ----------
def _stars(n, cnt=34, ymax=480):
    return ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%ymax}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(cnt))
def _moon(x, y, r=84):
    return f'<circle cx="{x}" cy="{y}" r="{r*2.3:.0f}" fill="#f4eed8" opacity=".09"/><circle cx="{x}" cy="{y}" r="{r}" fill="#f6f0dc"/><circle cx="{x-24}" cy="{y-18}" r="14" fill="#e2dcc4" opacity=".6"/><circle cx="{x+22}" cy="{y+20}" r="10" fill="#e2dcc4" opacity=".5"/>'
def _fireflies(n, r, y0=1060, y1=1700, k=12):
    return ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(y0,y1)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(k))

# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
def _wall_floor(n, c1, c2, f1, f2, gid):
    o = f'<g id="s{n}_far">' + _grad(n, gid, c1, c2) + f'<rect x="-300" y="-800" width="1680" height="1840" fill="url(#{gid}{n})"/>'
    return o, _floor(n, f1, f2)
def bg_ph29(n):
    r = _rd.Random(n * 7 + 17)
    o, fl = _wall_floor(n, '#f7e6c4', '#e6c694', '#b08050', '#5a3a1e', 'pa')
    o += '<rect x="70" y="360" width="250" height="300" rx="8" fill="#cfeaf6" stroke="#7a4a24" stroke-width="12"/><path d="M195 360 V660 M70 510 H320" stroke="#7a4a24" stroke-width="7"/><path d="M40 330 q40 160 20 360 h70 q-20 -200 20 -360Z" fill="#e0707a" stroke="#7a2a34" stroke-width="5"/><path d="M350 330 q-40 160 -20 360 h-70 q20 -200 -20 -360Z" fill="#e0707a" stroke="#7a2a34" stroke-width="5"/>'
    o += '<rect x="800" y="250" width="270" height="790" fill="#7a4a24"/><rect x="826" y="276" width="244" height="764" fill="url(#gOut%d)"/>' % n
    o += f'<circle cx="980" cy="470" r="90" fill="#fff6b0" opacity=".9"/><path d="M826 820 q60 -120 130 -40 q40 -90 114 -30 V1040 H826Z" fill="#7ab45a" opacity=".85"/>'
    o += f'<g clip-path="url(#dc{n})"><g class="s{n}_cl"><ellipse cx="900" cy="380" rx="60" ry="22" fill="#fff" opacity=".85"/><ellipse cx="940" cy="366" rx="40" ry="20" fill="#fff" opacity=".85"/></g><g class="s{n}_pass"><g transform="translate(1100,1030) scale(.62)"><use href="#figN"/></g></g><g class="s{n}_brd"><path d="M880 340 q12 -14 24 0 q12 -14 24 0" stroke="#3a2a1a" stroke-width="4" fill="none"/></g></g>'
    o += f'<g transform="translate(560,330)"><rect x="-44" y="0" width="88" height="170" rx="12" fill="#8a5a30" stroke="#4a2a10" stroke-width="6"/><circle cx="0" cy="40" r="26" fill="#fff6dc" stroke="#4a2a10" stroke-width="4"/><path d="M0 40 V22 M0 40 L13 46" stroke="#2a1a10" stroke-width="3" stroke-linecap="round"/></g><g class="s{n}_pend"><path d="M560 400 V470" stroke="#4a2a10" stroke-width="4"/><circle cx="560" cy="478" r="12" fill="#e0b848" stroke="#4a2a10" stroke-width="4"/></g>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/>{_walldecor(n)}</g>'
    near = fl + _decor(n, r) + '<path d="M826 1040 L520 1180 L860 1260 L1080 1060Z" fill="#fff3b0" opacity=".28"/>' + _fireflies(n, r, 1060, 1500, 4)
    defs = f'<defs><clipPath id="dc{n}"><rect x="826" y="276" width="244" height="764"/></clipPath><linearGradient id="gOut{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#fff3b8"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{near}</g>'
def bg_cua29(n):
    r = _rd.Random(n * 5 + 3)
    o, fl = _wall_floor(n, '#efd9b4', '#d8b684', '#a87a4a', '#523418', 'ca')
    o += '<rect x="150" y="230" width="780" height="810" fill="#6a3c1c"/><rect x="190" y="270" width="700" height="770" fill="url(#gOc%d)"/>' % n
    o += '<circle cx="740" cy="480" r="110" fill="#fff6b0" opacity=".9"/><path d="M190 840 q100 -150 220 -50 q80 -120 190 -30 q120 -80 280 20 V1040 H190Z" fill="#7ab45a" opacity=".85"/>'
    o += f'<g clip-path="url(#dd{n})"><g class="s{n}_cl"><ellipse cx="300" cy="400" rx="90" ry="30" fill="#fff" opacity=".85"/><ellipse cx="360" cy="378" rx="60" ry="28" fill="#fff" opacity=".85"/></g><g class="s{n}_pass"><g transform="translate(940,1035) scale(1.1)"><use href="#figN"/></g></g><g class="s{n}_brd"><path d="M300 330 q16 -18 32 0 q16 -18 32 0" stroke="#3a2a1a" stroke-width="5" fill="none"/></g></g>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".25"/></g>'
    defs = f'<defs><clipPath id="dd{n}"><rect x="190" y="270" width="700" height="770"/></clipPath><linearGradient id="gOc{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#fff3b8"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{fl}{_fireflies(n, r, 1060, 1500, 4)}</g>'
def bg_bep29(n):
    r = _rd.Random(n * 9 + 5)
    o, fl = _wall_floor(n, '#ead8bc', '#c8a878', '#9a7450', '#4a301a', 'bb')
    o += '<rect x="60" y="560" width="420" height="480" rx="10" fill="#6a6a74" stroke="#2a2a34" stroke-width="10"/><ellipse cx="270" cy="560" rx="210" ry="30" fill="#3a3a44"/><path d="M200 520 q-20 -70 10 -130 M280 520 q-20 -90 8 -170 M360 520 q-20 -60 8 -110" stroke="#fff" stroke-width="10" fill="none" opacity=".5" stroke-linecap="round"/>'
    o += '<rect x="560" y="330" width="420" height="30" rx="8" fill="#6a4a2a"/>' + ''.join(f'<ellipse cx="{x}" cy="320" rx="46" ry="20" fill="#e8e8f0" stroke="#5a5a6a" stroke-width="5"/>' for x in (620, 720, 820, 920))
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    return o + f'<g id="s{n}_near">{fl}{_fireflies(n, r, 1060, 1500, 4)}</g>'
def bg_goc29(n):
    r = _rd.Random(n * 3 + 29)
    o, fl = _wall_floor(n, '#f4dcb8', '#dcb07c', '#a8784a', '#4a2c14', 'gg')
    o += '<path d="M700 -300 V1040" stroke="#b8905c" stroke-width="10"/><rect x="760" y="300" width="230" height="300" rx="8" fill="#fff6dc" stroke="#6a4020" stroke-width="10"/><path d="M790 560 q50 -150 100 -30 q30 -100 70 0" fill="none" stroke="#4a8a6a" stroke-width="8"/>'
    o += f'<circle cx="200" cy="260" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".45"/>{_walldecor(n)}</g>'
    return o + f'<g id="s{n}_near">{fl}{_decor(n, r)}{_fireflies(n, r, 1060, 1500, 5)}</g>'
BGS_NEW.update({'ph29': bg_ph29, 'cua29': bg_cua29, 'bep29': bg_bep29, 'goc29': bg_goc29})

def amb29(n, a, d, k):
    decor_anim(n, a, d)
    js(f"if(document.querySelector('.s{n}_lan'))tl.fromTo('.s{n}_lan',{{rotation:-5}},{{rotation:5,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' -254';}},duration:2.0,yoyo:true,repeat:{max(1,int(d/2.0))+1},ease:'sine.inOut',stagger:.4}},{a:.2f});")
    if k not in ('ph29', 'cua29', 'pho29', 'hien29'): return
    if k in ('pho29', 'hien29'):
        js(f"if(document.querySelector('.s{n}_cl'))tl.fromTo('.s{n}_cl',{{x:0}},{{x:-120,duration:{d+.6:.2f},ease:'none'}},{a:.2f});"); return
    w = 1.0 if k == 'ph29' else 3.0
    js(f"tl.fromTo('.s{n}_cl',{{x:0}},{{x:{-60*w:.0f},duration:{d+.6:.2f},ease:'none'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_pass',{{x:0}},{{x:{-330 if k=='ph29' else -480},duration:{d+.6:.2f},ease:'none'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_brd',{{x:0,y:0}},{{x:{-120*w:.0f},y:-26,duration:{d+.6:.2f},ease:'sine.inOut'}},{a:.2f});")
    if k == 'ph29': js(f"tl.fromTo('.s{n}_pend',{{rotation:-12}},{{rotation:12,svgOrigin:'560 400',duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},ease:'sine.inOut'}},{a:.2f});")
# ----- nền mới cho tập 27 (đa dạng bối cảnh) -----
def bg_dem29(n):
    r = _rd.Random(n * 11 + 1)
    o = _grad(n, 'dm', '#2c2c6a', '#0e0e34') + f'<g id="s{n}_far"><rect x="-300" y="-800" width="1680" height="1840" fill="url(#dm{n})"/>'
    o += ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(20,1060)}" cy="{r.randint(40,760)}" r="{r.choice([2,3,4])}" fill="#fff6c8"/>' for _ in range(26))
    o += f'<circle cx="840" cy="250" r="140" fill="url(#gGlow)" opacity=".5"/><circle cx="840" cy="250" r="86" fill="#fff3b8"/><circle cx="870" cy="232" r="86" fill="#2a2a66" opacity=".0"/></g>'
    return o + f'<g id="s{n}_near">{_floor(n, "#241c40", "#120e28")}</g>'
def bg_pho29(n):
    r = _rd.Random(n * 13 + 2)
    o = _grad(n, 'ps', '#bfe8ff', '#fff3b8') + f'<g id="s{n}_far"><rect x="-300" y="-800" width="1680" height="1840" fill="url(#ps{n})"/><circle cx="880" cy="280" r="100" fill="#fff6b0" opacity=".9"/>'
    o += f'<g class="s{n}_cl"><ellipse cx="260" cy="260" rx="110" ry="36" fill="#fff" opacity=".9"/><ellipse cx="330" cy="236" rx="70" ry="32" fill="#fff" opacity=".9"/></g>'
    o += '<path d="M-100 820 q200 -190 420 -40 q220 -170 440 -20 q200 -110 420 40 V1040 H-100Z" fill="#8cc468" opacity=".9"/>'
    o += ''.join(f'<g transform="translate({x},960)"><rect x="-10" y="-120" width="20" height="120" fill="#7a4a24"/><circle cx="0" cy="-150" r="64" fill="#5a9a44" stroke="#2a5a22" stroke-width="5"/></g>' for x in (370, 700))
    o += '</g>'
    return o + f'<g id="s{n}_near">{_floor(n, "#d8b684", "#a07a48")}</g>'
def bg_hien29(n):
    o, fl = _wall_floor(n, '#f3dcb0', '#dcb888', '#b8864e', '#5a3a1e', 'hn')
    o += '<rect x="170" y="330" width="740" height="710" fill="#6a3c1c"/><rect x="200" y="360" width="680" height="680" fill="url(#gHn%d)"/>' % n
    o += '<circle cx="700" cy="520" r="90" fill="#fff6b0" opacity=".9"/><path d="M200 880 q100 -150 220 -50 q80 -120 190 -30 q120 -80 270 20 V1040 H200Z" fill="#7ab45a" opacity=".85"/>'
    o += f'<g class="s{n}_cl"><ellipse cx="380" cy="470" rx="90" ry="28" fill="#fff" opacity=".85"/></g>'
    o += '<rect x="60" y="250" width="120" height="800" fill="#7a4a24" stroke="#4a2a10" stroke-width="6"/><rect x="900" y="250" width="120" height="800" fill="#7a4a24" stroke="#4a2a10" stroke-width="6"/><rect x="40" y="230" width="1000" height="60" rx="10" fill="#6a3c1c" stroke="#3a1c08" stroke-width="6"/></g>'
    defs = f'<defs><linearGradient id="gHn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#fff3b8"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{fl}{_decor(n, None)}</g>'
def bg_ky29(n):
    r = _rd.Random(n * 17 + 4)
    o, fl = _wall_floor(n, '#e8d2a8', '#bfa070', '#a88858', '#5a4428', 'ky')
    o += '<rect x="70" y="360" width="250" height="300" rx="8" fill="#e4dcc0" stroke="#7a5a34" stroke-width="12"/><path d="M195 360 V660 M70 510 H320" stroke="#7a5a34" stroke-width="7"/>'
    o += '<rect x="800" y="250" width="270" height="790" fill="#7a5a34"/><rect x="826" y="276" width="244" height="764" fill="#e8e0c0"/>' + _walldecor(n) + '</g>'
    vig = f'<defs><radialGradient id="vg{n}" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#3a2410" stop-opacity="0"/><stop offset="1" stop-color="#3a2410" stop-opacity=".65"/></radialGradient></defs>'
    return vig + o + f'<g id="s{n}_near">{fl}</g><rect x="-300" y="-300" width="1680" height="2540" fill="url(#vg{n})"/>'
def bg_chieu29(n):
    r = _rd.Random(n * 19 + 6)
    o, fl = _wall_floor(n, '#fbd096', '#e8905a', '#a8703e', '#4a2a14', 'ch')
    o += '<rect x="70" y="330" width="260" height="320" rx="8" fill="url(#gSs%d)" stroke="#7a4a24" stroke-width="12"/><path d="M200 330 V650 M70 490 H330" stroke="#7a4a24" stroke-width="7"/><circle cx="200" cy="560" r="60" fill="#ffd070" opacity=".9"/>' % n
    o += f'<circle cx="200" cy="480" r="300" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/>{_walldecor(n)}</g>'
    defs = f'<defs><linearGradient id="gSs{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a6a"/><stop offset="1" stop-color="#ffd890"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{fl}{_decor(n, r)}{_fireflies(n, r, 1060, 1500, 5)}</g>'
def bg_plan29(n):
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2540" fill="#efe3c6"/>' + ''.join(f'<path d="M{k*90-90} -300 V2300" stroke="#d8c8a0" stroke-width="2"/><path d="M-300 {k*90} H1400" stroke="#d8c8a0" stroke-width="2"/>' for k in range(0, 24)) + '</g>'
    return o + f'<g id="s{n}_near"></g>'
BGS_NEW.update({'dem29': bg_dem29, 'pho29': bg_pho29, 'hien29': bg_hien29, 'ky29': bg_ky29, 'chieu29': bg_chieu29, 'plan29': bg_plan29})

_CHK = '<g><ellipse cx="0" cy="-34" rx="34" ry="26" fill="#c8602a" stroke="#5a2a10" stroke-width="5"/><circle cx="-30" cy="-64" r="17" fill="#c8602a" stroke="#5a2a10" stroke-width="5"/><path d="M-46 -64 l-16 6 l16 6Z" fill="#f0b020"/><path d="M-32 -82 q4 -12 10 0" stroke="#d02a1a" stroke-width="6" fill="none"/><circle cx="-34" cy="-66" r="3" fill="#2a1408"/><path d="M-6 -40 q-10 20 -30 14" fill="#a8481a" stroke="#5a2a10" stroke-width="3"/><path d="M-10 -6 v10 M10 -6 v10" stroke="#e0a020" stroke-width="5"/></g>'
def _decor(n, r):
    rug = '<ellipse cx="560" cy="1210" rx="330" ry="46" fill="#a8382a" stroke="#5a1a10" stroke-width="6"/><ellipse cx="560" cy="1210" rx="250" ry="30" fill="none" stroke="#f2c864" stroke-width="5" stroke-dasharray="18 14"/>'
    shoes = '<g transform="translate(120,1170)"><ellipse cx="0" cy="0" rx="36" ry="14" fill="#6a4a2a" stroke="#2a1408" stroke-width="4"/><ellipse cx="70" cy="6" rx="36" ry="14" fill="#6a4a2a" stroke="#2a1408" stroke-width="4"/></g>'
    bas = '<g transform="translate(930,1170)"><path d="M-60 -60 Q0 -110 60 -60 L48 0 H-48Z" fill="#c8963a" stroke="#6a4a14" stroke-width="5"/><path d="M-50 -34 H50 M-44 -16 H44" stroke="#8a6a24" stroke-width="4"/></g>'
    chk = f'<g class="s{n}_chk" transform="translate(-120,1130) scale(-.9,.9)">{_CHK}</g>'
    chicks = ''.join(f'<g class="s{n}_chc" transform="translate({-260-k*95},{1150+k*6}) scale(-.4,.4)"><g class="s{n}_chh">{_CHK}</g></g>' for k in range(3))
    cat = (f'<g transform="translate(760,1225)"><ellipse cx="0" cy="-26" rx="42" ry="24" fill="#e8a24a" stroke="#5a3410" stroke-width="5"/><circle cx="-40" cy="-50" r="20" fill="#e8a24a" stroke="#5a3410" stroke-width="5"/>'
           '<path d="M-54 -66 l4 -20 l12 14Z M-34 -68 l8 -18 l8 18Z" fill="#e8a24a" stroke="#5a3410" stroke-width="4"/><circle cx="-46" cy="-52" r="3" fill="#2a1408"/><circle cx="-33" cy="-52" r="3" fill="#2a1408"/>'
           f'<path class="s{n}_tail" d="M40 -30 Q80 -50 70 -86" stroke="#e8a24a" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    return rug + shoes + bas + chk + chicks + cat
def decor_anim(n, a, d):
    js(f"if(document.querySelector('.s{n}_chc'))tl.to('.s{n}_chc',{{x:1300,duration:{max(d,3)+1:.2f},ease:'none'}},{a+.15:.2f});if(document.querySelector('.s{n}_chc'))tl.to('.s{n}_chh',{{y:-20,duration:.18,yoyo:true,repeat:{int(max(d,3)/.18)},ease:'sine.inOut',stagger:.05}},{a:.2f});if(document.querySelector('.s{n}_tail'))tl.to('.s{n}_tail',{{rotation:22,svgOrigin:'800 1195',duration:.7,yoyo:true,repeat:{int(max(d,3)/.7)},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_chk'))tl.to('.s{n}_chk',{{x:1300,duration:{max(d,3)+1:.2f},ease:'none'}},{a:.2f});")

def _walldecor(n):
    o = '<rect x="-300" y="-340" width="1680" height="86" fill="#7a4a24" stroke="#4a2a10" stroke-width="6"/><path d="M-300 -296 H1380" stroke="#5a3418" stroke-width="5"/>'
    o += ''.join(f'<path d="M{x} -254 L{x+60} -200" stroke="#6a3c1c" stroke-width="10"/><path d="M{x} -254 L{x-60} -200" stroke="#6a3c1c" stroke-width="10"/>' for x in (180, 540, 900))
    for x in (330, 760):
        o += f'<g class="s{n}_lan" data-x="{x}"><path d="M{x} -254 V-150" stroke="#3a1c08" stroke-width="5"/><ellipse cx="{x}" cy="-104" rx="42" ry="54" fill="#d8382a" stroke="#7a1a10" stroke-width="6"/><path d="M{x-30} -104 H{x+30}" stroke="#f2c864" stroke-width="4"/><rect x="{x-14}" y="-160" width="28" height="12" fill="#f2c864"/><path d="M{x} -50 v36" stroke="#f2c864" stroke-width="6"/></g>'
    for x in (110, 970):
        o += f'<g class="s{n}_lan" data-x="{x}"><path d="M{x} -254 V60" stroke="#3a1c08" stroke-width="4"/>' + ''.join(f'<path d="M{x} {-200+k*52} q-26 16 -8 44 q14 -6 8 -44Z" fill="#d8382a" stroke="#7a1a10" stroke-width="3"/><path d="M{x} {-200+k*52} q26 16 8 44 q-14 -6 -8 -44Z" fill="#e8a020" stroke="#7a4a10" stroke-width="3"/>' for k in range(5)) + '</g>'
    o += '<rect x="400" y="130" width="280" height="14" rx="4" fill="#7a4a24" stroke="#4a2a10" stroke-width="4"/><path d="M430 144 v20 M650 144 v20" stroke="#4a2a10" stroke-width="5"/>'
    o += ''.join(f'<path d="M{x-24} 130 q-8 -36 6 -52 h36 q14 16 6 52Z" fill="{c}" stroke="#4a2a10" stroke-width="4"/>' for x, c in ((460, '#b8603a'), (540, '#8a9a4a'), (620, '#c89a3a')))
    return o
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
# ---------- cảnh tập 15 ----------
def title(n, text, col='#a6e04a', y=330, size=84, tag='pq'):
    return G(n, tag, txt(540, y, text, size, col))
def curls(x, y, col='#ff9ac0', k=3, dx=70):
    return ''.join(f'<path d="M{x+i*dx} {y} q-24 -34 0 -64 t0 -64" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>' for i in range(k))
def ghost(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 0 Q-70 -120 0 -130 Q70 -120 60 0 L40 -16 L20 0 L0 -16 L-20 0 L-40 -16Z" fill="#f4f4ff" stroke="#3a3a5a" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-22" cy="-82" rx="8" ry="12" fill="#2a2a4a"/><ellipse cx="22" cy="-82" rx="8" ry="12" fill="#2a2a4a"/><ellipse cx="0" cy="-52" rx="9" ry="12" fill="#2a2a4a"/></g>')
def dog(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-60" rx="80" ry="46" fill="#c8964a" stroke="#3a1a0c" stroke-width="6"/>'
            '<path d="M70 -70 q40 -50 52 -70" stroke="#3a1a0c" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M70 -70 q40 -50 52 -70" stroke="#c8964a" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<circle cx="-84" cy="-92" r="40" fill="#d6a45a" stroke="#3a1a0c" stroke-width="6"/><path d="M-110 -122 l-12 -34 l34 18Z M-70 -126 l22 -30 l8 36Z" fill="#8a5a2a" stroke="#3a1a0c" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-110" cy="-84" rx="16" ry="12" fill="#3a1a0c"/><circle cx="-92" cy="-102" r="6" fill="#2a1008"/><path d="M-120 -66 q14 24 28 0Z" fill="#e8706a" stroke="#3a1a0c" stroke-width="3"/>'
            '<rect x="-52" y="-24" width="20" height="26" fill="#b8863a" stroke="#3a1a0c" stroke-width="5"/><rect x="34" y="-24" width="20" height="26" fill="#b8863a" stroke="#3a1a0c" stroke-width="5"/></g>')
def eyes(x, y):
    return f'<ellipse cx="{x-22}" cy="{y}" rx="10" ry="14" fill="#ffe27a"/><ellipse cx="{x+22}" cy="{y}" rx="10" ry="14" fill="#ffe27a"/>'
def incense(x, y, s=1.0):
    st = ''.join(f'<path d="M{x+i*30*s} {y} v{-200*s}" stroke="#a8641e" stroke-width="{7*s}" stroke-linecap="round"/><circle cx="{x+i*30*s}" cy="{y-200*s}" r="{7*s}" fill="#ff5a2a"/><path d="M{x+i*30*s} {y-210*s} q-26 -40 0 -80 t0 -80" stroke="#e8e8e8" stroke-width="7" fill="none" opacity=".7" stroke-linecap="round"/>' for i in (-1, 0, 1))
    return st + f'<ellipse cx="{x}" cy="{y+6}" rx="{70*s}" ry="{16*s}" fill="#8a5a2a" stroke="#2a1008" stroke-width="5"/>'
def warn(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -130 L120 70 L-120 70Z" fill="#ffd24a" stroke="#3a1a0c" stroke-width="10" stroke-linejoin="round"/><path d="M0 -60 v70" stroke="#3a1a0c" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="40" r="11" fill="#3a1a0c"/></g>'
def xmark(x, y, r=110, col='#e03a2a'):
    return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="18"/><path d="M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7}" stroke="{col}" stroke-width="18" stroke-linecap="round"/></g>'

# ---------- đồ vật và cảnh tập 16 ----------
def arcs(x, y, d=1, k=3, col='#ffd24a', s=1.0):
    return ''.join(f'<path d="M{x+d*i*46*s} {y-(40+i*22)*s} q{d*34*s} {(40+i*22)*s} 0 {(80+i*44)*s}" stroke="{col}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round" opacity="{1-i*.2:.2f}"/>' for i in range(k))
def flame(x, y, s=1.0):
    return f'<g><path d="M{x} {y} Q{x-34*s} {y-40*s} {x} {y-110*s} Q{x+34*s} {y-40*s} {x} {y}Z" fill="#ff9a2a" stroke="#8a2a10" stroke-width="4"/><path d="M{x} {y-6*s} Q{x-16*s} {y-34*s} {x} {y-64*s} Q{x+16*s} {y-34*s} {x} {y-6*s}Z" fill="#ffe27a"/><circle cx="{x}" cy="{y-40*s}" r="{70*s}" fill="url(#gGlow)" opacity=".7"/></g>'
def heart(x, y, s=1.0):
    return f'<path d="M{x} {y+60*s} C{x-110*s} {y-10*s} {x-60*s} {y-90*s} {x} {y-30*s} C{x+60*s} {y-90*s} {x+110*s} {y-10*s} {x} {y+60*s}Z" fill="#e03a4a" stroke="#5a0a14" stroke-width="7" stroke-linejoin="round"/>'
def wisp(x, y, s=1.0):
    return f'<path d="M{x} {y} q{-30*s} {-40*s} 0 {-80*s} t0 {-80*s}" stroke="#e8f0ff" stroke-width="{16*s:.0f}" fill="none" stroke-linecap="round" opacity=".85"/><circle cx="{x}" cy="{y-170*s}" r="{22*s}" fill="#e8f0ff" opacity=".9"/>'
def shield(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -120 L100 -80 V10 Q100 90 0 130 Q-100 90 -100 10 V-80Z" fill="#a6e04a" stroke="#2a4a0a" stroke-width="9" stroke-linejoin="round"/><circle cx="0" cy="-10" r="38" fill="#fff3d0" stroke="#2a4a0a" stroke-width="6"/></g>'
def finger(kind, x, y, s):
    f = facexy(kind, x, y, s)
    return f'<rect x="{x-9}" y="{f["my"]-54}" width="18" height="70" rx="9" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="4"/>'
def shush(n, x, y):
    return G(n, 'sh', f'<ellipse cx="{x}" cy="{y}" rx="170" ry="80" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + txt(x, y + 28, 'SUỴT', 86, '#c0301a'))
def silh(x, y, s):
    return U('manO', x, y, s, ' style="filter:brightness(.16) saturate(.4)"')

# ---------- đồ vật tập 21 ----------
def bubble(n, x, y, w, h, text, sz=56, col='#6a3a1a', key='bb', tail='l'):
    t = f'<path d="M{x-w/2+60} {y+h/2-6} l-30 60 l80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>' if tail == 'l' else f'<path d="M{x+w/2-60} {y+h/2-6} l30 60 l-80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>'
    return G(n, key, f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="36" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + t + txt(x, y + sz * .34, text, sz, col))
def tick(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="90" fill="#4ac05a" stroke="#0a3a10" stroke-width="9"/><path d="M-44 4 L-12 38 L48 -34" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def bulb(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="150" fill="url(#gGlow)" opacity=".8"/><path d="M0 -70 Q-56 -70 -56 -14 Q-56 18 -26 40 V62 H26 V40 Q56 18 56 -14 Q56 -70 0 -70Z" fill="#fff0a0" stroke="#7a5a0a" stroke-width="7" stroke-linejoin="round"/>'
            '<rect x="-26" y="62" width="52" height="30" rx="8" fill="#9a9a9a" stroke="#3a3a3a" stroke-width="6"/></g>')

def tien(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-96" y="-52" width="192" height="104" rx="10" fill="#7ccd7a" stroke="#1a5a26" stroke-width="7"/><rect x="-80" y="-38" width="160" height="76" rx="6" fill="none" stroke="#2a7a3a" stroke-width="4"/><circle r="24" fill="#b8ecb0" stroke="#2a7a3a" stroke-width="5"/><circle cx="-62" cy="-18" r="9" fill="#2a7a3a"/><circle cx="62" cy="18" r="9" fill="#2a7a3a"/></g>'
def xu(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="#ffd24a" stroke="#8a5a0a" stroke-width="7"/><circle r="26" fill="none" stroke="#c8901a" stroke-width="5"/><path d="M-10 -12 v24 M10 -12 v24" stroke="#c8901a" stroke-width="6" stroke-linecap="round"/></g>'
def giay(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-50 -10 L-30 -48 L10 -36 L48 -50 L56 -4 L38 40 L-6 28 L-44 44Z" fill="#ece6d4" stroke="#7a7060" stroke-width="5" stroke-linejoin="round"/><path d="M-26 -14 L12 -6 M-20 14 L30 8" stroke="#a89c88" stroke-width="4"/></g>'
def vi(x, y, s=1.0, mode='shut', idp=''):
    idl = f' id="{idp}"' if idp else ''
    o = f'<g transform="translate({x},{y}) scale({s})"><g{idl}>'
    if mode == 'shut':
        o += '<rect x="-170" y="-100" width="340" height="200" rx="34" fill="#c8301e" stroke="#5a0e08" stroke-width="8"/><path d="M-170 -50 Q0 10 170 -50" fill="none" stroke="#7a1a10" stroke-width="7"/><circle cx="0" cy="-8" r="26" fill="#ffd24a" stroke="#8a5a0a" stroke-width="6"/><circle cx="0" cy="-8" r="9" fill="#c8901a"/>'
        return o + '</g></g>'
    o += '<rect x="-170" y="-100" width="340" height="200" rx="34" fill="#3a0a06" stroke="#5a0e08" stroke-width="8"/>'
    if mode == 'note': o += tien(0, -92, .78, -4) + tien(-20, -104, .7, 6)
    elif mode == 'neat': o += tien(-70, -100, .62, -3) + tien(10, -110, .62, 2) + tien(86, -100, .62, 5)
    elif mode == 'stuffed': o += giay(-84, -96, 1.0, -12) + giay(0, -116, 1.1, 8) + giay(86, -96, 1.0, 20) + giay(-30, -138, .8, 30)
    o += '<path d="M-170 -34 Q-170 -50 -150 -50 H150 Q170 -50 170 -34 V70 Q170 100 140 100 H-140 Q-170 100 -170 70Z" fill="#c8301e" stroke="#5a0e08" stroke-width="8"/><circle cx="0" cy="-20" r="22" fill="#ffd24a" stroke="#8a5a0a" stroke-width="6"/>'
    if mode == 'empty': o += '<path d="M-110 -80 q40 20 80 0 M40 -80 q40 20 80 0" stroke="#5a1a10" stroke-width="5" fill="none" opacity=".7"/>'
    return o + '</g></g>'
def soundlines(x, y, s=1.0, col='#ffd24a'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"><path d="M-60 -40 q-26 40 0 80"/><path d="M-110 -70 q-44 70 0 140"/><path d="M60 -40 q26 40 0 80"/><path d="M110 -70 q44 70 0 140"/></g>'
def warn(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -130 L120 70 L-120 70Z" fill="#ffd24a" stroke="#3a1a0c" stroke-width="10" stroke-linejoin="round"/><path d="M0 -60 v70" stroke="#3a1a0c" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="40" r="11" fill="#3a1a0c"/></g>'
# ---------- đồ vật tập 22 ----------
import re as _re
def dogx(x, y, s=1.0, flip=False, black=False, rot=0, cls=''):
    d = dog(0, 0, 1.0)
    if black:
        for a, b in (('#c8964a', '#2a2a32'), ('#d6a45a', '#3a3a46'), ('#b8863a', '#1e1e24'), ('#8a5a2a', '#16161c')): d = d.replace(a, b)
    i1 = d.index('<path d="M70 -70'); i2 = d.index('<circle cx="-84"'); i3 = d.index('<rect x="-52"'); i4 = d.index('<rect x="34"')
    d = d[:i1] + f'<g class="{cls}_t">' + d[i1:i2] + '</g>' + f'<g class="{cls}_h">' + d[i2:i3] + '</g>' + f'<g class="{cls}_l1">' + d[i3:i4] + '</g>' + f'<g class="{cls}_l2">' + d[i4:d.rindex('</g>')] + '</g></g>'
    sx = -s if flip else s
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sx},{s})">{d}</g>'
def dgG(n, key, *args):
    return G(n, key, dogx(*args, cls=f's{n}_{key}'))
def dog_anim(n, key, a, d, mode='wag'):
    c = f's{n}_{key}'; i = f'#s{n}_{key}'; R = lambda per: max(1, int(d / per))
    js(f"tl.fromTo('.{c}_t',{{rotation:-12,transformOrigin:'0% 100%'}},{{rotation:20,transformOrigin:'0% 100%',duration:{.22 if mode in ('bark','wag','walk') else .5},yoyo:true,repeat:{R(.22)},ease:'sine.inOut'}},{a+.3:.2f});")
    if mode == 'howl':
        for k in range(R(2.2)):
            t = a + .5 + k * 2.2
            js(f"tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:24,transformOrigin:'100% 100%',duration:.7,ease:'power2.out'}},{t:.2f});tl.to('.{c}_h',{{rotation:20,transformOrigin:'100% 100%',duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'}},{t+.7:.2f});tl.to('.{c}_h',{{rotation:0,transformOrigin:'100% 100%',duration:.5,ease:'power2.in'}},{t+1.9:.2f});")
        js(f"tl.fromTo('{i}',{{scaleY:1,transformOrigin:'50% 100%'}},{{scaleY:1.03,transformOrigin:'50% 100%',duration:.6,yoyo:true,repeat:{R(.6)},ease:'sine.inOut'}},{a+.9:.2f});")
    elif mode == 'bark':
        js(f"tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:14,transformOrigin:'100% 100%',duration:.16,yoyo:true,repeat:{R(.32)},ease:'power1.out'}},{a+.4:.2f});")
        js(f"tl.fromTo('{i}',{{y:0}},{{y:-22,duration:.16,yoyo:true,repeat:{R(.32)},ease:'power1.out'}},{a+.9:.2f});")
    elif mode == 'sleep':
        js(f"tl.fromTo('{i}',{{scaleY:.99,transformOrigin:'50% 100%'}},{{scaleY:1.035,transformOrigin:'50% 100%',duration:1.4,yoyo:true,repeat:{R(1.4)},ease:'sine.inOut'}},{a+.6:.2f});tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:-6,transformOrigin:'100% 100%',duration:1.6,yoyo:true,repeat:{R(1.6)},ease:'sine.inOut'}},{a+.6:.2f});")
    elif mode == 'walk':
        js(f"tl.fromTo('.{c}_l1',{{rotation:-20,transformOrigin:'50% 0%'}},{{rotation:20,transformOrigin:'50% 0%',duration:.2,yoyo:true,repeat:{R(.2)},ease:'none'}},{a+.3:.2f});tl.fromTo('.{c}_l2',{{rotation:20,transformOrigin:'50% 0%'}},{{rotation:-20,transformOrigin:'50% 0%',duration:.2,yoyo:true,repeat:{R(.2)},ease:'none'}},{a+.3:.2f});tl.fromTo('{i}',{{y:0}},{{y:-8,duration:.2,yoyo:true,repeat:{R(.2)},ease:'sine.inOut'}},{a+.3:.2f});")
    elif mode == 'listen':
        for k in range(R(1.8)):
            t = a + .6 + k * 1.8
            js(f"tl.to('.{c}_h',{{rotation:-12,transformOrigin:'100% 100%',duration:.25,ease:'power2.out'}},{t:.2f});tl.to('.{c}_h',{{rotation:8,transformOrigin:'100% 100%',duration:.35,ease:'power2.inOut'}},{t+.5:.2f});tl.to('.{c}_h',{{rotation:0,transformOrigin:'100% 100%',duration:.3}},{t+1.1:.2f});")
def bob(n, key, a, d, amp=14, per=1.4):
    js(f"tl.fromTo('#s{n}_{key}',{{y:0}},{{y:{-amp},duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.6:.2f});")
def sway(n, key, a, d, ang=4, per=1.2, org='50% 100%'):
    js(f"tl.fromTo('#s{n}_{key}',{{rotation:{-ang},transformOrigin:'{org}'}},{{rotation:{ang},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.4:.2f});")
def den_pin(x, y, rot=0, cone=True):
    o = f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-14" y="-20" width="110" height="40" rx="10" fill="#4a4a54" stroke="#16161c" stroke-width="6"/><rect x="96" y="-30" width="30" height="60" rx="8" fill="#c8c8d0" stroke="#16161c" stroke-width="6"/>'
    if cone: o += '<polygon points="126,-26 520,-170 520,170 126,26" fill="#fff6b0" opacity=".35"/>'
    return o + '</g>'
def zzz(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" font-weight="900" fill="#cfe0ff" stroke="#16204a" stroke-width="5" paint-order="stroke"><text x="0" y="0" font-size="90">Z</text><text x="70" y="-70" font-size="70">z</text><text x="120" y="-130" font-size="52">z</text></g>'
def notes(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#ffd24a" stroke="#4a2a08" stroke-width="5"><ellipse cx="0" cy="0" rx="24" ry="18"/><path d="M22 0 V-90 q30 10 40 40" fill="none"/><ellipse cx="110" cy="-50" rx="24" ry="18"/><path d="M132 -50 V-140 q30 10 40 40" fill="none"/></g>'
def tai(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-30 80 Q-90 20 -70 -60 Q-40 -130 30 -110 Q100 -90 90 -20 Q84 30 40 40 Q10 50 20 90 Q10 130 -30 80Z" fill="#f6c8a0" stroke="#4a2a14" stroke-width="8" stroke-linejoin="round"/><path d="M-10 -40 Q10 -70 40 -50 Q50 -20 20 0" fill="none" stroke="#c8906a" stroke-width="7" stroke-linecap="round"/></g>'
def nguoila(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-80 -150 -30 -190 L30 -190 Q80 -150 70 0Z" fill="#0c0c14" stroke="#000" stroke-width="5"/><circle cx="0" cy="-240" r="50" fill="#0c0c14"/><path d="M-80 -260 H80 L60 -300 H-60Z" fill="#0c0c14"/><ellipse cx="-18" cy="-236" rx="7" ry="9" fill="#ffd24a"/><ellipse cx="18" cy="-236" rx="7" ry="9" fill="#ffd24a"/></g>'
def meo_den(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-40" rx="70" ry="40" fill="#0c0c14"/><circle cx="-60" cy="-70" r="32" fill="#0c0c14"/><path d="M-84 -94 l6 -30 l22 22Z M-48 -98 l12 -26 l12 30Z" fill="#0c0c14"/><circle cx="-70" cy="-72" r="6" fill="#ffd24a"/><circle cx="-50" cy="-72" r="6" fill="#ffd24a"/><path d="M60 -50 q50 -20 40 -80" stroke="#0c0c14" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
def then_cai(x, y, mode='shut'):
    dx = 0 if mode == 'shut' else -130
    return f'<g transform="translate({x},{y})"><rect x="{-170+dx}" y="-18" width="210" height="36" rx="12" fill="#6a6a74" stroke="#0a0a0e" stroke-width="6"/><rect x="-190" y="-34" width="40" height="68" rx="8" fill="#3a3a44" stroke="#0a0a0e" stroke-width="6"/><rect x="50" y="-34" width="40" height="68" rx="8" fill="#3a3a44" stroke="#0a0a0e" stroke-width="6"/></g>'
# ---------- đồ vật tập 23 ----------
def coinfall(n, key, x, y, k=6, spread=110):
    cs = ''.join(f'<g class="s{n}_{key}c"><g transform="translate({x + (i - (k - 1) / 2) * spread / max(1, k - 1) * 2:.0f},{y + (i % 3) * 18})">{xu(0, 0, .55)}</g></g>' for i in range(k))
    return G(n, key, cs)
def coin_anim(n, key, a, d, drop=330, per=1.3):
    js(f"tl.fromTo('.s{n}_{key}c',{{y:0,opacity:1}},{{y:{drop},opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.22,ease:'power1.in'}},{a + .3:.2f});")
def nha_ic(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170 0 L0 -150 L170 0Z" fill="#b8402a" stroke="#4a1208" stroke-width="9" stroke-linejoin="round"/>'
            '<rect x="-136" y="0" width="272" height="190" fill="#f6e6c0" stroke="#5a3a1a" stroke-width="9"/><rect x="-36" y="70" width="72" height="120" rx="8" fill="#7a4a24" stroke="#3a1c0a" stroke-width="7"/>'
            '<rect x="-112" y="34" width="56" height="56" fill="#9ad0f0" stroke="#5a3a1a" stroke-width="6"/><rect x="56" y="34" width="56" height="56" fill="#9ad0f0" stroke="#5a3a1a" stroke-width="6"/></g>')
def tuithung(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80 -40 Q-130 60 -90 140 Q0 175 90 140 Q130 60 80 -40Z" fill="#c8964a" stroke="#5a3a10" stroke-width="9"/>'
            '<path d="M-60 -40 Q0 -90 60 -40 Q0 -20 -60 -40Z" fill="#a8762a" stroke="#5a3a10" stroke-width="8"/><path d="M-30 -46 q30 -50 60 0" stroke="#5a3a10" stroke-width="8" fill="none"/>'
            '<ellipse cx="10" cy="130" rx="26" ry="18" fill="#2a1408"/></g>')
def ban_bat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-110 0 H110 M-80 0 L-96 150 M80 0 L96 150" stroke="#5a2e14" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="0" rx="130" ry="26" fill="#a8662a" stroke="#4a2008" stroke-width="8"/>'
            '<path d="M-62 -66 Q-60 -6 0 -2 Q60 -6 62 -66Z" fill="#f6f0e0" stroke="#5a3a1a" stroke-width="7"/><ellipse cx="0" cy="-66" rx="62" ry="14" fill="#e8b860" stroke="#5a3a1a" stroke-width="6"/></g>')
def sup_drops(n, key, x, y):
    return G(n, key, ''.join(f'<ellipse class="s{n}_{key}d" cx="{x + dx}" cy="{y}" rx="8" ry="12" fill="#e8b860" stroke="#5a3a1a" stroke-width="3"/>' for dx in (-60, 0, 60)))
def drops_anim(n, key, a, d, drop=60, per=.5):
    js(f"tl.fromTo('.s{n}_{key}d',{{y:0,opacity:1}},{{y:{drop},opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.12,ease:'power1.in'}},{a + .3:.2f});")
def thit(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46 -8 Q-50 -44 -6 -44 Q50 -46 52 -6 Q50 34 4 38 Q-44 36 -46 -8Z" fill="#c8643a" stroke="#5a2410" stroke-width="7"/>'
            '<path d="M-24 -20 q20 -14 40 0 M-18 6 q26 10 48 -6" stroke="#f4b890" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
def dua_pair(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-90 -8 L90 -2" stroke="#5a2e14" stroke-width="12" stroke-linecap="round"/><path d="M-90 12 L90 8" stroke="#7a3e1c" stroke-width="12" stroke-linecap="round"/></g>')
def giot(x, y, s=1.0):
    return f'<path d="M{x} {y-30*s} Q{x+24*s} {y} {x} {y+22*s} Q{x-24*s} {y} {x} {y-30*s}Z" fill="#9ad8ff" stroke="#2a6a9a" stroke-width="5"/>'
def sweat(n, key, x, y, k=3):
    return G(n, key, ''.join(f'<g class="s{n}_{key}d">{giot(x + (i - 1) * 46, y + (i % 2) * 24, 1.0)}</g>' for i in range(k)))
def rungline(x, y, s=1.0, flip=1):
    return f'<g transform="translate({x},{y}) scale({s*flip},{s})"><path d="M0 0 q-26 20 0 40 M16 -10 q-30 30 0 60 M34 -20 q-34 40 0 80" stroke="#ffd24a" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
def crack(x, y, s=1.0):
    return f'<path d="M{x} {y-70*s} L{x-14*s} {y-30*s} L{x+16*s} {y-6*s} L{x-12*s} {y+28*s} L{x+8*s} {y+60*s}" stroke="#2a1008" stroke-width="{9*s:.0f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
def shaky(n, key, a, d, amp=7, per=.07):
    js(f"tl.fromTo('#s{n}_{key}',{{x:-{amp}}},{{x:{amp},duration:{per},yoyo:true,repeat:{max(1, int(d / per))},ease:'none'}},{a:.2f});")

def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, txt(x, y, text, min(size, 52), '#fff3d6'))

def stool(x, s=1.0):
    y = 1040 - 54 * s
    return (f'<g><path d="M{x-70*s} {y+16*s} L{x-88*s} 1040 M{x+70*s} {y+16*s} L{x+88*s} 1040" stroke="#4a2410" stroke-width="{13*s:.0f}" stroke-linecap="round"/>'
            f'<rect x="{x-100*s}" y="{y}" width="{200*s}" height="{24*s}" rx="{10*s}" fill="#b8763a" stroke="#4a2410" stroke-width="{7*s:.0f}"/></g>')
# ---------- đồ vật tập 24 ----------
def binh_phong(x, y, s=1.0):
    p = ''.join(f'<rect x="{-165+i*110}" y="-285" width="100" height="240" rx="6" fill="#b8301a" stroke="#2a1008" stroke-width="6"/><circle cx="{-115+i*110}" cy="-165" r="30" fill="none" stroke="#ffd24a" stroke-width="7"/><circle cx="{-115+i*110}" cy="-165" r="12" fill="#ffd24a"/><path d="M{-150+i*110} -80 h70 M{-150+i*110} -250 h70" stroke="#ffd24a" stroke-width="5"/>' for i in range(3))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-180" y="-300" width="360" height="270" rx="10" fill="#6a3c1c" stroke="#2a1008" stroke-width="8"/>{p}'
            '<rect x="-150" y="-34" width="64" height="34" rx="8" fill="#6a3c1c" stroke="#2a1008" stroke-width="6"/><rect x="86" y="-34" width="64" height="34" rx="8" fill="#6a3c1c" stroke="#2a1008" stroke-width="6"/></g>')
def windlines(n, key, x, y, w=1.0):
    return G(n, key, ''.join(f'<path class="s{n}_{key}w" d="M{x} {y+i*54} q40 -26 80 0 t80 0 t80 0 t80 0" stroke="#5a9ac8" stroke-width="10" fill="none" stroke-linecap="round" transform="scale({w},1)"/>' for i in range(4)))
def wind_anim(n, key, a, d, dx=-420, per=1.0):
    js(f"tl.fromTo('.s{n}_{key}w',{{x:0,opacity:1}},{{x:{dx},opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.14,ease:'power1.in'}},{a + .2:.2f});")
def paper(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-38" y="-48" width="76" height="96" rx="5" fill="#ffffff" stroke="#6a5a3a" stroke-width="5"/><path d="M-22 -22 h44 M-22 0 h44 M-22 22 h28" stroke="#8a7a5a" stroke-width="5"/></g>'
def papers_fly(n, key, x, y, k=5):
    return G(n, key, ''.join(f'<g class="s{n}_{key}p">{paper(x + i * 26, y - i * 14, .9, i * 17 - 30)}</g>' for i in range(k)))
def papers_anim(n, key, a, d, dx=-520, per=1.5):
    js(f"tl.fromTo('.s{n}_{key}p',{{x:0,y:0,rotation:0,opacity:1}},{{x:{dx},y:-120,rotation:260,opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.2,ease:'power1.in',svgOrigin:'300 700'}},{a + .3:.2f});")
def chau_cay(x, y, s=1.0):
    lv = ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="26" ry="60" transform="rotate({r} {dx} {dy})" fill="#3a9a4a" stroke="#1a5a2a" stroke-width="5"/>' for dx, dy, r in ((-40, -150, -30), (0, -190, 0), (40, -150, 30), (-70, -110, -55), (70, -110, 55)))
    return (f'<g transform="translate({x},{y}) scale({s})">{lv}<path d="M-60 -70 H60 L46 0 H-46Z" fill="#c8643a" stroke="#5a2410" stroke-width="7" stroke-linejoin="round"/><rect x="-66" y="-86" width="132" height="22" rx="8" fill="#d8784a" stroke="#5a2410" stroke-width="6"/></g>')
def tu_trang_tri(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-300" width="220" height="300" rx="8" fill="#8a5a3a" stroke="#3a2010" stroke-width="8"/><path d="M0 -300 V0 M-110 -150 H110" stroke="#3a2010" stroke-width="6"/><circle cx="-16" cy="-150" r="7" fill="#ffd24a"/><circle cx="16" cy="-150" r="7" fill="#ffd24a"/>'
            '<path d="M-24 -300 q-10 -50 24 -60 q34 10 24 60Z" fill="#4a7ab0" stroke="#1a2a4a" stroke-width="6"/><path d="M0 -360 q-30 -60 -10 -100 M0 -360 q30 -50 20 -90" stroke="#3a7a3a" stroke-width="7" fill="none"/><circle cx="-10" cy="-460" r="16" fill="#ff7a9a"/><circle cx="20" cy="-450" r="16" fill="#ffd24a"/></g>')
def tuong_thap(x, y, s=1.0, w=360):
    bricks = ''.join(f'<path d="M{-w/2} {-110+j*36} H{w/2}" stroke="#7a3a22" stroke-width="3"/>' for j in range(1, 3)) + ''.join(f'<path d="M{-w/2+k*60+(30 if j % 2 else 0)} {-110+j*36} v36" stroke="#7a3a22" stroke-width="3"/>' for j in range(3) for k in range(1, int(w / 60)))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="-110" width="{w}" height="110" fill="#c8643a" stroke="#4a1e10" stroke-width="7"/>{bricks}<rect x="{-w/2-8}" y="-126" width="{w+16}" height="20" rx="6" fill="#8a4a2a" stroke="#4a1e10" stroke-width="6"/></g>')
def tam_che(x, y, s=1.0):
    sl = ''.join(f'<rect x="{-90+i*38}" y="-340" width="26" height="340" rx="5" fill="#b8825a" stroke="#4a2c10" stroke-width="4"/>' for i in range(5))
    return f'<g transform="translate({x},{y}) scale({s})">{sl}<rect x="-100" y="-350" width="200" height="16" rx="6" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="-100" y="-12" width="200" height="16" rx="6" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/></g>'
def eye_ic(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q0 -70 70 0 Q0 70 -70 0Z" fill="#ffffff" stroke="#2a1008" stroke-width="7"/><circle r="26" fill="#3a2a22"/><circle cx="-8" cy="-8" r="8" fill="#ffffff"/></g>'
def stairs(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-160 0 V-60 H-100 V-120 H-40 V-180 H20 V-240 H80 V-300 H160 V0Z" fill="#b88a5a" stroke="#4a2c10" stroke-width="7" stroke-linejoin="round"/><path d="M-160 -60 L160 -320" stroke="#6a3c1c" stroke-width="9"/></g>'
def khi_arrow(x, y, length=360, col='#e03a2a', sw=22):
    return f'<path d="M{x} {y} H{x+length-30}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" fill="none"/><path d="M{x+length-50} {y-36} L{x+length} {y} L{x+length-50} {y+36}Z" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
def khi_curve(x, y, col='#3a9ad8'):
    return f'<path d="M{x} {y} q110 -130 230 -10 t160 40" stroke="{col}" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M{x+356} {y+4} l-44 -26 M{x+356} {y+4} l-48 28" stroke="{col}" stroke-width="18" stroke-linecap="round"/>'
def desk(x, y, s=1.0, papers=True):
    p = paper(-80, -112, .8, -6) + paper(-30, -116, .8, 4) + paper(30, -112, .8, -3) if papers else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-190" y="-84" width="380" height="26" rx="8" fill="#9a6a3a" stroke="#4a2c10" stroke-width="7"/><rect x="-170" y="-58" width="30" height="58" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="140" y="-58" width="30" height="58" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/>'
            f'<rect x="-120" y="-58" width="150" height="46" rx="6" fill="#b8825a" stroke="#4a2c10" stroke-width="5"/>{p}<path d="M120 -84 V-160 L90 -190" stroke="#3a3a4a" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M70 -200 h50 l22 40 h-60Z" fill="#ffd24a" stroke="#6a4a0a" stroke-width="6"/></g>')
def dust(n, key, x, y, k=8):
    return G(n, key, ''.join(f'<circle class="s{n}_{key}b" cx="{x + (i * 37) % 220}" cy="{y + (i * 53) % 120}" r="{4 + i % 3}" fill="#b89a6a" opacity=".8"/>' for i in range(k)))
def dust_anim(n, key, a, d, per=1.4):
    js(f"tl.fromTo('.s{n}_{key}b',{{y:0,x:0,opacity:.9}},{{y:90,x:-60,opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.15,ease:'power1.in'}},{a + .2:.2f});")
def door_ic(x, y, s=1.0, col='#6a3c1c'):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-200" width="120" height="200" rx="8" fill="{col}" stroke="#2a1408" stroke-width="8"/><circle cx="36" cy="-96" r="9" fill="#ffd24a"/><path d="M0 -200 V0" stroke="#2a1408" stroke-width="5"/></g>'
def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, txt(x, y, text, min(size, 52), '#fff3d6'))
def shaky(n, key, a, d, amp=7, per=.07):
    js(f"tl.fromTo('#s{n}_{key}',{{x:-{amp}}},{{x:{amp},duration:{per},yoyo:true,repeat:{max(1, int(d / per))},ease:'none'}},{a:.2f});")

def bua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-8" y="-10" width="16" height="130" rx="6" fill="#8a5a2a" stroke="#3a2010" stroke-width="5"/><rect x="-50" y="-44" width="100" height="44" rx="8" fill="#6a6a78" stroke="#2a2a38" stroke-width="6"/></g>'
def xe(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="-110" cy="-50" r="50" fill="#2a2a32" stroke="#0a0a10" stroke-width="6"/><circle cx="110" cy="-50" r="50" fill="#2a2a32" stroke="#0a0a10" stroke-width="6"/><circle cx="-110" cy="-50" r="20" fill="#aab"/><circle cx="110" cy="-50" r="20" fill="#aab"/>'
            '<path d="M-110 -50 L-40 -140 H60 L110 -50" fill="none" stroke="#c8301a" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/><rect x="-60" y="-160" width="110" height="26" rx="12" fill="#3a2a22"/><path d="M80 -140 L96 -200 h40" stroke="#444" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
# ---------- đồ vật tập 25 ----------
def tho(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="10" cy="-50" rx="62" ry="46" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/><circle cx="-48" cy="-84" r="36" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/>'
            '<ellipse cx="-58" cy="-150" rx="12" ry="42" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/><ellipse cx="-30" cy="-150" rx="12" ry="42" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/><circle cx="-60" cy="-90" r="5" fill="#2a1a1a"/><circle cx="-62" cy="-78" r="6" fill="#ff8a9a"/><circle cx="72" cy="-56" r="14" fill="#ffffff" stroke="#6a5a4a" stroke-width="5"/></g>')
def meo(x, y, s=1.0, col='#e89a3a'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="10" cy="-50" rx="66" ry="42" fill="{col}" stroke="#6a3a10" stroke-width="6"/><circle cx="-50" cy="-84" r="38" fill="{col}" stroke="#6a3a10" stroke-width="6"/>'
            f'<path d="M-82 -108 l4 -40 l30 28Z M-46 -122 l24 -34 l14 44Z" fill="{col}" stroke="#6a3a10" stroke-width="6" stroke-linejoin="round"/><circle cx="-64" cy="-88" r="6" fill="#2a1a1a"/><circle cx="-40" cy="-88" r="6" fill="#2a1a1a"/><path d="M-60 -70 q8 8 16 0" stroke="#6a3a10" stroke-width="4" fill="none"/>'
            f'<path d="M-100 -76 h30 M-100 -66 h28 M-14 -76 h30" stroke="#6a3a10" stroke-width="3"/><path d="M72 -56 q56 -10 40 -90" class="tail" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-20 -100 v-26 M0 -92 v-28 M20 -80 v-26" stroke="#b86a1a" stroke-width="7" opacity=".7"/></g>')
def trau(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-90" rx="100" ry="60" fill="#5a5a66" stroke="#222230" stroke-width="7"/><rect x="-70" y="-50" width="22" height="50" rx="6" fill="#4a4a56" stroke="#222230" stroke-width="5"/><rect x="40" y="-50" width="22" height="50" rx="6" fill="#4a4a56" stroke="#222230" stroke-width="5"/>'
            '<ellipse cx="-100" cy="-110" rx="46" ry="38" fill="#6a6a76" stroke="#222230" stroke-width="7"/><path d="M-130 -136 q-50 -30 -20 -70 M-70 -140 q40 -40 10 -66" stroke="#e8dcc0" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-112" cy="-116" r="6" fill="#ffffff"/><circle cx="-124" cy="-96" r="5" fill="#222230"/><path d="M100 -100 q40 20 24 70" class="tail" stroke="#4a4a56" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
def chuot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-26" rx="40" ry="24" fill="#9a9aa6" stroke="#3a3a46" stroke-width="5"/><circle cx="-38" cy="-30" r="20" fill="#9a9aa6" stroke="#3a3a46" stroke-width="5"/><circle cx="-34" cy="-52" r="12" fill="#ffb0b8" stroke="#3a3a46" stroke-width="4"/><circle cx="-46" cy="-34" r="4" fill="#111"/>'
            '<path d="M40 -26 q40 10 50 -20" stroke="#ff9aa8" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
def bo_lua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<path d="M{dx} 0 q{q} -80 {q*2} -150" stroke="#d8a020" stroke-width="9" fill="none" stroke-linecap="round"/><ellipse cx="{dx+q*2}" cy="-158" rx="9" ry="22" fill="#e8b830" transform="rotate({q} {dx+q*2} -158)"/>' for dx, q in ((-30, -20), (-14, -8), (0, 0), (14, 8), (30, 20))) + '<path d="M-40 -50 H40" stroke="#8a5a2a" stroke-width="10" stroke-linecap="round"/></g>'
def tranh(x, y, s=1.0, kind='tho', w=420, h=520):
    inner = {'tho': tho(0, 110, 1.3), 'meo': meo(0, 110, 1.3) + bo_lua(120, 150, .7), 'trau': trau(0, 140, 1.3)}.get(kind, '')
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="#fffaf0" stroke="#6a4a2a" stroke-width="12"/><rect x="{-w/2+24}" y="{-h/2+24}" width="{w-48}" height="{h-48}" fill="#f8e8c8" stroke="#c8a070" stroke-width="4"/>'
            f'<g transform="translate(0,-10)">{inner}</g></g>')
def dau_do(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-80 -60 L80 60 M80 -60 L-80 60" stroke="#e03a2a" stroke-width="26" stroke-linecap="round"/><circle r="100" fill="none" stroke="#e03a2a" stroke-width="16"/></g>'
def ngoi_sao(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -80 L24 -26 L82 -22 L38 18 L52 76 L0 44 L-52 76 L-38 18 L-82 -22 L-24 -26Z" fill="#ffd24a" stroke="#b8860a" stroke-width="8" stroke-linejoin="round"/></g>'
def vong12(x, y, s=1.0, hi=(3, 1)):
    d = ''
    import math
    for i in range(12):
        a = math.radians(i * 30 - 90)
        cx, cy = 190 * math.cos(a), 190 * math.sin(a)
        col = '#e03a2a' if i in hi else '#ffd24a'
        d += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="34" fill="{col}" stroke="#6a3a0a" stroke-width="6"/>'
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="190" fill="none" stroke="#6a3a0a" stroke-width="8" opacity=".6"/><g class="vg">{d}</g></g>'
def dong_ho(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="90" fill="#fffaf0" stroke="#6a3a0a" stroke-width="10"/><path d="M0 0 V-60" stroke="#222" stroke-width="9" stroke-linecap="round"/><path d="M0 0 L40 20" stroke="#222" stroke-width="9" stroke-linecap="round"/></g>'
def tail_anim(n, key, a, d, per=.5):
    js(f"tl.fromTo('#s{n}_{key} .tail',{{rotation:-14,transformOrigin:'0% 100%'}},{{rotation:14,transformOrigin:'0% 100%',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a:.2f});")
def spin(n, key, a, d, deg=40):
    js(f"tl.fromTo('#s{n}_{key} .vg',{{rotation:0,svgOrigin:'0 0'}},{{rotation:{deg},svgOrigin:'0 0',duration:{d},ease:'none'}},{a:.2f});")
# ---------- đồ vật tập 26 ----------
def ro_trung(x, y, s=1.0):
    eggs = ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="20" ry="26" fill="#fff6e4" stroke="#8a7a5a" stroke-width="4"/>' for dx, dy in ((-50, -36), (-8, -44), (36, -36), (-28, -70), (16, -78)))
    return f'<g transform="translate({x},{y}) scale({s})">{eggs}<path d="M-90 -30 Q0 40 90 -30 L70 -60 H-70Z" fill="#c8964a" stroke="#6a4a1a" stroke-width="6"/><path d="M-80 -40 H80 M-70 -56 H70" stroke="#8a6a2a" stroke-width="4"/><path d="M-90 -30 Q0 -130 90 -30" fill="none" stroke="#8a6a2a" stroke-width="7"/></g>'
def trung_bay(n, key, x, y, k=5):
    return G(n, key, ''.join(f'<g class="s{n}_{key}e"><ellipse cx="{x + (i - 2) * 40}" cy="{y - (i % 3) * 20}" rx="20" ry="26" fill="#fff6e4" stroke="#8a7a5a" stroke-width="4"/></g>' for i in range(k)))
def trung_anim(n, key, a, d):
    js(f"tl.fromTo('.s{n}_{key}e',{{x:0,y:0,rotation:0}},{{x:(i,el)=>(i-2)*110,y:(i,el)=>140+(i%2)*60,rotation:(i)=>i*50-100,duration:.9,stagger:.05,ease:'power2.in'}},{a:.2f});")
def trung_vo(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<path d="M{dx} 0 q-20 -26 0 -40 q20 -6 34 14 q10 20 -14 28 q-12 -8 -20 -2Z" fill="#ffe9a0" stroke="#8a7a5a" stroke-width="4"/><circle cx="{dx+10}" cy="-14" r="9" fill="#ffb020"/>' for dx in (-110, -20, 70)) + '</g>'
def ghe_nho(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-64" y="-84" width="128" height="22" rx="8" fill="#b8825a" stroke="#4a2c10" stroke-width="6"/><path d="M-50 -62 L-60 0 M50 -62 L60 0 M-24 -62 V0 M24 -62 V0" stroke="#7a4a24" stroke-width="10" stroke-linecap="round"/></g>'
def chieu(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-150 0 L-110 -60 H110 L150 0Z" fill="#d8b858" stroke="#7a5a1a" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<path d="M{-120+i*40} -58 L{-140+i*47} -2" stroke="#a88a2a" stroke-width="4"/>' for i in range(6)) + '</g>'
def choi(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -240 V-60" stroke="#8a5a2a" stroke-width="12" stroke-linecap="round"/><path d="M-36 -60 L36 -60 L56 0 H-56Z" fill="#c8a040" stroke="#6a4a1a" stroke-width="6" stroke-linejoin="round"/></g>'
def nguong(x, y, s=1.0, col='#6a3c1c'):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-300" width="240" height="300" rx="10" fill="{col}" stroke="#2a1408" stroke-width="9"/><path d="M0 -300 V0" stroke="#2a1408" stroke-width="6"/><circle cx="-26" cy="-150" r="9" fill="#ffd24a"/><circle cx="26" cy="-150" r="9" fill="#ffd24a"/><rect x="-140" y="-30" width="280" height="34" rx="6" fill="#9a8a6a" stroke="#4a3a22" stroke-width="7"/></g>'
# ---------- đồ vật tập 27 ----------
def keo(x, y, s=1.0, rot=0, open_=True):
    a = 18 if open_ else 2
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><g transform="rotate({-a})"><path d="M0 0 L150 -10 L0 -24Z" fill="#c8ccd8" stroke="#3a3a4a" stroke-width="5" stroke-linejoin="round"/><ellipse cx="-34" cy="12" rx="26" ry="20" fill="none" stroke="#c8301a" stroke-width="11"/></g>'
            f'<g transform="rotate({a})"><path d="M0 0 L150 10 L0 24Z" fill="#dfe2ec" stroke="#3a3a4a" stroke-width="5" stroke-linejoin="round"/><ellipse cx="-34" cy="-12" rx="26" ry="20" fill="none" stroke="#c8301a" stroke-width="11"/></g><circle r="9" fill="#444"/></g>')
def ao_khau(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-80 -60 L-40 -90 H40 L80 -60 L110 -10 L70 10 L60 -20 V60 H-60 V-20 L-70 10 L-110 -10Z" fill="#e0485a" stroke="#6a1a2a" stroke-width="6" stroke-linejoin="round"/><path d="M-30 -20 H30 M-30 10 H30" stroke="#ffd2d8" stroke-width="5" stroke-dasharray="10 8"/></g>'
def ban_go(x, y, s=1.0, w=360):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="-150" width="{w}" height="26" rx="8" fill="#9a6a3a" stroke="#4a2c10" stroke-width="7"/><rect x="{-w/2+20}" y="-124" width="26" height="124" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="{w/2-46}" y="-124" width="26" height="124" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/></g>'
def ro_khau(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-100 -20 Q0 50 100 -20 L80 -70 H-80Z" fill="#c8964a" stroke="#6a4a1a" stroke-width="6"/><path d="M-90 -36 H90 M-82 -54 H82" stroke="#8a6a2a" stroke-width="4"/>'
            '<circle cx="-34" cy="-84" r="20" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="5"/><circle cx="14" cy="-88" r="20" fill="#e8c848" stroke="#7a6a10" stroke-width="5"/><circle cx="56" cy="-80" r="18" fill="#d8506a" stroke="#6a1a2a" stroke-width="5"/><path d="M80 -70 L110 -130" stroke="#aaa" stroke-width="5"/></g>')
def tia_set(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220 0 H-30" stroke="#3a6ad8" stroke-width="18" stroke-linecap="round"/><path d="M-50 -34 L0 0 L-50 34Z" fill="#3a6ad8"/><path d="M220 0 H30" stroke="#e03a2a" stroke-width="18" stroke-linecap="round"/><path d="M50 -34 L0 0 L50 34Z" fill="#e03a2a"/>'
            '<path d="M-10 -90 L24 -20 L-14 -12 L16 80" stroke="#ffd24a" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')
def hop_qua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-110" width="180" height="110" rx="8" fill="#e0485a" stroke="#6a1a2a" stroke-width="7"/><rect x="-100" y="-140" width="200" height="40" rx="8" fill="#c8301a" stroke="#6a1a2a" stroke-width="7"/><path d="M0 -140 V0" stroke="#ffd24a" stroke-width="16"/><path d="M0 -140 q-50 -50 -40 -10 M0 -140 q50 -50 40 -10" fill="none" stroke="#ffd24a" stroke-width="10" stroke-linecap="round"/></g>'
def tay_cua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="40" fill="#f2c8a0" stroke="#8a5a3a" stroke-width="6"/><path d="M-20 -10 L26 20" stroke="#e03a2a" stroke-width="9" stroke-linecap="round"/><path d="M30 -30 l24 -26 M44 -12 l34 -6" stroke="#e03a2a" stroke-width="8" stroke-linecap="round"/></g>'
def tra_ban(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-170" width="520" height="26" rx="10" fill="#9a6a3a" stroke="#4a2c10" stroke-width="7"/><rect x="-230" y="-144" width="26" height="144" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="204" y="-144" width="26" height="144" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/>'
            '<path d="M-60 -170 q0 -50 40 -50 h30 q40 0 40 50Z" fill="#f2f2f2" stroke="#6a6a7a" stroke-width="5"/><path d="M60 -200 q30 -10 30 20" fill="none" stroke="#6a6a7a" stroke-width="6"/>'
            '<ellipse cx="-150" cy="-176" rx="26" ry="10" fill="#f2f2f2" stroke="#6a6a7a" stroke-width="4"/><ellipse cx="160" cy="-176" rx="26" ry="10" fill="#f2f2f2" stroke="#6a6a7a" stroke-width="4"/></g>')
def giay_tuoi(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-160" width="240" height="320" rx="8" fill="#fff6dc" stroke="#8a5a24" stroke-width="7"/>'
            '<rect x="-140" y="-176" width="30" height="352" rx="10" fill="#c8301a" stroke="#6a1008" stroke-width="5"/><rect x="110" y="-176" width="30" height="352" rx="10" fill="#c8301a" stroke="#6a1008" stroke-width="5"/>'
            '<text x="0" y="-90" text-anchor="middle" font-size="46" font-weight="900" fill="#c8301a" font-family="Be Vietnam Pro, sans-serif">TUỔI</text>'
            '<path d="M-70 -50 H70 M-70 0 H70 M-70 50 H70 M-70 100 H30" stroke="#8a5a24" stroke-width="7" stroke-linecap="round" opacity=".7"/></g>')
def vong_giap(x, y, s=1.0):
    names = ['Tý','Sửu','Dần','Mão','Thìn','Tỵ','Ngọ','Mùi','Thân','Dậu','Tuất','Hợi']
    import math
    o = f'<g transform="translate({x},{y}) scale({s})"><circle r="250" fill="#fff6dc" stroke="#8a5a24" stroke-width="10"/><circle r="130" fill="#f2d890" stroke="#8a5a24" stroke-width="7"/>'
    for i, nm in enumerate(names):
        a = math.radians(i * 30 - 90)
        o += f'<text x="{192*math.cos(a):.0f}" y="{192*math.sin(a)+12:.0f}" text-anchor="middle" font-size="34" font-weight="900" fill="#8a2a1a" font-family="Be Vietnam Pro, sans-serif">{nm}</text>'
        o += f'<path d="M{135*math.cos(a+.26):.0f} {135*math.sin(a+.26):.0f} L{250*math.cos(a+.26):.0f} {250*math.sin(a+.26):.0f}" stroke="#8a5a24" stroke-width="4" opacity=".6"/>'
    return o + '<circle r="26" fill="#c8301a"/></g>'
def lich_to(x, y, s=1.0, hl=(2, 3)):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-220" width="400" height="440" rx="14" fill="#fffaf0" stroke="#8a5a24" stroke-width="8"/><rect x="-200" y="-220" width="400" height="70" rx="14" fill="#c8301a" stroke="#6a1008" stroke-width="6"/>'
    for r_ in range(4):
        for c_ in range(5):
            cx, cy = -140 + c_ * 70, -90 + r_ * 80
            on = (r_, c_) == tuple(hl)
            o += f'<circle cx="{cx}" cy="{cy}" r="28" fill="{"#ffd24a" if on else "none"}" stroke="{"#c8301a" if on else "#bba070"}" stroke-width="{7 if on else 3}"/><text x="{cx}" y="{cy+11}" text-anchor="middle" font-size="30" font-weight="800" fill="#6a4a2a" font-family="Be Vietnam Pro, sans-serif">{r_*5+c_+1}</text>'
    return o + '</g>'
def bong_noi(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-50" width="180" height="100" rx="40" fill="#fff6dc" stroke="#6a4a2a" stroke-width="7"/><path d="M-30 50 l-20 40 l60 -40Z" fill="#fff6dc" stroke="#6a4a2a" stroke-width="7" stroke-linejoin="round"/><circle cx="-40" cy="0" r="9" fill="#6a4a2a"/><circle cx="0" cy="0" r="9" fill="#6a4a2a"/><circle cx="40" cy="0" r="9" fill="#6a4a2a"/></g>'
SKIN = '#f6cfa6'
def phan(x, y, w=640):
    return (f'<g transform="translate({x},{y})"><rect x="{-w/2}" y="-110" width="{w}" height="30" rx="8" fill="#a8743c" stroke="#4a2c10" stroke-width="7"/><rect x="{-w/2+20}" y="-80" width="26" height="80" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="{w/2-46}" y="-80" width="26" height="80" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/>'
            f'<rect x="{-w/2+6}" y="-128" width="{w-12}" height="20" rx="8" fill="#e8d08a" stroke="#8a6a24" stroke-width="5"/></g>')
def be_nam(x, y, s=1.0, bad=False):
    """Bé nằm ngửa trên phản, đầu bên trái, chân bên phải (hướng cửa). y = mặt phản."""
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="-250" cy="-148" rx="78" ry="30" fill="#fff3d6" stroke="#8a6a3a" stroke-width="5"/>'
            f'<circle cx="-246" cy="-190" r="52" fill="{SKIN}" stroke="#5a3a1c" stroke-width="6"/><path d="M-298 -196 Q-290 -250 -246 -246 Q-200 -250 -194 -196 Q-220 -222 -246 -214 Q-276 -222 -298 -196Z" fill="#2a1a10"/>'
            + ('<path d="M-272 -192 l16 8 M-236 -184 l16 -8" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>' if bad else '<path d="M-272 -190 q10 10 20 0 M-240 -190 q10 10 20 0" fill="none" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>')
            + '<ellipse cx="-266" cy="-172" rx="9" ry="6" fill="#ff9a8a" opacity=".7"/><ellipse cx="-222" cy="-172" rx="9" ry="6" fill="#ff9a8a" opacity=".7"/>'
            '<path d="M-246 -166 q6 5 12 0" fill="none" stroke="#7a3a2a" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M-190 -140 Q-190 -200 -120 -200 L150 -190 Q200 -190 200 -140 L200 -128 L-190 -128Z" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="6" stroke-linejoin="round"/><path d="M-100 -192 q8 30 0 62 M0 -194 q8 30 0 66 M100 -192 q8 30 0 64" stroke="#9ac4f4" stroke-width="5" fill="none"/>'
            f'<g transform="translate(222,-188) rotate(-12)"><ellipse rx="26" ry="46" fill="{SKIN}" stroke="#5a3a1c" stroke-width="6"/>' + ''.join(f'<circle cx="{dx}" cy="{-44-dy}" r="8" fill="{SKIN}" stroke="#5a3a1c" stroke-width="4"/>' for dx, dy in ((-16, 0), (-6, 6), (6, 6), (16, 0))) + '</g>'
            f'<g transform="translate(262,-168) rotate(8)"><ellipse rx="24" ry="42" fill="{SKIN}" stroke="#5a3a1c" stroke-width="6"/>' + ''.join(f'<circle cx="{dx}" cy="{-40-dy}" r="8" fill="{SKIN}" stroke="#5a3a1c" stroke-width="4"/>' for dx, dy in ((-14, 0), (-5, 6), (6, 6), (15, 0))) + '</g></g>')
def zzz(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><text x="0" y="0" font-size="70" font-weight="900" fill="#6a8ad8" stroke="#1a2a6a" stroke-width="3" font-family="Be Vietnam Pro, sans-serif">Z</text><text x="50" y="-60" font-size="54" font-weight="900" fill="#6a8ad8" stroke="#1a2a6a" stroke-width="3" font-family="Be Vietnam Pro, sans-serif">z</text><text x="90" y="-110" font-size="40" font-weight="900" fill="#6a8ad8" stroke="#1a2a6a" stroke-width="3" font-family="Be Vietnam Pro, sans-serif">z</text></g>'
def chan(x, y, s=1.0, cold=False):
    c = '#bcd8f4' if cold else SKIN; st = '#2a4a7a' if cold else '#5a3a1c'
    o = f'<g transform="translate({x},{y}) scale({s})">'
    for dx in (-90, 90):
        o += f'<ellipse cx="{dx}" cy="0" rx="62" ry="110" fill="{c}" stroke="{st}" stroke-width="7"/>' + ''.join(f'<circle cx="{dx+k}" cy="{-118-abs(k)*.18+ (0 if abs(k)<40 else 12)}" r="{17-abs(k)*.08:.0f}" fill="{c}" stroke="{st}" stroke-width="5"/>' for k in (-40, -20, 0, 20, 40))
    if cold: o += ''.join(f'<path d="M{x0} {y0} l14 -20 M{x0+8} {y0-10} l-14 -4" stroke="#4a9ae8" stroke-width="6" stroke-linecap="round"/>' for x0, y0 in ((-150, -150), (150, -150), (-20, -200), (30, -190)))
    return o + '</g>'
def cua_la(x, y, s=1.0, ang=0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -790 L-120 -770 L-120 -20 L0 0Z" fill="#8a5a30" stroke="#3a1c08" stroke-width="8" stroke-linejoin="round"/><circle cx="-100" cy="-400" r="12" fill="#e0b848"/></g>'
def noi_canh(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-92 -70 -60 -110 L60 -110 Q92 -70 70 0Z" fill="#b87a4a" stroke="#4a2a14" stroke-width="7"/><path d="M-62 -110 H62" stroke="#4a2a14" stroke-width="7"/><path d="M-78 -92 q-40 6 -34 40 M78 -92 q40 6 34 40" fill="none" stroke="#4a2a14" stroke-width="8" stroke-linecap="round"/>'
            '<g class="steam"><path d="M-30 -126 q-22 -40 4 -76 M10 -126 q-22 -50 6 -100 M48 -126 q-18 -34 4 -62" stroke="#fff" stroke-width="10" fill="none" opacity=".8" stroke-linecap="round"/></g></g>')
def ac_mong(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130 0 Q-170 -10 -150 -50 Q-170 -100 -110 -100 Q-90 -150 -30 -120 Q30 -160 70 -110 Q140 -120 140 -60 Q180 -40 140 0Z" fill="#4a4a6a" stroke="#1a1a2a" stroke-width="7"/>'
            '<path d="M-60 -70 l30 12 M20 -60 l30 -12" stroke="#ff6a5a" stroke-width="8" stroke-linecap="round"/><circle cx="-40" cy="-40" r="9" fill="#ff6a5a"/><circle cx="40" cy="-40" r="9" fill="#ff6a5a"/><path d="M-30 -10 q30 -22 60 0" fill="none" stroke="#ff6a5a" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M40 10 L10 70 L40 60 L16 130" stroke="#ffd24a" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')
def nha_nho(x, y, s=1.0, col='#f2e2c4'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-110 -120 L0 -220 L110 -120Z" fill="#c0503a" stroke="#5a1a10" stroke-width="7" stroke-linejoin="round"/><rect x="-90" y="-120" width="180" height="120" fill="{col}" stroke="#5a3a1a" stroke-width="7"/><rect x="-24" y="-90" width="48" height="90" rx="4" fill="#8a5a34" stroke="#3a1c08" stroke-width="5"/></g>'
def quat(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 L-70 -120 Q0 -170 70 -120Z" fill="#f0d070" stroke="#8a6a14" stroke-width="6"/><path d="M0 0 L-30 -140 M0 0 L30 -140" stroke="#8a6a14" stroke-width="4"/><rect x="-6" y="0" width="12" height="60" rx="5" fill="#8a5a2a"/></g>'
def rem_cua(x, y, s=1.0, w=1.0):
    return f'<g transform="translate({x},{y}) scale({w*s},{s})"><path d="M-60 -330 q40 160 20 360 h120 q-20 -200 20 -360Z" fill="#e0707a" stroke="#7a2a34" stroke-width="6"/><path d="M-10 -320 V20 M40 -320 V20" stroke="#b04a54" stroke-width="4" opacity=".7"/></g>'
def gio(n, key, x, y, col='#9ad0ff', k=3):
    ps = ''.join(f'<path d="M0 {i*46} q60 -26 120 0 t120 0 t120 0" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>' for i in range(k))
    return G(n, key, f'<g transform="translate({x},{y})">{ps}</g>')
def gio_go(n, key, a, d, dx=-260):
    js(f"tl.fromTo('#s{n}_{key}',{{x:{-dx*.3},opacity:0}},{{x:{dx*.0},opacity:1,duration:.5,ease:'sine.out'}},{a:.2f});tl.to('#s{n}_{key}',{{x:{dx},duration:{max(d,1):.2f},ease:'none'}},{a+.4:.2f});")
# ---------- cảnh tập 29 (chip 27): nằm chân ra cửa, dựng kiểu sinh động ----------
def _fin(n, a, d, m=None): cam(n, a, d, m or ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _p(n, key, a, t, dy=30, dur=.4): pop(n, key, a + t, dur, dy)
def _beat(n, key, a, d, lo=.92, hi=1.1, per=.7, org='50% 50%'):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.4:.2f});")
def _mv(n, key, a, t, x=0, y=0, dur=1.0, rot=0, ease='power1.inOut'):
    js(f"tl.to('#s{n}_{key}',{{x:{x},y:{y},rotation:{rot},duration:{dur},ease:'{ease}'}},{a+t:.2f});")
def _flip(n, key, a, t, cx, cy, dur=.9):
    js(f"tl.to('#s{n}_{key}',{{scaleX:-1,svgOrigin:'{cx} {cy}',duration:.3,ease:'power2.out'}},{a+t:.2f});tl.to('#s{n}_{key}',{{y:-46,duration:.15,ease:'power2.out'}},{a+t:.2f});tl.to('#s{n}_{key}',{{y:0,duration:.25,ease:'bounce.out'}},{a+t+.15:.2f});")
def _rot(n, key, a, t, deg, cx, cy, dur=.8):
    js(f"tl.to('#s{n}_{key}',{{rotation:{deg},svgOrigin:'{cx} {cy}',duration:{dur},ease:'power2.inOut'}},{a+t:.2f});")
def WK(n, key, inner): return G(n, key, G(n, key + 'b', inner))
def _walk(n, key, a, t, dx, dur):
    _mv(n, key, a, t, dx, 0, dur, 0, 'power1.inOut')
    js(f"tl.to('#s{n}_{key}b',{{y:-16,rotation:2,svgOrigin:'540 1000',duration:.22,yoyo:true,repeat:{max(1,int(dur/.22))},ease:'sine.inOut'}},{a+t:.2f});")
ZOOM_ON = True
ZS = 1.1
def _ty(y): return round(1040 + (y - 1500) / ZS) if ZOOM_ON else y
def _tt(n, text, col='#ffd24a', size=64): return title(n, text, col, _ty(300), round(size / ZS) if ZOOM_ON else size)
Y = 1040

def _monster(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-150 0 Q-170 -200 -60 -260 Q0 -300 60 -260 Q170 -200 150 0 Q100 -40 60 0 Q0 -50 -60 0 Q-100 -40 -150 0Z" fill="#0a0a1c" stroke="#4a4a9a" stroke-width="6"/>'
            '<ellipse cx="-50" cy="-170" rx="22" ry="30" fill="#ffe46a"/><ellipse cx="50" cy="-170" rx="22" ry="30" fill="#ffe46a"/><circle cx="-46" cy="-166" r="9" fill="#1a1a3a"/><circle cx="54" cy="-166" r="9" fill="#1a1a3a"/><path d="M-60 -70 Q0 -130 60 -70" stroke="#ffe46a" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
def _roomplan(n):
    o = '<rect x="120" y="320" width="840" height="820" rx="8" fill="#e8c88a" stroke="#5a3a1a" stroke-width="16"/>' + ''.join(f'<path d="M136 {340+k*82} H944" stroke="#c8a864" stroke-width="3"/>' for k in range(10))
    o += '<rect x="946" y="600" width="34" height="260" fill="#efe3c6"/><path d="M946 600 H1000 M946 860 H1000" stroke="#5a3a1a" stroke-width="10"/>' + txt(880, 585, 'CỬA', 34, '#5a3a1a')
    o += '<rect x="170" y="360" width="150" height="110" rx="10" fill="#cdb890" stroke="#6a4020" stroke-width="7"/><circle cx="800" cy="960" r="60" fill="#cdb890" stroke="#6a4020" stroke-width="7"/>'
    return o
def _bedtop(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="0" y="0" width="320" height="150" rx="14" fill="#c8a060" stroke="#6a4020" stroke-width="8"/><rect x="14" y="30" width="70" height="90" rx="18" fill="#fff3d6" stroke="#8a6a3a" stroke-width="5"/><circle cx="50" cy="75" r="30" fill="#f4c9a0" stroke="#5a3a1c" stroke-width="5"/><path d="M30 58 Q50 40 70 58Z" fill="#2a1a10"/>'
            '<rect x="90" y="22" width="190" height="106" rx="16" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="6"/><ellipse cx="302" cy="52" rx="22" ry="14" fill="#f4c9a0" stroke="#5a3a1c" stroke-width="5"/><ellipse cx="302" cy="96" rx="22" ry="14" fill="#f4c9a0" stroke="#5a3a1c" stroke-width="5"/></g>')
def _flake(x, y, r=10): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8f6ff" stroke="#8ac8f0" stroke-width="4"/>'
@shot(2, 1.0)
def s2a(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'q', txt(800, 480, '?', 200, '#ffd24a')); _p(n, 'q', a, .9); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(2, 1.0)
def s2b(n, a, d):
    c = U('bin', 270, 1600, 2.5) + U('ba', 820, 1600, 2.2); _fin(n, a, d, 'out'); return c, 'ph29'
@shot(3, 1.2)
def s3a(n, a, d):
    c = U('ba', 320, 1260, 2.4) + G(n, 'dr', '<rect x="640" y="420" width="240" height="460" rx="10" fill="#8a5a30" stroke="#3a1c08" stroke-width="10"/><circle cx="670" cy="650" r="16" fill="#e0b848"/>') + G(n, 'xm', xmark(760, 650, 190)) + _tt(n, 'CHÂN RA CỬA: KHÔNG NÊN', '#ff7a6a', 48)
    _p(n, 'dr', a, .4); _p(n, 'xm', a, 1.4); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(3, .8)
def s3b(n, a, d):
    c = U('bin', 540, 1700, 3.0) + _tt(n, 'ÔNG BÀ DẶN RỒI', '#ffd24a', 66); _p(n, 'pq', a, .3); _fin(n, a, d, 'out'); return c, 'ph29'
@shot(4, 1.2)
def s4a(n, a, d):
    c = G(n, 'bn', be_nam(560, 1010, 1.0, True)) + G(n, 'am', ac_mong(380, 560, 1.5)) + G(n, 'mo', _monster(1250, 940, 1.3)) + G(n, 'fl', '<rect x="-300" y="-300" width="1700" height="2500" fill="#fff"/>')
    js(f"gsap.set('#s{n}_fl',{{opacity:0}});tl.to('#s{n}_fl',{{opacity:.8,duration:.06,yoyo:true,repeat:3,ease:'none'}},{a+1.3:.2f});tl.to('#s{n}_mo',{{x:-640,duration:1.6,ease:'power2.out'}},{a+.9:.2f});")
    _p(n, 'am', a, .5, -30); _rot(n, 'bn', a, 1.0, 2, 560, 1010, .3); _mv(n, 'bn', a, 1.3, 0, -90, .14, 0, 'power2.out'); _mv(n, 'bn', a, 1.45, 0, 0, .3, 0, 'bounce.out'); _fin(n, a, d); return c, 'dem29'
@shot(4, .8)
def s4b(n, a, d):
    c = G(n, 'bn', be_nam(640, 1040, 1.7, True)) + _tt(n, 'GIẤC NGỦ KHÔNG YÊN', '#ff7a6a', 58) + G(n, 'sw', '<path d="M150 760 q-14 26 0 40 q14 -14 0 -40Z M230 700 q-14 26 0 40 q14 -14 0 -40Z" fill="#8ad0ff"/>')
    js(f"tl.to('#s{n}_bn',{{rotation:2.6,svgOrigin:'640 1040',duration:.3,yoyo:true,repeat:{max(1,int(d/.3))},ease:'sine.inOut'}},{a+.4:.2f});"); _p(n, 'pq', a, .3); _p(n, 'sw', a, .8); _fin(n, a, d, 'in'); return c, 'dem29'
@shot(5, 1.0)
def s5a(n, a, d):
    c = G(n, 'h1', nha_nho(190, 880, 1.25)) + G(n, 'h2', nha_nho(540, 900, 1.25, '#f6e8d0')) + G(n, 'h3', nha_nho(890, 880, 1.25, '#eadcc0')) + G(n, 'k1', tick(190, 560, .9)) + G(n, 'k2', xmark(540, 560, 90)) + G(n, 'k3', txt(890, 620, '?', 170, '#ffd24a')) + _tt(n, 'TIN HAY KHÔNG TÙY MỖI NHÀ', '#ffd24a', 48)
    _p(n, 'h1', a, .2); _p(n, 'h2', a, .5); _p(n, 'h3', a, .8); _p(n, 'k1', a, 1.2); _p(n, 'k2', a, 1.6); _p(n, 'k3', a, 2.0); _p(n, 'pq', a, .3); _fin(n, a, d, 'panR'); return c, 'pho29'
@shot(5, 1.0)
def s5b(n, a, d):
    c = U('ba', 540, 1260, 2.4) + G(n, 'bl', bulb(800, 520, 1.2)) + _tt(n, 'MỘT LÝ DO ĐỜI THƯỜNG', '#ffd24a', 52); _p(n, 'bl', a, 1.0); _beat(n, 'bl', a + .6, d); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'hien29'
@shot(6, 1.2)
def s6a(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'bd', _bedtop(300, 665)) + ''.join(f'<path class="s{n}_wv" d="M1010 {y} H360" stroke="#4a9ae8" stroke-width="16" stroke-dasharray="52 34" fill="none" stroke-linecap="round"/>' for y in (640, 730, 820)) + _tt(n, 'NẰM NGAY GIỮA DÒNG GIÓ', '#2a6ab8', 52)
    js(f"tl.to('.s{n}_wv',{{strokeDashoffset:-900,duration:{max(d,2):.2f},ease:'none'}},{a+.4:.2f});tl.from('.s{n}_wv',{{opacity:0,duration:.4,stagger:.2}},{a+.3:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'bd', a, .5, 30); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(8, 1.2)
def s8a(n, a, d):
    c = G(n, 'bn', be_nam(560, 1040, 1.5)) + ''.join(_flake(x, y) for x, y in ((820, 760), (900, 700), (760, 660), (960, 800))) + '<rect x="-100" y="500" width="1300" height="700" fill="#4a8ad8" opacity=".14"/>' + _tt(n, 'CHÂN LẠNH BUỐT', '#8ad0ff', 78)
    js(f"tl.to('#s{n}_bn',{{x:6,duration:.06,yoyo:true,repeat:{max(2,int(d/.06)-2)},ease:'none'}},{a+.5:.2f});"); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'ky29'
@shot(9, 1.0)
def s9a(n, a, d):
    c = U('ba', 540, 1260, 2.4) + _tt(n, 'CÒN NỮA, BÀ BẢO', '#ffd24a', 66); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'hien29'
@shot(11, 1.2)
def s11b(n, a, d):
    c = U('bin', 280, Y, 1.9) + G(n, 'ong', U('manO', 880, Y, 1.6)) + G(n, 'sp', '<ellipse cx="960" cy="1030" rx="230" ry="36" fill="#e8a040" opacity=".9"/>') + G(n, 'nc', noi_canh(470, 1030, .8)) + G(n, 'ex', txt(280, 520, 'ÁI!', 150, '#ff5a4a')) + G(n, 'ex2', txt(780, 520, 'ỐI!', 140, '#ff9a3a'))
    js(f"gsap.set('#s{n}_ong',{{rotation:-95,svgOrigin:'880 1040'}});tl.to('#s{n}_nc',{{rotation:360,svgOrigin:'470 980',duration:1.2,ease:'power2.out'}},{a:.2f});tl.to('#s{n}_ong',{{y:-6,duration:.3,yoyo:true,repeat:{max(1,int(d/.3))}}},{a+.4:.2f});")
    _p(n, 'sp', a, .2, 0, .2); _p(n, 'ex', a, .3); _p(n, 'ex2', a, .7); _fin(n, a, d); return c, 'ph29'
@shot(12, 1.2)
def s12a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y, 1.0, True)) + gio(n, 'wd', 940, 760) + gio(n, 'w2', 940, 880, '#bfe4ff') + ''.join(_flake(x, y) for x, y in ((700, 700), (780, 640), (860, 800))) + '<rect x="-100" y="300" width="1300" height="1000" fill="#4a7ac8" opacity=".16"/>' + _tt(n, 'LẦN TRƯỚC LẠNH CẢ CHÂN', '#8ad0ff', 52)
    gio_go(n, 'wd', a, d, -380); gio_go(n, 'w2', a + .3, d, -380); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'ky29'
@shot(12, 1.0)
def s12b(n, a, d):
    c = U('bin', 540, 1750, 3.2) + ''.join(_flake(x, y, 9) for x, y in ((300, 520), (780, 560), (860, 760))); _fin(n, a, d, 'in'); return c, 'ky29'
@shot(14, 1.2)
def s14b(n, a, d):
    c = U('bin', 540, 1330, 2.8) + G(n, 'bk', '<path d="M-20 1250 Q540 1190 1100 1250 V2000 H-20Z" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="9"/><path d="M200 1230 V2000 M460 1200 V2000 M720 1200 V2000 M940 1230 V2000" stroke="#9ac4f4" stroke-width="8" opacity=".7"/>')
    js(f"tl.from('#s{n}_bk',{{y:620,duration:1.2,ease:'power2.out'}},{a+.4:.2f});"); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(16, 1.0)
def s16a(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'q', txt(820, 480, '?', 200, '#ffd24a')); _p(n, 'q', a, .6); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(16, 1.0)
def s16b(n, a, d):
    c = U('ba', 540, 1420, 3.0) + G(n, 'bl', bulb(820, 560, 1.1)); _p(n, 'bl', a, .6); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(17, 1.2)
def s17a(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'bd', _bedtop(300, 665)) + ''.join(f'<path class="s{n}_wv" d="M1010 {y} H360" stroke="#4a9ae8" stroke-width="16" stroke-dasharray="52 34" fill="none" stroke-linecap="round"/>' for y in (640, 730, 820)) + G(n, 'lo', '<path d="M1000 800 Q760 800 700 920 Q660 1000 540 1000" stroke="#e8a040" stroke-width="20" stroke-dasharray="40 26" fill="none" stroke-linecap="round"/>') + _tt(n, 'TRÁNH LUỒNG GIÓ VÀ LỐI ĐI', '#2a6ab8', 46)
    js(f"tl.to('.s{n}_wv',{{strokeDashoffset:-900,duration:{max(d,2):.2f},ease:'none'}},{a+.2:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'bd', a, .3, 30); _p(n, 'lo', a, 1.6, 0); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(17, 1.2)
def s17b(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'bd', _bedtop(300, 665)) + G(n, 'tk', tick(230, 900, 1.2)) + _tt(n, 'CHỌN GÓC YÊN', '#3a9a3a', 70)
    js(f"tl.to('#s{n}_bd',{{x:-110,y:330,duration:1.3,ease:'power2.inOut'}},{a+.5:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'tk', a, 1.8, 20); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(18, 1.0)
def s18b(n, a, d):
    c = G(n, 'bn', be_nam(540, 1040, 1.7)) + G(n, 'hr', heart(860, 620, .7)) + G(n, 'h2', heart(300, 560, .5)) + '<rect x="-100" y="300" width="1300" height="1000" fill="#ffb040" opacity=".16"/>' + _tt(n, 'VỪA ẤM VỪA YÊN', '#ffd24a', 70)
    js(f"tl.to('#s{n}_bn',{{scale:1.015,svgOrigin:'540 1040',duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'hr', a, .6); _p(n, 'h2', a, 1.2); _beat(n, 'hr', a + .6, d, .9, 1.12, .8); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'chieu29'
@shot(19, 1.0)
def s19b(n, a, d):
    c = U('bin', 540, 1760, 3.2) + G(n, 'zz', zzz(780, 560, 1.1)); _p(n, 'zz', a, .6, 20); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d, 'in'); return c, 'chieu29'
@shot(22, 1.0)
def s22a(n, a, d):
    c = U('bin', 280, Y, 2.0) + U('ba', 820, Y, 1.7) + plaque(n, 540, _ty(270), 'NHÀ BẠN CÓ AI DẶN', 1.0, 'pq', 960, 140, 58) + plaque(n, 540, _ty(350), 'KHÔNG NẰM CHÂN RA CỬA?', 1.0, 'pb', 960, 140, 50) + G(n, 'q', txt(540, 600, '?', 200, '#ffd24a'))
    _p(n, 'pq', a, .3); _p(n, 'pb', a, .6); _p(n, 'q', a, 1.3); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'hien29'
@shot(23, 1.0)
def s23a(n, a, d):
    c = U('bin', 300, Y, 1.9) + U('ba', 800, Y, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    _p(n, 'cm', a, .2); _fin(n, a, d); return c, 'hien29'

@shot(0, .8)
def s0_(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'sb', '<path d="M1000 590 L430 470 L430 990 L1000 870Z" fill="#ffe27a" opacity=".38"/>') + G(n, 'bd', _bedtop(300, 665)) + G(n, 'zz', zzz(300, 600, 1.2)) + _tt(n, 'NHÌN TỪ TRÊN XUỐNG', '#2a6ab8', 54)
    js(f"tl.fromTo('#s{n}_sb',{{opacity:.15}},{{opacity:.5,duration:.8,yoyo:true,repeat:{max(1,int(d/.8))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'bd', a, .4, 30); _p(n, 'zz', a, .9, 20); bob(n, 'zz', a, d, 14, 1.0); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(0, 1.0)
def s0a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'zz', zzz(200, 640, 1.0)) + _tt(n, 'TRƯA NẮNG, BÉ NGỦ TRƯA')
    _p(n, 'ph', a, .2, 40); _p(n, 'bn', a, .5, 30); _p(n, 'zz', a, 1.2, 20); _p(n, 'pq', a, .3); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d); return c, 'ph29'

@shot(0, 1.0)
def s0b(n, a, d):
    c = G(n, 'ft', chan(540, 900, 1.7)) + G(n, 'ar', khi_arrow(540, 600, 360, '#e03a2a', 22)) + _tt(n, 'CHÂN QUAY THẲNG RA CỬA', '#ff7a6a', 52)
    _p(n, 'ft', a, .2, 40); _p(n, 'ar', a, 1.0, 20); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'cua29'

@shot(1, 1.0)
def s1a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + WK(n, 'bw', U('ba', -260, Y, 1.5)); _walk(n, 'bw', a, .1, 380, min(1.6, d - .3)); _fin(n, a, d, 'panR')
    return c, 'ph29'

@shot(1, 1.2)
def s1b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + U('ba', 800, Y, 1.5) + G(n, 'ar', khi_arrow(420, 700, 260, '#3a9ad8', 20))
    _flip(n, 'bn', a, .9, 400, 912, .9); _p(n, 'ar', a, .6, 20); _fin(n, a, d); return c, 'ph29'

@shot(6, 1.2)
def s6b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + gio(n, 'wd', 860, 760) + gio(n, 'w2', 860, 880)
    gio_go(n, 'wd', a, d, -420); gio_go(n, 'w2', a + .3, d, -420); _fin(n, a, d); return c, 'ph29'

@shot(7, 1.0)
def s7a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + gio(n, 'wd', 900, 700) + gio(n, 'w2', 900, 800, '#bfe4ff') + gio(n, 'w3', 900, 900)
    gio_go(n, 'wd', a, d, -320); gio_go(n, 'w2', a + .2, d, -320); gio_go(n, 'w3', a + .4, d, -320); _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(7, 1.0)
def s7b(n, a, d):
    c = G(n, 'ft', chan(700, 900, 1.6)) + gio(n, 'wd', 1000, 640) + gio(n, 'w2', 1000, 780) + gio(n, 'w3', 1000, 920)
    gio_go(n, 'wd', a, d, -420); gio_go(n, 'w2', a + .2, d, -420); gio_go(n, 'w3', a + .4, d, -420); _fin(n, a, d, 'in'); return c, 'cua29'

@shot(8, 1.0)
def s8b(n, a, d):
    c = U('bin', 540, Y, 2.1) + _tt(n, 'TỈNH DẬY MỎI VÀ NHỨC', '#ffd24a', 56); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'

@shot(9, 1.2)
def s9b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'ln', '<path d="M1010 1130 Q760 1110 560 1160 Q420 1190 140 1180" stroke="#e03a2a" stroke-width="12" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/><path d="M150 1150 l-40 30 l44 22" stroke="#e03a2a" stroke-width="12" fill="none" stroke-linecap="round"/>') + _tt(n, 'NGƯỜI ĐI QUA DỄ VẤP', '#ff7a6a', 56)
    c += WK(n, 'pp', U('manW', 1010, 1130, 1.25)); _walk(n, 'pp', a, .6, -870, 2.6); _p(n, 'ln', a, .5, 0); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'ph29'

@shot(10, 1.0)
def s10a(n, a, d):
    c = U('manO', 540, Y, 1.7) + G(n, 'nc', noi_canh(540, 1000, 1.1)); _p(n, 'nc', a, .5); _fin(n, a, d); return c, 'bep29'

@shot(10, 1.2)
def s10b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + WK(n, 'og', U('manO', 960, Y - 4, 1.3)) + G(n, 'nc', noi_canh(960, 1020, .7)); _mv(n, 'nc', a, .3, -300, 0, 2.0, 0, 'none'); _walk(n, 'og', a, .3, -300, 2.0); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(11, 1.0)
def s11a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'og', U('manO', 720, Y - 4, 1.3)) + G(n, 'nc', noi_canh(720, 1020, .7)) + G(n, 'sp', '<ellipse cx="640" cy="1000" rx="120" ry="26" fill="#e8a040" opacity=".9"/><circle cx="600" cy="960" r="12" fill="#e8a040"/><circle cx="700" cy="950" r="10" fill="#e8a040"/>') + G(n, 'ex', txt(640, 560, '!', 220, '#ff5a4a'))
    _rot(n, 'og', a, .6, -22, 720, 1040, .35); _rot(n, 'og', a, 1.1, -92, 720, 1040, .45); _mv(n, 'nc', a, .6, -80, -260, .5, -50); _mv(n, 'nc', a, 1.1, -140, 270, .45, -160, 'power2.in'); _p(n, 'sp', a, 1.5, 0, .2); _p(n, 'ex', a, .6); js(f"tl.fromTo('#s{n}_ex',{{scale:1}},{{scale:1.25,transformOrigin:'50% 50%',duration:.1,yoyo:true,repeat:3}},{a+1.55:.2f});tl.to('#s{n}',{{x:18,duration:.05,yoyo:true,repeat:7,ease:'none'}},{a+1.56:.2f});tl.to('#s{n}',{{x:0,duration:.05}},{a+2.0:.2f});"); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(13, 1.2)
def s13a(n, a, d):
    c = G(n, 'ph', phan(530, Y)) + G(n, 'bn', be_nam(530, Y)) + U('ba', 150, Y, 1.4) + G(n, 'tk', tick(560, 640, 1.1))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'530 912'}});"); _p(n, 'tk', a, 1.0, 20); _fin(n, a, d); return c, 'ph29'

@shot(13, 1.0)
def s13b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + WK(n, 'og', U('manO', 990, Y - 4, 1.3)) + G(n, 'nc', noi_canh(990, 1020, .7)) + G(n, 'tk', tick(620, 660, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'470 912'}});"); _mv(n, 'nc', a, .2, -700, 0, 2.4, 0, 'none'); _walk(n, 'og', a, .2, -700, 2.4); _p(n, 'tk', a, 1.6, 20); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(13, .7)
def s13c(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'tk', tick(820, 560, 1.2)); _p(n, 'tk', a, .5, 20); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(15, .7)
def s15c(n, a, d):
    c = U('ba', 540, 1500, 3.0) + G(n, 'sn', '<circle cx="860" cy="470" r="70" fill="#ffd96a" opacity=".8"/>'); _p(n, 'sn', a, .4, 0); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(18, .7)
def s18c(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'hr', heart(820, 520, 1.1)); _p(n, 'hr', a, .4); _beat(n, 'hr', a + .5, d, .9, 1.12, .8); _fin(n, a, d, 'in'); return c, 'chieu29'
@shot(14, 1.0)
def s14a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'ar', khi_arrow(400, 700, 280, '#3a9ad8', 20)); _flip(n, 'bn', a, .5, 400, 912, .9); _p(n, 'ar', a, .3, 20); _fin(n, a, d); return c, 'ph29'

@shot(15, 1.0)
def s15a(n, a, d):
    c = G(n, 'rm', rem_cua(190, 700, 1.0, .35)) + WK(n, 'bw', U('ba', 1000, Y, 1.6))
    js(f"tl.to('#s{n}_rm',{{scaleX:1.5,svgOrigin:'130 700',duration:1.2,ease:'power1.inOut'}},{a+1.0:.2f});"); _walk(n, 'bw', a, .0, -400, 1.0); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(15, 1.0)
def s15b(n, a, d):
    c = G(n, 'cl', cua_la(830, 1040, 1.0, 0)) + U('ba', 560, Y, 1.6)
    c += G(n, 'dim', '<rect x="-100" y="-100" width="1300" height="2100" fill="#3a2040"/>'); js(f"gsap.set('#s{n}_dim',{{opacity:0}});tl.to('#s{n}_dim',{{opacity:.3,duration:1.4}},{a+.8:.2f});gsap.set('#s{n}_cl',{{scaleX:.15,svgOrigin:'830 700'}});tl.to('#s{n}_cl',{{scaleX:1,svgOrigin:'830 700',duration:1.2,ease:'power1.inOut'}},{a+.3:.2f});"); _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(18, 1.0)
def s18a(n, a, d):
    c = G(n, 'ph', phan(440, Y)) + G(n, 'bn', be_nam(440, Y)) + G(n, 'hr', heart(840, 760, .8))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'440 912'}});"); _p(n, 'hr', a, .8); _beat(n, 'hr', a + .6, d, .9, 1.12, .8); _fin(n, a, d); return c, 'ph29'

@shot(19, 1.0)
def s19a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'zz', zzz(180, 660, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'470 912'}});tl.to('#s{n}_bn',{{y:-6,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'zz', a, .6, 20); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d); return c, 'chieu29'

@shot(20, 1.2)
def s20a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + U('ba', 850, Y, 1.5) + G(n, 'qt', quat(640, 640, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'470 912'}});tl.to('#s{n}_qt',{{rotation:18,svgOrigin:'640 700',duration:.4,yoyo:true,repeat:{max(1,int(d/.4))},ease:'sine.inOut'}},{a+.3:.2f});"); _fin(n, a, d); return c, 'chieu29'

@shot(20, .8)
def s20b(n, a, d):
    c = U('ba', 540, Y, 2.0) + G(n, 'hr', heart(540, 560, .8)); _p(n, 'hr', a, .5); _beat(n, 'hr', a + .5, d, .9, 1.12, .8); _fin(n, a, d, 'in'); return c, 'chieu29'

@shot(21, 1.0)
def s21a(n, a, d):
    c = G(n, 'i1', ac_mong(190, 760, .8)) + G(n, 'i2', gio(n, 'x', 410, 640, '#9ad0ff', 3)) + G(n, 'i3', noi_canh(850, 800, 1.0) + '<path d="M740 880 q-20 -30 -60 -10" stroke="#e03a2a" stroke-width="10" fill="none" stroke-linecap="round"/>') + _tt(n, 'GIẤC YÊN, GIÓ LẠNH, VẤP NGÃ', '#ffd24a', 46)
    _p(n, 'i1', a, .3); _p(n, 'i2', a, 1.2); _p(n, 'i3', a, 2.2); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'hien29'

@shot(21, 1.0)
def s21b(n, a, d):
    c = U('ba', 200, Y, 1.4) + U('bin', 480, Y, 1.4) + U('manO', 880, Y, 1.4) + G(n, 'sh', shield(680, 620, .9)) + G(n, 'hr', heart(680, 820, .6)) + _tt(n, 'ẤM CHÂN, YÊN GIẤC, AN TOÀN', '#8ae08a', 46)
    _p(n, 'sh', a, .5); _p(n, 'hr', a, 1.1); _p(n, 'pq', a, .3); _beat(n, 'hr', a + 1.0, d, .9, 1.12, .8); _fin(n, a, d); return c, 'hien29'

_shots = sorted([(r, f.__name__) for r, w, f, dy in SCENES if f.__name__[:1] == 's' and f.__name__[1:2].isdigit()], key=lambda t: t[0:2])
_wt = {f.__name__: w for r, w, f, dy in SCENES}
PLAN = [(r, _wt[nm], nm, 0) for r, nm in _shots]
# ===== Nhân vật có khớp: đi, cầm, chỉ tay, ngã. Chân tay là các nhóm xoay quanh khớp bằng attr transform =====
OUT = '#4a2a1a'
RK = {
 'bin': dict(skin='#f6cfa6', shirt='#4a8ad8', trim='#ffffff', pants='#4a3a3a', shoe='#2a1a14', hair='#2a1a14'),
 'ba':  dict(skin='#f2cba3', shirt='#7a4a32', trim='#c8402e', pants='#2a2222', shoe='#2a1a14', hair='#cfcac4'),
 'ong': dict(skin='#eec49a', shirt='#6a4a32', trim='#8a6a4a', pants='#ece4d2', shoe='#2a1a14', hair='#f2f0ea'),
}
LIMB = {'lL': (-16, -120), 'lR': (16, -120), 'kL': (0, 62), 'kR': (0, 62), 'aL': (-40, -206), 'aR': (40, -206),
        'fL': (0, 55), 'fR': (0, 55), 'hd': (0, -222), 'bd': (0, 0)}
_ST = f'stroke="{OUT}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

def _tf(part, ang=0):
    hx, hy = LIMB[part]
    return f'translate({hx} {hy}) rotate({ang})'

def _hair(kind, c):
    if kind == 'bin':
        return (f'<path d="M-53 -50 Q-56 -108 0 -110 Q56 -108 53 -50 Q34 -80 0 -78 Q-34 -80 -53 -50Z" fill="{c}" {_ST}/>'
                f'<path d="M0 -110 q-8 -16 8 -26" fill="none" {_ST}/>')
    if kind == 'ba':
        return (f'<circle cx="26" cy="-112" r="22" fill="{c}" {_ST}/>'
                f'<path d="M-53 -50 Q-56 -108 0 -110 Q56 -108 53 -50 Q34 -82 0 -80 Q-34 -82 -53 -50Z" fill="{c}" {_ST}/>')
    return (f'<path d="M-53 -46 Q-56 -108 0 -110 Q56 -108 53 -46 Q40 -78 0 -78 Q-40 -78 -53 -46Z" fill="{c}" {_ST}/>'
            f'<path d="M-42 -22 Q-40 22 0 32 Q40 22 42 -22 Q22 -2 0 -4 Q-22 -2 -42 -22Z" fill="#f6f4ee" {_ST}/>')

def _face(kind, eyes, mouth):
    brow = '#e8e4dc' if kind == 'ong' else ('#8a8480' if kind == 'ba' else OUT)
    eo = (f'<g id="EO"><ellipse cx="-19" cy="-48" rx="7" ry="10" fill="#2a1a14"/><ellipse cx="19" cy="-48" rx="7" ry="10" fill="#2a1a14"/>'
          f'<circle cx="-17" cy="-52" r="2.6" fill="#fff"/><circle cx="21" cy="-52" r="2.6" fill="#fff"/></g>')
    ec = (f'<g id="EC" opacity="0"><path d="M-28 -48 Q-19 -40 -10 -48" fill="none" {_ST}/><path d="M10 -48 Q19 -40 28 -48" fill="none" {_ST}/></g>')
    m1 = f'<path id="M1" d="M-12 -22 Q0 -8 12 -22" fill="none" {_ST}/>'
    m2 = f'<ellipse id="M2" cx="0" cy="-17" rx="9" ry="12" fill="#8a2a2a" {_ST} opacity="0"/>'
    m3 = f'<path id="M3" d="M-11 -13 Q0 -27 11 -13" fill="none" {_ST} opacity="0"/>'
    return (f'<path d="M-30 -70 Q-19 -78 -8 -70" fill="none" stroke="{brow}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M8 -70 Q19 -78 30 -70" fill="none" stroke="{brow}" stroke-width="5" stroke-linecap="round"/>'
            + eo + ec + '<circle cx="-31" cy="-30" r="8" fill="#f5a39a" opacity=".7"/><circle cx="31" cy="-30" r="8" fill="#f5a39a" opacity=".7"/>' + m1 + m2 + m3)

def rig(n, k, kind, x, y, s=1.0, face=1, holdL='', holdR='', extra=''):
    c = RK[kind]; P = lambda p: f'id="s{n}_{k}_{p}"'
    leg = lambda side, hx: (f'<g {P("l"+side)} transform="{_tf("l"+side)}"><rect x="-13" y="-4" width="26" height="70" rx="12" fill="{c["pants"]}" {_ST}/>'
                            f'<g {P("k"+side)} transform="{_tf("k"+side)}"><rect x="-11" y="-4" width="22" height="58" rx="10" fill="{c["pants"]}" {_ST}/>'
                            f'<ellipse cx="3" cy="58" rx="25" ry="13" fill="{c["shoe"]}" {_ST}/></g></g>')
    arm = lambda side: (f'<g {P("a"+side)} transform="{_tf("a"+side)}"><rect x="-10" y="-8" width="20" height="63" rx="10" fill="{c["shirt"]}" {_ST}/>'
                        f'<g {P("f"+side)} transform="{_tf("f"+side)}"><rect x="-9" y="-6" width="18" height="56" rx="9" fill="{c["skin"]}" {_ST}/>'
                        f'<circle cx="0" cy="54" r="13" fill="{c["skin"]}" {_ST}/><g>{holdL if side == "L" else holdR}</g></g></g>')
    torso = (f'<path d="M-40 -214 Q-46 -164 -36 -114 L36 -114 Q46 -164 40 -214 Q0 -230 -40 -214Z" fill="{c["shirt"]}" {_ST}/>')
    if kind == 'ba': torso += f'<path d="M-24 -210 L24 -210 L28 -130 L-28 -130Z" fill="{c["trim"]}" {_ST}/><path d="M-4 -200 L-4 -140" stroke="#ffd24a" stroke-width="5"/>'
    elif kind == 'bin': torso += f'<path d="M-24 -216 Q0 -190 24 -216" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
    else: torso += f'<path d="M0 -218 L0 -116" stroke="{OUT}" stroke-width="4"/><circle cx="-8" cy="-170" r="4" fill="#d8b070"/><circle cx="-8" cy="-140" r="4" fill="#d8b070"/>'
    head = (f'<g {P("hd")} transform="{_tf("hd")}"><circle cx="-50" cy="-48" r="10" fill="{c["skin"]}" {_ST}/><circle cx="50" cy="-48" r="10" fill="{c["skin"]}" {_ST}/>'
            f'<circle cx="0" cy="-50" r="50" fill="{c["skin"]}" {_ST}/>' + _hair(kind, c['hair']).replace('id="', 'id="x') + _face(kind, 0, 0).replace('id="EO"', f'id="s{n}_{k}_eo"').replace('id="EC"', f'id="s{n}_{k}_ec"').replace('id="M1"', f'id="s{n}_{k}_m1"').replace('id="M2"', f'id="s{n}_{k}_m2"').replace('id="M3"', f'id="s{n}_{k}_m3"') + '</g>')
    body = (f'<g {P("bd")} transform="translate(0 0)">{leg("L", -16)}{leg("R", 16)}{torso}<rect x="-12" y="-228" width="24" height="16" fill="{c["skin"]}"/>{head}{arm("L")}{arm("R")}{extra}</g>')
    sh = f'<ellipse cx="0" cy="4" rx="60" ry="12" fill="#000" opacity=".18"/>'
    return f'<g id="s{n}_{k}"><g transform="translate({x} {y}) scale({s * face} {s})">{sh}{body}</g></g>'

# ---- hoạt ảnh ----
def rot(n, k, part, t, ang, dur=.25, ease='power2.inOut'):
    js(f"tl.to('#s{n}_{k}_{part}',{{attr:{{transform:'{_tf(part, ang)}'}},duration:{dur},ease:'{ease}'}},{t:.2f});")
def loop(n, k, part, t, a0, a1, per=.25, cnt=3, ease='sine.inOut'):
    js(f"tl.fromTo('#s{n}_{k}_{part}',{{attr:{{transform:'{_tf(part, a0)}'}}}},{{attr:{{transform:'{_tf(part, a1)}'}},duration:{per},yoyo:true,repeat:{max(1, cnt)},ease:'{ease}',immediateRender:false}},{t:.2f});")
def pose(n, k, t, dur=.3, **a):
    for part, ang in a.items(): rot(n, k, part, t, ang, dur)
def rest(n, k, t, dur=.3): pose(n, k, t, dur, aL=6, fL=4, aR=-6, fR=-4, lL=0, lR=0, kL=0, kR=0, hd=0)
def mouth(n, k, t, m):
    for i in (1, 2, 3): js(f"tl.set('#s{n}_{k}_m{i}',{{opacity:{1 if i == m else 0}}},{t:.2f});")
def eyes(n, k, t, closed=False):
    js(f"tl.set('#s{n}_{k}_eo',{{opacity:{0 if closed else 1}}},{t:.2f});tl.set('#s{n}_{k}_ec',{{opacity:{1 if closed else 0}}},{t:.2f});")
def walk(n, k, t, dur, dx, carry=False):
    half = .24; cnt = max(1, int(dur / half))
    _mv(n, k, 0, t, dx, 0, dur, 0, 'none')
    loop(n, k, 'lL', t, 26, -26, half, cnt); loop(n, k, 'lR', t, -26, 26, half, cnt)
    loop(n, k, 'kL', t, 0, 32, half, cnt); loop(n, k, 'kR', t, 32, 0, half, cnt)
    if carry == 'both': pose(n, k, t, .25, aL=-25, fL=-65, aR=25, fR=65)
    else:
        if carry == 'L': pose(n, k, t, .25, aL=-12, fL=-30)
        else: loop(n, k, 'aL', t, 24, -24, half, cnt)
        if carry == 'R': pose(n, k, t, .25, aR=12, fR=30)
        else: loop(n, k, 'aR', t, -24, 24, half, cnt)
    js(f"tl.fromTo('#s{n}_{k}_bd',{{attr:{{transform:'translate(0 0)'}}}},{{attr:{{transform:'translate(0 -9)'}},duration:{half / 2},yoyo:true,repeat:{cnt * 2},ease:'sine.inOut',immediateRender:false}},{t:.2f});")
    end = t + (cnt + 1) * half
    pose(n, k, end, .2, lL=0, lR=0, kL=0, kR=0, **({} if carry == 'both' else dict(aL=6, fL=4, aR=-6, fR=-4)))
    return end
# ===== Cảnh có người di chuyển thật (nhân vật có khớp) =====
RY = 1090          # mặt sàn cho người đứng cảnh rộng
BASK = '<path d="M-24 0 L24 0 L18 32 L-18 32Z" fill="#c8a04a" stroke="#4a2a1a" stroke-width="5"/><path d="M-22 0 Q0 -34 22 0" fill="none" stroke="#4a2a1a" stroke-width="6"/><ellipse cx="0" cy="-2" rx="22" ry="9" fill="#e8e0d0" stroke="#4a2a1a" stroke-width="4"/>'
def _pot_local(s=.6): return noi_canh(0, -156 + 104 * s, s)
def _flipi(n, key, cx, cy): js(f"gsap.set('#s{n}_{key}',{{scaleX:-1,svgOrigin:'{cx} {cy}'}});")
def _bed(n, x=470): return G(n, 'ph', phan(x, Y)) + G(n, 'bn', be_nam(x, Y))
def _fade(n, key, t, to=1, dur=.2): js(f"tl.to('#s{n}_{key}',{{opacity:{to},duration:{dur}}},{t:.2f});")
def _set0(n, key): js(f"gsap.set('#s{n}_{key}',{{opacity:0}});")

@shot(1, 1.0)
def a1a(n, a, d):
    """Bà xách giỏ đi ngang, đặt giỏ xuống, đưa tay xoay Bin."""
    c = _bed(n) + G(n, 'fb', f'<g transform="translate(905 1105)">{BASK}</g>') + rig(n, 'ba', 'ba', -240, RY, 1.2, holdR=f'<g id="s{n}_bsk" transform="translate(0 56)">{BASK}</g>')
    _set0(n, 'fb'); t0 = a + .05; end = walk(n, 'ba', t0, .5 * d, 1000, carry='R')
    tm = a + .56 * d
    pose(n, 'ba', tm, .3, aL=84, fL=6, aR=100, fR=0, hd=-6)
    js(f"tl.set('#s{n}_bsk',{{opacity:0}},{tm:.2f});tl.set('#s{n}_fb',{{opacity:1}},{tm:.2f});")
    _flip(n, 'bn', a, .66 * d, 470, 912)
    loop(n, 'ba', 'fR', a + .78 * d, 0, 22, .22, 3); mouth(n, 'ba', a + .7 * d, 1)
    _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(2, 1.0)
def a2a(n, a, d):
    """Bin bật dậy, dụi mắt, giơ tay hỏi bà."""
    c = _bed(n) + rig(n, 'ba', 'ba', 770, RY, 1.2) + rig(n, 'bin', 'bin', 330, RY, 1.2) + G(n, 'q', '<text x="330" y="500" text-anchor="middle" font-size="170" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="16" paint-order="stroke">?</text>')
    _flipi(n, 'bn', 470, 912); _set0(n, 'bin'); _set0(n, 'q')
    t1 = a + .08 * d
    js(f"tl.fromTo('#s{n}_bin',{{opacity:0,y:-70}},{{opacity:1,y:0,duration:.35,ease:'bounce.out'}},{t1:.2f});tl.to('#s{n}_bn',{{opacity:0,duration:.15}},{t1:.2f});")
    eyes(n, 'bin', t1, True); mouth(n, 'bin', t1 + .1, 2)
    pose(n, 'bin', t1 + .1, .25, aL=130, fL=120, aR=-130, fR=-120)
    loop(n, 'bin', 'fL', t1 + .4, 120, 105, .18, 3); loop(n, 'bin', 'fR', t1 + .4, -120, -105, .18, 3)
    t2 = a + .42 * d
    eyes(n, 'bin', t2, False); mouth(n, 'bin', t2, 2)
    pose(n, 'bin', t2, .3, aL=6, fL=4, aR=-150, fR=-25, hd=-8)
    loop(n, 'bin', 'fR', t2 + .35, -25, -5, .2, 4)
    js(f"tl.fromTo('#s{n}_q',{{opacity:0,scale:.2,svgOrigin:'330 440'}},{{opacity:1,scale:1,svgOrigin:'330 440',duration:.35,ease:'back.out(3)'}},{t2 + .1:.2f});")
    pose(n, 'ba', a + .6 * d, .3, aR=-120, fR=-40, hd=6); mouth(n, 'ba', a + .6 * d, 1)
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(3, 1.0)
def a3a(n, a, d):
    """Bà cười, giơ ngón tay lắc, Bin gật đầu."""
    c = G(n, 'dr', '<rect x="700" y="420" width="190" height="460" rx="10" fill="#8a5a30" stroke="#3a1c08" stroke-width="10"/><circle cx="725" cy="650" r="14" fill="#e0b848"/>') + G(n, 'xm', xmark(795, 650, 140)) + rig(n, 'ba', 'ba', 620, RY, 1.25) + rig(n, 'bin', 'bin', 280, RY, 1.2)
    _p(n, 'dr', a, .2); _p(n, 'xm', a, .9)
    pose(n, 'ba', a + .15 * d, .3, aR=-120, fR=-60, hd=5); loop(n, 'ba', 'fR', a + .15 * d + .35, -60, -30, .2, 6)
    pose(n, 'ba', a + .15 * d, .3, aL=14, fL=4)
    loop(n, 'bin', 'hd', a + .4 * d, 0, 9, .35, 3); mouth(n, 'bin', a + .1, 1)
    _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(5, 1.0)
def a5b(n, a, d):
    """Bà dắt Bin ra cửa, giơ ngón tay: còn một lý do nữa."""
    c = rig(n, 'ba', 'ba', 560, RY, 1.25) + rig(n, 'bin', 'bin', 250, RY, 1.2) + G(n, 'bl', bulb(560, 470, 1.4))
    pose(n, 'ba', a + .1, .3, aR=-125, fR=-55); loop(n, 'ba', 'fR', a + .5, -55, -30, .22, 5)
    pose(n, 'bin', a + .2, .3, aR=-50, fR=140, hd=8)
    _p(n, 'bl', a, .9); _beat(n, 'bl', a + .6, d); _fin(n, a, d, 'in'); return c, 'ph29'

@shot(8, 1.0)
def a8b(n, a, d):
    """Bin cúi xuống xoa bắp chân nhức mỏi."""
    c = rig(n, 'bin', 'bin', 540, 1500, 2.0) + ''.join(f'<path class="s{n}_zg" d="M{x0} 1200 l30 -30 l-30 -30 l30 -30" stroke="#ff4a3a" stroke-width="10" fill="none" stroke-linecap="round"/>' for x0 in (260, 800))
    js(f"gsap.set('.s{n}_zg',{{opacity:0}});tl.to('.s{n}_zg',{{opacity:1,duration:.12,yoyo:true,repeat:{max(2, int(d / .3))}}},{a + .4:.2f});")
    mouth(n, 'bin', a + .05, 3)
    js(f"tl.to('#s{n}_bin_bd',{{attr:{{transform:'translate(0 0) rotate(0)'}},duration:.01}},{a:.2f});")
    pose(n, 'bin', a + .1, .35, aL=4, fL=-3, aR=-4, fR=3)
    loop(n, 'bin', 'fL', a + .5, -3, -26, .22, max(3, int(d / .22)))
    loop(n, 'bin', 'fR', a + .5, 3, 26, .22, max(3, int(d / .22)))
    loop(n, 'bin', 'hd', a + .3, -4, 5, .5, 3)
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(9, 1.2)
def a9b(n, a, d):
    """Người đi ngang phản, đường đi cắt qua chỗ chân nhô ra."""
    c = _bed(n) + G(n, 'ln', '<path d="M1010 1175 Q760 1160 560 1190 Q420 1210 140 1200" stroke="#e03a2a" stroke-width="12" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/><path d="M150 1170 l-40 30 l44 22" stroke="#e03a2a" stroke-width="12" fill="none" stroke-linecap="round"/>') + rig(n, 'ong', 'ong', 1230, 1170, 1.2, face=-1)
    _p(n, 'ln', a, .3, 0); walk(n, 'ong', a + .35, .8 * d, -1100); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(10, 1.0)
def a10a(n, a, d):
    """Ông bưng nồi canh đi ngang, mắt nhìn nồi."""
    c = _bed(n) + rig(n, 'ong', 'ong', 1250, 1130, 1.25, face=-1, extra=f'<g id="s{n}_pot">{_pot_local(.62)}</g>')
    walk(n, 'ong', a + .1, .8 * d, -1000, carry='both'); mouth(n, 'ong', a, 1)
    js(f"tl.fromTo('#s{n}_ong_hd',{{attr:{{transform:'{_tf('hd', 0)}'}}}},{{attr:{{transform:'{_tf('hd', -10)}'}},duration:.4,immediateRender:false}},{a + .2:.2f});")
    _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(11, 1.0)
def a11a(n, a, d):
    """Ông vấp phải chân bé, nồi bay, canh đổ, ông ngã."""
    x0, dx = 1250, -430
    c = (G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'bn2', be_nam(470, Y, 1.0, True))
         + G(n, 'pud', f'<ellipse cx="{x0 + dx - 330}" cy="1140" rx="210" ry="34" fill="#e8a23a" stroke="#8a5a14" stroke-width="6"/>')
         + G(n, 'ogf', rig(n, 'ong', 'ong', x0, 1130, 1.25, face=-1, extra=f'<g id="s{n}_pot">{_pot_local(.62)}</g>'))
         + G(n, 'wp', noi_canh(x0 + dx, 1130 - 156 * 1.25 + 104 * .75, .75)))
    _set0(n, 'bn2'); _set0(n, 'wp'); _set0(n, 'pud')
    tw = .34 * d; walk(n, 'ong', a + .02, tw, dx, carry='both')
    tt = a + .02 + tw + .05
    pose(n, 'ong', tt, .12, lL=-55, kL=40, aL=150, fL=10, aR=-150, fR=-10, hd=-12); mouth(n, 'ong', tt, 2)
    fx, fy = x0 + dx, 1130
    js(f"tl.to('#s{n}_ogf',{{rotation:-88,svgOrigin:'{fx} {fy}',duration:.45,ease:'power2.in'}},{tt + .1:.2f});tl.set('#s{n}_pot',{{opacity:0}},{tt:.2f});tl.set('#s{n}_wp',{{opacity:1}},{tt:.2f});"
       f"tl.to('#s{n}_wp',{{x:-170,y:-250,rotation:-200,duration:.4,ease:'power2.out'}},{tt:.2f});tl.to('#s{n}_wp',{{x:-360,y:190,rotation:-400,duration:.45,ease:'power2.in'}},{tt + .4:.2f});"
       f"tl.set('#s{n}_bn',{{opacity:0}},{tt + .8:.2f});tl.set('#s{n}_bn2',{{opacity:1}},{tt + .8:.2f});tl.fromTo('#s{n}_pud',{{opacity:0,scaleX:.2,svgOrigin:'{fx - 330} 1140'}},{{opacity:1,scaleX:1,duration:.4}},{tt + .8:.2f});")
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(13, 1.0)
def a13a(n, a, d):
    """Bà đi tới chỉ cho Bin cách nằm quay chân vào trong."""
    c = _bed(n, 530) + G(n, 'tk', tick(560, 640, 1.1)) + rig(n, 'ba', 'ba', 1250, RY, 1.25, face=-1)
    _flipi(n, 'bn', 530, 912); walk(n, 'ba', a + .05, .4 * d, -470)
    tm = a + .5 * d
    pose(n, 'ba', tm, .3, aL=95, fL=-10, aR=100, fR=0, hd=-5); loop(n, 'ba', 'aL', tm + .4, 95, 70, .3, 3); mouth(n, 'ba', tm, 1)
    _p(n, 'tk', a, .75 * d, 20); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(15, 1.0)
def a15a(n, a, d):
    """Bà kéo rèm, rồi đi tới đẩy cánh cửa khép bớt, nắng dịu hẳn."""
    c = G(n, 'rm', rem_cua(190, 700, 1.0, .35)) + G(n, 'cl', cua_la(900, 1040, 1.0, 0)) + G(n, 'dim', '<rect x="-100" y="-100" width="1300" height="2100" fill="#3a2040"/>') + rig(n, 'ba', 'ba', 330, RY, 1.25)
    js(f"gsap.set('#s{n}_dim',{{opacity:0}});gsap.set('#s{n}_cl',{{scaleX:.12,svgOrigin:'900 700'}});")
    pose(n, 'ba', a + .05 * d, .3, aL=135, fL=20, aR=6, fR=4, hd=-6); loop(n, 'ba', 'aL', a + .05 * d + .35, 135, 115, .25, 3)
    js(f"tl.to('#s{n}_rm',{{scaleX:1.5,svgOrigin:'130 700',duration:.9,ease:'power1.inOut'}},{a + .1 * d:.2f});")
    walk(n, 'ba', a + .4 * d, .3 * d, 480)
    t2 = a + .76 * d
    pose(n, 'ba', t2, .25, aL=-70, fL=-10, aR=70, fR=10)
    js(f"tl.to('#s{n}_cl',{{scaleX:1,svgOrigin:'900 700',duration:{max(.5, .2 * d):.2f},ease:'power1.inOut'}},{t2:.2f});tl.to('#s{n}_dim',{{opacity:.3,duration:.8}},{t2 + .2:.2f});")
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(16, 1.0)
def a16a(n, a, d):
    """Bin giơ tay hỏi, bà mỉm cười gật đầu."""
    c = rig(n, 'bin', 'bin', 300, RY, 1.25) + rig(n, 'ba', 'ba', 760, RY, 1.25) + G(n, 'q', '<text x="300" y="470" text-anchor="middle" font-size="170" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="16" paint-order="stroke">?</text>')
    pose(n, 'bin', a + .1, .3, aR=-150, fR=-25, hd=-8); loop(n, 'bin', 'fR', a + .5, -25, -5, .2, 5); mouth(n, 'bin', a + .2, 2)
    js(f"tl.fromTo('#s{n}_bin',{{y:0}},{{y:-30,duration:.18,yoyo:true,repeat:1,ease:'sine.out'}},{a + .1:.2f});")
    loop(n, 'ba', 'hd', a + .6 * d, 0, 7, .35, 3); mouth(n, 'ba', a, 1)
    _p(n, 'q', a, .35); _fin(n, a, d, 'in'); return c, 'ph29'

@shot(20, 1.2)
def a20a(n, a, d):
    """Bà đứng cạnh phản quạt cho bé."""
    fan = '<g transform="translate(0 40) scale(.7)"><path d="M0 0 L-60 -110 Q0 -150 60 -110Z" fill="#f0d070" stroke="#8a6a14" stroke-width="6"/><path d="M0 0 L-24 -126 M0 0 L24 -126" stroke="#8a6a14" stroke-width="4"/></g>'
    c = _bed(n, 430) + G(n, 'zz', zzz(300, 620, 1.1)) + rig(n, 'ba', 'ba', 950, RY, 1.3, face=-1, holdR=fan)
    _flipi(n, 'bn', 430, 912); mouth(n, 'ba', a, 1)
    pose(n, 'ba', a + .1, .3, aL=6, fL=4, aR=-70, fR=-70)
    loop(n, 'ba', 'fR', a + .45, -70, -30, .22, max(4, int(d / .22)))
    bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d, 'in'); return c, 'chieu29'

EXEMPT_EXTRA = {'a8b'}
_NEW = ['a1a', 'a2a', 'a3a', 'a5b', 'a8b', 'a9b', 'a10a', 'a11a', 'a13a', 'a15a', 'a16a', 'a20a']
_DROP = {'s1a', 's1b', 's2a', 's2b', 's3b', 's5b', 's8b', 's9b', 's10a', 's10b', 's11a', 's11b', 's13a', 's13b', 's13c', 's15a', 's15b', 's15c', 's16a', 's16b', 's20a'}
_wt = {f.__name__: w for r, w, f, dy in SCENES}; _rw = {f.__name__: r for r, w, f, dy in SCENES}
_all = sorted([(_rw[nm], nm) for nm in _wt if (nm[:1] == 's' and nm[1:2].isdigit() and nm not in _DROP) or nm in _NEW], key=lambda t: (t[0], 0 if t[1][:1] == 's' else 1, t[1]))
PLAN = [(r, _wt[nm], nm, 0) for r, nm in _all]
import random as _random
_FN = {f.__name__: (f, dy) for r, w, f, dy in SCENES}
SCENES = []
for r, w, nm, pl in PLAN:
    f, dy = _FN[nm]
    SCENES.append((r, w, peeled(f) if pl else f, dy))

BGS = {**BGS_NEW, 'dawn': lambda n: bg_field(n, 'dawn'), 'dawn_nofield': lambda n: '<rect x="-300" y="-300" width="1680" height="2600" fill="#93b858"/>', 'dusk': lambda n: bg_field(n, 'dusk'),
       'street': bg_street, 'yard': bg_garden, 'yard_night': lambda n: bg_yard(n, True), 'room': bg_room, 'earth': bg_earth, 'night': bg_night, 'dark': bg_dark}


# ---------- diễn xuất ----------
# tên cảnh -> {chỉ số người: [(giây tương đối so với đầu cảnh, hành động, ...)]}
D = lambda r: round(REG[r + 1] - REG[r], 2)
MOODS = {
 's1a': {0: [(.2, 'walkto', 300, 1.6), (1.9, 'talk', 2)]},
 's1b': {0: [(.3, 'pat', 3), (1.6, 'talk', 2)]},
 's2a': {0: [(.2, 'yawn'), (1.4, 'surprise')], 1: [(.5, 'smile'), (1.8, 'talk', 3)]},
 's2b': {0: [(.2, 'yawn'), (1.2, 'talk', 2)]},
 's3a': {0: [(.3, 'smile'), (1.0, 'talk', 3)]},
 's3b': {0: [(.3, 'talk', 2)], 1: [(.5, 'nod', 2)]},
 's4b': {0: [(.3, 'sad'), (1.6, 'shiver', 3)]},
 's5a': {0: [(.3, 'think'), (1.4, 'talk', 2)], 1: [(.5, 'nod', 2)]},
 's6a': {0: [(.3, 'walkto', 250, 2.4)], 1: [(.3, 'walkto', -250, 2.4)]},
 's8b': {0: [(.3, 'shiver', 4), (2.0, 'sad')]},
 's9a': {0: [(.3, 'talk', 3)], 1: [(.5, 'nod', 2)]},
 's10a': {0: [(.3, 'smile'), (1.4, 'nod', 2)]},
 's10b': {0: [(.3, 'walkto', -300, 2.0)]},
 's11a': {0: [(.5, 'surprise')]},
 's11b': {0: [(.2, 'surprise'), (1.2, 'sad')], 1: [(.3, 'surprise'), (1.4, 'sad')]},
 's12a': {0: [(.3, 'think'), (1.4, 'shiver', 2)]},
 's12b': {0: [(.3, 'shiver', 4), (2.0, 'nod', 2)]},
 's13a': {0: [(.3, 'point', 'R', 2.4), (3.0, 'smile')]},
 's13b': {0: [(.3, 'walkto', -700, 2.4)]},
 's15a': {0: [(.3, 'pull'), (1.4, 'smile')]},
 's15b': {0: [(.3, 'press'), (1.5, 'smile')]},
 's16a': {0: [(.2, 'think'), (1.4, 'talk', 2)], 1: [(.5, 'smile'), (1.8, 'nod', 2)]},
 's16b': {0: [(.3, 'talk', 3), (2.0, 'smile')]},
 's19b': {0: [(.3, 'sleepy'), (1.5, 'breathe', 3)]},
 's20a': {0: [(.3, 'pat', 3), (2.0, 'smile')]},
 's20b': {0: [(.3, 'smile'), (1.6, 'nod', 2)]},
 's21b': {0: [(.3, 'smile'), (1.6, 'nod', 2)], 1: [(.5, 'hop', 2)], 2: [(.4, 'wave', 3)]},
 's23a': {0: [(.3, 'wave')], 1: [(.5, 'smile'), (.9, 'wave')]},
}
SITS = {}
MOODS.update({
 's2a': {0: [(.2, 'yawn'), (1.3, 'talk', 3)]},
 's2b': {0: [(.2, 'talk', 3)], 1: [(.6, 'smile'), (1.8, 'nod', 2)]},
 's3a': {0: [(.3, 'smile'), (.8, 'point', 'R', 2.4)]},
 's3b': {0: [(.3, 'nod', 3)]},
 's5b': {0: [(.3, 'think'), (1.4, 'talk', 3)]},
 's9a': {0: [(.3, 'talk', 3)]},
 's11b': {0: [(.2, 'surprise'), (1.2, 'hop', 2)], 1: [(.3, 'sad')]},
 's12b': {0: [(.3, 'shiver', 4)]},
 's14b': {0: [(.3, 'pull'), (1.6, 'smile')]},
 's16a': {0: [(.2, 'think'), (1.4, 'talk', 2)]},
 's16b': {0: [(.3, 'talk', 3), (2.0, 'smile')]},
 's19b': {0: [(.3, 'sleepy'), (1.5, 'breathe', 3)]},
 's22a': {0: [(.3, 'point', 'up', 2.0), (2.4, 'smile')], 1: [(.4, 'wave', 2), (2.0, 'smile')]},
 's23a': {0: [(.3, 'wave')], 1: [(.5, 'smile'), (.9, 'wave')]},
 's13c': {0: [(.2, 'smile'), (.9, 'nod', 2)]},
 's15c': {0: [(.2, 'smile'), (1.0, 'nod', 2)]},
 's18c': {0: [(.2, 'smile'), (.9, 'nod', 2)]},
})
SPECIFIC = {'shake', 'hug', 'hugarms', 'open', 'pat', 'point', 'stop', 'press', 'pull', 'shiver', 'cup', 'whisper', 'peek', 'yawn', 'beckon', 'rock', 'sleepy', 'breathe'}
_SITTING = set()
def _leg(uid, side, ang, t, dur=.17):
    if uid in _SITTING:
        js(f"tl.to('#{uid}_sit{side}',{{rotation:{ang},svgOrigin:'{-30 if side == 'L' else 30} -64',duration:{dur},ease:'none'}},{t:.2f});"); return
    js(f"tl.to('#{uid}_l{side}',{{rotation:{ang},svgOrigin:'{-30 if side == 'L' else 30} -110',duration:{dur},ease:'none'}},{t:.2f});")
def _arm(uid, side, ang, t, dur=.5, ease='power2.inOut'):
    P = _PCACHE[_KIND[uid]]; sx, sy = P['sh'][0 if side == 'L' else 1]
    js(f"tl.to('#{uid}_a{side}',{{rotation:{ang},svgOrigin:'{sx} {sy}',duration:{dur},ease:'{ease}'}},{t:.2f});")
def _head(uid, ang, t, dur=.5, y=0):
    P = _PCACHE[_KIND[uid]]
    js(f"tl.to('#{uid}_h',{{rotation:{ang},y:{y},svgOrigin:'0 {P['neck']}',duration:{dur},ease:'power2.inOut'}},{t:.2f});")
def _mouth(uid, kind, t):
    for k in ('m', 'ms', 'mf', 'mo'): js(f"tl.set('#{uid}_{k}',{{opacity:{1 if k == kind else 0}}},{t:.2f});")
def _brow(uid, y, t, dur=.3): js(f"tl.to('#{uid}_b',{{y:{y},duration:{dur}}},{t:.2f});")
def _torso(uid, t, **kw):
    props = ','.join(f"{k}:{v}" for k, v in kw.items() if k != 'dur')
    js(f"tl.to('#{uid}_t',{{{props},svgOrigin:'0 -6',duration:{kw.get('dur', .5)},ease:'power2.inOut'}},{t:.2f});")
_KIND = {}
def act(n, a, d, name):
    mood = MOODS.get(name, {})
    for k, (uid, kind, x, y, s) in enumerate(PEOPLE):
        _KIND[uid] = kind; P = _PCACHE[kind]
        # nhịp thở, đầu lắc nhẹ, chớp mắt
        T1 = 1.5 + .17 * k; T2 = 2.0 + .23 * k
        js(f"tl.fromTo('#{uid}_t',{{scaleY:.992}},{{scaleY:1.012,svgOrigin:'0 -6',duration:{T1:.2f},yoyo:true,repeat:{int(d / T1) + 1},ease:'sine.inOut'}},{a:.2f});")
        js(f"tl.fromTo('#{uid}_h',{{rotation:-1.6}},{{rotation:1.6,svgOrigin:'0 {P['neck']}',duration:{T2:.2f},yoyo:true,repeat:{int(d / T2) + 1},ease:'sine.inOut'}},{a + .1 * k:.2f});")
        t = a + .8 + .55 * k
        while t < a + d - .2:
            js(f"tl.to('#{uid}_e',{{scaleY:.08,svgOrigin:'0 {P['eyeY']}',duration:.07,yoyo:true,repeat:1}},{t:.2f});"); t += 3.1 + .35 * (k % 3)
        _rnd = _random.Random(sum(map(ord, name)) * 7 + k)
        if k in SITS.get(name, []):
            _SITTING.add(uid)
            js(f"tl.set('#{uid}_lL,#{uid}_lR',{{opacity:0}},{a:.2f});tl.set('#{uid}_stool,#{uid}_sit',{{opacity:1}},{a:.2f});")
        _cues = []
        for c in mood.get(k, []):
            if c[1] == 'hug': _cues += [(c[0], 'walkto', c[2], c[3]), (c[0] + c[3], 'hugarms')]
            else: _cues.append(c)
        _spec = any(c[1] in SPECIFIC for c in _cues)
        _walks = any(c[1] in ('walkin', 'walkto') for c in _cues)
        _oth = [p for j, p in enumerate(PEOPLE) if j != k]
        _px = min(_oth, key=lambda p: abs(p[2] - x))[2] if _oth else (0 if x > 540 else 1080)
        sg = 1 if _px > x else -1
        def TWD(a, tow=True):
            q = sg if tow else -sg
            return ('R', -a) if q > 0 else ('L', a)
        if not _walks:
            TW = 2.6 + .4 * k
            js(f"tl.fromTo('#{uid}',{{x:'-=9'}},{{x:'+=9',duration:{TW:.2f},yoyo:true,repeat:{int(d / TW) + 1},ease:'sine.inOut'}},{a:.2f});")
        tg = a + .7 + .45 * k
        while tg < a + d - 1.0 and not _spec:
            sd, an = ('L', _rnd.choice([20, 30, 40])) if _rnd.random() < .5 else ('R', -_rnd.choice([20, 30, 40]))
            _arm(uid, sd, an, tg, .4); _arm(uid, sd, 0, tg + .6, .5)
            if _rnd.random() < .5: _head(uid, _rnd.choice([-7, 7]), tg, .4); _head(uid, 0, tg + .7, .5)
            tg += 1.5 + _rnd.random() * .7
        for cue in _cues:
            ti = a + cue[0]; kindc = cue[1]
            if ti > a + d - .15: continue
            toward_left = x > 540   # furnace ở giữa: người bên phải đưa tay trái ra
            if kindc == 'smile': _mouth(uid, 'ms', ti); _brow(uid, -3, ti)
            elif kindc == 'sad': _mouth(uid, 'mf', ti); _head(uid, 6, ti, .7, 6); _torso(uid, ti, scaleY=.985, dur=.7)
            elif kindc == 'surprise':
                _mouth(uid, 'mo', ti); _brow(uid, -7, ti, .15); _head(uid, -5, ti, .25, -4); _torso(uid, ti, y=-10, dur=.2); _torso(uid, ti + .25, y=0, dur=.4)
                _arm(uid, 'L', 26, ti, .25); _arm(uid, 'R', -26, ti, .25)
            elif kindc == 'think': _head(uid, 8, ti, .6); _brow(uid, -4, ti); _mouth(uid, 'm', ti); _arm(uid, 'R' if x < 540 else 'L', (-22 if x < 540 else 22), ti, .6)
            elif kindc == 'offer':
                side, ang = ('L', 62) if toward_left else ('R', -62)
                _arm(uid, side, ang, ti, .55); _head(uid, 0, ti, .4, 4)
                if len(cue) > 2: _arm(uid, side, 0, ti + cue[2], .6)
            elif kindc == 'bow':
                for j in range(max(1, int(cue[2]) if len(cue) > 2 else 2)):
                    tj = ti + j * 1.5
                    _head(uid, 0, tj, .5, 16); _torso(uid, tj, scaleY=.96, dur=.5); _head(uid, 0, tj + .7, .6, 0); _torso(uid, tj + .7, scaleY=1, dur=.6)
                _arm(uid, 'L', -14, ti, .5); _arm(uid, 'R', 14, ti, .5)
            elif kindc == 'no':
                for j in range(3): _head(uid, 9 if j % 2 == 0 else -9, ti + j * .45, .22)
                _head(uid, 0, ti + 1.4, .3); _arm(uid, 'L', 24, ti, .3); _arm(uid, 'R', -24, ti, .3)
            elif kindc == 'hop':
                for j in range(int(cue[2]) if len(cue) > 2 else 3): _torso(uid, ti + j * .5, y=-14, dur=.2); _torso(uid, ti + j * .5 + .2, y=0, dur=.25)
                _mouth(uid, 'ms', ti); _arm(uid, 'L', 30, ti, .3); _arm(uid, 'R', -30, ti, .3)
            elif kindc == 'nod':
                for j in range(int(cue[2]) if len(cue) > 2 else 2): _head(uid, 0, ti + j * .8, .25, 10); _head(uid, 0, ti + j * .8 + .3, .3, 0)
            elif kindc == 'wave':
                _arm(uid, 'R', -125, ti, .45); _mouth(uid, 'ms', ti)
                for j in range(int(cue[2]) if len(cue) > 2 else 3): _arm(uid, 'R', -150, ti + .5 + j * .5, .25); _arm(uid, 'R', -105, ti + .75 + j * .5, .25)
            elif kindc == 'talk':
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _mouth(uid, 'mo', ti + j * .42); _mouth(uid, 'm', ti + j * .42 + .2)
            elif kindc == 'sob':
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _torso(uid, ti + j * .5, y=4, dur=.2); _torso(uid, ti + j * .5 + .2, y=0, dur=.3)
                _mouth(uid, 'mf', ti); _head(uid, 7, ti, .6, 8)
            elif kindc in ('walkin', 'walkto'):
                dx, dur = cue[2], cue[3]
                if kindc == 'walkin':
                    js(f"tl.from('#{uid}',{{x:{dx},duration:{dur},ease:'none'}},{ti:.2f});")
                    js(f"tl.from('#{uid}_s',{{scale:{SCALES[uid] * .94:.3f},svgOrigin:'0 0',duration:{dur},ease:'none'}},{ti:.2f});")
                else: js(f"tl.to('#{uid}',{{x:'+={dx}',duration:{dur},ease:'none'}},{ti:.2f});")
                for j in range(max(1, int(dur / .34))):
                    tj = ti + j * .34
                    _torso(uid, tj, y=-9, dur=.17); _torso(uid, tj + .17, y=0, dur=.17)
                    _arm(uid, 'L', 24 if j % 2 == 0 else -24, tj, .17, 'none'); _arm(uid, 'R', -24 if j % 2 == 0 else 24, tj, .17, 'none')
                    _leg(uid, 'L', 22 if j % 2 == 0 else -22, tj); _leg(uid, 'R', -22 if j % 2 == 0 else 22, tj)
                _arm(uid, 'L', 0, ti + dur, .3); _arm(uid, 'R', 0, ti + dur, .3); _leg(uid, 'L', 0, ti + dur, .2); _leg(uid, 'R', 0, ti + dur, .2)
            elif kindc == 'shrink': _head(uid, 0, ti, .4, 14); _torso(uid, ti, scaleY=.965, dur=.4); _mouth(uid, 'mf', ti)
            elif kindc == 'nose': _head(uid, -8, ti, .3, 2); _mouth(uid, 'mf', ti); _brow(uid, 3, ti); _arm(uid, 'R', 150, ti, .35)
            elif kindc == 'hugarms':
                s1, a1 = TWD(78); s2, a2 = TWD(52, False); _arm(uid, s1, a1, ti, .5); _arm(uid, s2, -a2 if False else (a1 * .6), ti, .5)
                _head(uid, 0, ti, .5, 8); _mouth(uid, 'ms', ti)
            elif kindc == 'open':
                s1, a1 = TWD(72); _arm(uid, s1, a1, ti, .5); s2, a2 = TWD(40, False); _arm(uid, s2, -a2, ti, .5); _mouth(uid, 'ms', ti)
            elif kindc == 'pat':
                s1, a1 = TWD(60); _arm(uid, s1, a1, ti, .4)
                for j in range(int(cue[2]) if len(cue) > 2 else 4):
                    _arm(uid, s1, a1 * 1.3, ti + .4 + j * .7, .3); _arm(uid, s1, a1 * .85, ti + .7 + j * .7, .35)
                    _torso(uid, ti + .4 + j * .7, y=-3, dur=.3); _torso(uid, ti + .7 + j * .7, y=0, dur=.35)
                _arm(uid, s1, 0, ti + .5 + (int(cue[2]) if len(cue) > 2 else 4) * .7, .5); _mouth(uid, 'ms', ti)
            elif kindc == 'point':
                dr = cue[2] if len(cue) > 2 else 'up'
                if dr == 'R': s1, a1 = 'R', -98
                elif dr == 'L': s1, a1 = 'L', 98
                else: s1, a1 = ('R', -135) if x < 540 else ('L', 135)
                _arm(uid, s1, a1, ti, .4); _head(uid, 6 if a1 < 0 else -6, ti, .4); _arm(uid, s1, 0, ti + (cue[3] if len(cue) > 3 else 1.6), .5); _head(uid, 0, ti + 1.7, .4)
            elif kindc == 'stop':
                s1, a1 = TWD(105); _arm(uid, s1, a1, ti, .35)
                for j in range(3): _head(uid, 8 if j % 2 == 0 else -8, ti + .2 + j * .45, .22)
                _head(uid, 0, ti + 1.5, .3); _arm(uid, s1, 0, ti + 1.8, .5)
            elif kindc == 'press':
                for j in range(int(cue[2]) if len(cue) > 2 else 3):
                    tj = ti + j * 1.0
                    _arm(uid, 'L', 48, tj, .4); _arm(uid, 'R', -48, tj, .4); _arm(uid, 'L', 82, tj + .45, .45); _arm(uid, 'R', -82, tj + .45, .45)
                    _torso(uid, tj + .45, scaleY=.985, dur=.4); _torso(uid, tj, scaleY=1, dur=.4); _head(uid, 0, tj + .45, .4, 4); _head(uid, 0, tj, .3, 0)
                _arm(uid, 'L', 0, ti + (int(cue[2]) if len(cue) > 2 else 3) * 1.0 + .3, .5); _arm(uid, 'R', 0, ti + (int(cue[2]) if len(cue) > 2 else 3) * 1.0 + .3, .5)
            elif kindc == 'pull':
                s1, a1 = ('R', -88) if x < 540 else ('L', 88)
                _arm(uid, s1, a1, ti, .35); _head(uid, 0, ti, .3, 6)
                for j in range(int(cue[2]) if len(cue) > 2 else 3):
                    tj = ti + .45 + j * .8
                    _arm(uid, s1, a1 * .62, tj, .3); _torso(uid, tj, y=3, scaleY=.975, dur=.3); _arm(uid, s1, a1, tj + .4, .3); _torso(uid, tj + .4, y=0, scaleY=1, dur=.3)
                _arm(uid, s1, 0, ti + .5 + (int(cue[2]) if len(cue) > 2 else 3) * .8, .5)
            elif kindc == 'shiver':
                for j in range(int(cue[2]) if len(cue) > 2 else 8):
                    _torso(uid, ti + j * .13, x=(4 if j % 2 == 0 else -4), dur=.06); _head(uid, 3 if j % 2 == 0 else -3, ti + j * .13, .06)
                _torso(uid, ti + (int(cue[2]) if len(cue) > 2 else 8) * .13, x=0, dur=.1); _mouth(uid, 'mf', ti); _arm(uid, 'L', 30, ti, .3); _arm(uid, 'R', -30, ti, .3)
            elif kindc == 'cup':
                s1, a1 = ('R', 152) if x < 540 else ('L', -152)
                _arm(uid, s1, a1, ti, .4); _head(uid, 9 if x < 540 else -9, ti, .4); _brow(uid, -3, ti)
                _arm(uid, s1, 0, ti + (cue[2] if len(cue) > 2 else 2.0), .5); _head(uid, 0, ti + (cue[2] if len(cue) > 2 else 2.0), .4)
            elif kindc == 'whisper':
                s1, a1 = ('R', 150) if x < 540 else ('L', -150)
                _arm(uid, s1, a1, ti, .35); _head(uid, 8 * sg * (1 if x < 540 else -1) * -1, ti, .35)
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _mouth(uid, 'mo', ti + .3 + j * .4); _mouth(uid, 'm', ti + .5 + j * .4)
                _arm(uid, s1, 0, ti + .6 + (int(cue[2]) if len(cue) > 2 else 4) * .4, .5); _head(uid, 0, ti + .6 + (int(cue[2]) if len(cue) > 2 else 4) * .4, .4)
            elif kindc == 'peek':
                _head(uid, 10 * sg * -1, ti, .5, 3); _torso(uid, ti, x=10 * sg, dur=.5); _brow(uid, -5, ti)
                _head(uid, 0, ti + (cue[2] if len(cue) > 2 else 2.0), .5); _torso(uid, ti + (cue[2] if len(cue) > 2 else 2.0), x=0, dur=.5)
            elif kindc == 'yawn':
                s1, a1 = ('R', 150) if x < 540 else ('L', -150)
                _mouth(uid, 'mo', ti); _arm(uid, s1, a1, ti, .5); _head(uid, -6, ti, .5, -2); _torso(uid, ti, scaleY=1.03, dur=.6)
                _mouth(uid, 'm', ti + 1.3); _arm(uid, s1, 0, ti + 1.3, .5); _head(uid, 0, ti + 1.3, .5); _torso(uid, ti + 1.3, scaleY=1, dur=.5)
            elif kindc == 'beckon':
                s1, a1 = TWD(118); _arm(uid, s1, a1, ti, .4); _mouth(uid, 'ms', ti)
                for j in range(int(cue[2]) if len(cue) > 2 else 3): _arm(uid, s1, a1 * 1.22, ti + .5 + j * .5, .22); _arm(uid, s1, a1 * .9, ti + .72 + j * .5, .22)
                _arm(uid, s1, 0, ti + .6 + (int(cue[2]) if len(cue) > 2 else 3) * .5, .5)
            elif kindc == 'rock':
                for j in range(int(cue[2]) if len(cue) > 2 else 4):
                    tj = ti + j * 1.2
                    _torso(uid, tj, x=12, dur=.6); _head(uid, 4, tj, .6); _torso(uid, tj + .6, x=-12, dur=.6); _head(uid, -4, tj + .6, .6)
                _torso(uid, ti + (int(cue[2]) if len(cue) > 2 else 4) * 1.2, x=0, dur=.4)
                s1, a1 = TWD(58); _arm(uid, s1, a1, ti, .4)
                for j in range(int((cue[2] if len(cue) > 2 else 4) * 1.2 / .6)): _arm(uid, s1, a1 * (1.25 if j % 2 == 0 else .85), ti + .4 + j * .6, .3)
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _mouth(uid, 'mo', ti + j * 1.2 + .2); _mouth(uid, 'ms', ti + j * 1.2 + .8)
            elif kindc == 'sleepy':
                _head(uid, 16 * (1 if x < 540 else -1), ti, .9, 10); _torso(uid, ti, scaleY=.97, dur=.9); _mouth(uid, 'ms', ti)
                js(f"tl.to('#{uid}_e',{{scaleY:.08,svgOrigin:'0 {P['eyeY']}',duration:.3}},{ti + .3:.2f});")
            elif kindc == 'breathe':
                for j in range(int(cue[2]) if len(cue) > 2 else 2):
                    tj = ti + j * 2.0
                    _arm(uid, 'L', 22, tj, .9); _arm(uid, 'R', -22, tj, .9); _torso(uid, tj, scaleY=1.04, dur=.9); _head(uid, 0, tj, .9, -3)
                    _arm(uid, 'L', 4, tj + 1.0, .9); _arm(uid, 'R', -4, tj + 1.0, .9); _torso(uid, tj + 1.0, scaleY=.99, dur=.9); _head(uid, 0, tj + 1.0, .9, 2)
            elif kindc == 'shake':
                tj = ti; j = 0
                while tj < min(ti + cue[2], a + d - .1):
                    _leg(uid, 'L', 22 if j % 2 == 0 else -4, tj, .1); _leg(uid, 'R', -4 if j % 2 == 0 else 22, tj, .1); _torso(uid, tj, y=(-6 if j % 2 == 0 else 0), dur=.1)
                    tj += .2; j += 1
                _leg(uid, 'L', 0, tj, .15); _leg(uid, 'R', 0, tj, .15); _torso(uid, tj, y=0, dur=.15)
            elif kindc == 'lie': pass
    if PEOPLE and not mood and os.environ.get('NX_LIST'): print('NOMOOD', name, [(p[1], p[2]) for p in PEOPLE])
    elif PEOPLE and os.environ.get('NX_LIST'): print('MOOD', name, [(p[1], p[2]) for p in PEOPLE])

# ---------- ghép ----------
EXEMPT = set(globals().get('EXEMPT_EXTRA', set())) | {'s0_','s13c','s15c','s18c','s2a','s2b','s3a','s3b','s5b','s6a','s9a','s12b','s14b','s16a','s16b','s17a','s17b','s19b'}
from popw import POPW
def popwords(n, a, d, name, ex):
    o = ''
    for i, (t0, text, col, rot, py) in enumerate(POPW.get(name.removesuffix('_p'), [])):
        t0 = min(t0, max(.3, d - .5)); y = py if py else (640 if ex else 330); sz = 120 if len(text) < 11 else 100
        rays = ''.join(f'<path d="M540 {y-40} L{540+int(560*__import__("math").cos(k*.5236))} {y-40+int(300*__import__("math").sin(k*.5236))}" stroke="#fff" stroke-width="10" opacity=".28" stroke-linecap="round"/>' for k in range(12))
        o += f'<g transform="rotate({rot} 540 {y})"><g id="s{n}_pw{i}">{rays}{txt(540, y, text, sz, col)}</g></g>'
        js(f"gsap.set('#s{n}_pw{i}',{{opacity:0}});tl.fromTo('#s{n}_pw{i}',{{scale:.2,opacity:0,svgOrigin:'540 {y}'}},{{scale:1,opacity:1,duration:.34,ease:'back.out(3)'}},{a+t0:.2f});tl.to('#s{n}_pw{i}',{{scale:1.07,svgOrigin:'540 {y}',duration:.3,yoyo:true,repeat:{max(1,int((d-t0)/.3))},ease:'sine.inOut'}},{a+t0+.4:.2f});")
    return o
def build():
    SCENES.sort(key=lambda t_: t_[0])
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
        _ex = getattr(f, '__name__', '') in EXEMPT
        globals()['ZOOM_ON'] = not _ex
        PEOPLE.clear(); content, bgk = f(n, a, d)
        content += popwords(n, a, d, getattr(f, '__name__', ''), _ex)
        act(n, a, d, getattr(f, '__name__', '').removesuffix('_p'))
        content += ''.join(f'<circle class="s{n}_mt" cx="{rnd.randint(60,1020)}" cy="{rnd.randint(520,1000)}" r="{rnd.choice([2,3,4,5])}" fill="#ffe9a8" opacity=".{rnd.randint(2,5)}"/>' for _ in range(14))
        js(f"tl.to('.s{n}_mt',{{y:-300,x:'+=26',duration:{d+.4:.2f},ease:'none',stagger:.05}},{max(0,a-.2):.2f});")
        js(f"if(document.getElementById('s{n}_far'))tl.fromTo('#s{n}_far',{{x:14}},{{x:-24,duration:{d+.3:.2f},ease:'none'}},{max(0,a-.1):.2f});if(document.getElementById('s{n}_near'))tl.fromTo('#s{n}_near',{{x:-8}},{{x:10,duration:{d+.3:.2f},ease:'none'}},{max(0,a-.1):.2f});")
        if f'id="s{n}_gh"' in content: js(f"tl.to('#s{n}_gh',{{y:-14,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});")
        bgsvg = BGS[bgk if bgk != 'dawn_nofield' else 'dawn_nofield'](n)
        if bgk == 'yard': garden_anim(n, a, d)
        if bgk in ('hien', 'dong_n', 'dong_d', 'dong_m'): night_anim(n, a, d, bgk)
        if bgk in ('ph29', 'cua29', 'bep29', 'goc29', 'dem29', 'pho29', 'hien29', 'ky29', 'chieu29', 'plan29'): bg_anim20(n, a, d, bgk); amb29(n, a, d, bgk)
        if bgk == 'dawn_nofield': bgsvg = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDawn)"/>{cloud(300,200,1.2,.5)}</g><g id="s{n}_near">' + field_rows(300, 8, 6, 1.0) + '</g>'
        ZT_ = 'translate(0,0)' if _ex else f'translate({540*(1-ZS):.1f},{1500-1040*ZS:.1f}) scale({ZS})'
        sA = max(0, a - .14); sD = round(d + (.48 if a > 0 else .34), 2)
        if a + d >= TOTAL - .05: sD = round(TOTAL - sA, 2)
        htmls.append(f'''  <div id="s{n}" class="scene clip" data-start="{sA:.2f}" data-duration="{sD:.2f}" data-track-index="{n % 2}">
    <svg viewBox="0 0 1080 1920"><g transform="{ZT_}"><g id="s{n}_cam">{bgsvg}<g transform="translate(0,{dy})">{fix(content)}</g></g></g></svg>
  </div>''')
        newrow = (k == 0) or plan[k-1][0] != r
        js(f"tl.set('#s{n}',{{opacity:{1 if a==0 else 0}}},0);")
        if a > 0:
            st = a - .14
            if newrow:
                js(f"tl.fromTo('#s{n}',{{opacity:0,scale:1.3,filter:'blur(9px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.34,ease:'power2.out'}},{st:.2f});")
            else:
                js(f"tl.fromTo('#s{n}',{{opacity:0,scale:1.07,filter:'blur(3px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.26,ease:'power2.out'}},{st:.2f});")
        if a + d < TOTAL - .05:
            js(f"tl.to('#s{n}',{{scale:1.1,duration:.3,ease:'power1.in'}},{a+d-.16:.2f});tl.set('#s{n}',{{opacity:0}},{a+d+.2:.2f});")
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

js("gsap.set('#wipe',{skewX:-12,x:-1400});")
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
  #wipe{{position:absolute;top:-100px;left:0;width:420px;height:2120px;z-index:30;opacity:0;pointer-events:none;background:linear-gradient(90deg,rgba(255,236,190,0),rgba(255,226,150,.85) 45%,rgba(255,255,255,.95) 55%,rgba(255,226,150,0))}}
  .scene svg{{position:absolute;inset:0;width:1080px;height:1920px}}
  #vig{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 42%,rgba(30,8,4,0) 48%,rgba(30,8,4,.5) 100%)}}
  #grain{{position:absolute;inset:0;pointer-events:none;opacity:.08;mix-blend-mode:overlay;background-size:220px;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='4'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}}
  #title{{position:absolute;left:40px;right:40px;top:36px;text-align:center;font-family:"Noto Sans",sans-serif;font-weight:900;color:#fff3d6;text-shadow:-5px -5px 0 #2a0c08,5px -5px 0 #2a0c08,-5px 5px 0 #2a0c08,5px 5px 0 #2a0c08,0 10px 24px rgba(0,0,0,.6)}}
  #title .t1{{font-size:54px;line-height:1.2;white-space:nowrap}}#title .t2{{font-size:54px;line-height:1.15;color:#ffd24a;white-space:nowrap}}
  #warm{{position:absolute;inset:0;pointer-events:none;background:rgba(255,170,70,.05)}}
  #caps{{position:absolute;left:120px;right:300px;top:1100px;height:200px}}
  .chunk{{position:absolute;left:0;right:0;top:0;text-align:center;opacity:0;font-weight:800;font-size:64px;line-height:1.24;color:var(--ink)}}
  .w{{display:inline-block;margin:0 .16em;color:#d9ceb4;text-shadow:-4px -4px 0 #140604,4px -4px 0 #140604,-4px 4px 0 #140604,4px 4px 0 #140604,0 6px 14px rgba(0,0,0,.75)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>
  <audio id="voice" src="assets/voice.mp3" data-start="{LEAD}" data-duration="{TOTAL - LEAD:.2f}" data-track-index="9" data-volume="1"></audio>
  <audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
{chr(10).join(htmls)}
  <div id="wipe"></div>
  <div id="warm"></div><div id="vig"></div><div id="grain"></div>
  <div id="title" class="clip" data-start="0" data-duration="2.6" data-track-index="6"><div class="t1">Nằm chân ra cửa</div><div class="t2">Vì sao ông bà dặn không nên?</div></div>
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
