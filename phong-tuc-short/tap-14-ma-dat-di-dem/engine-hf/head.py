#!/usr/bin/env python3
# Sinh composition HyperFrames cho tập 10 tên xấu (hướng B) từ mốc từ của giọng đọc.
import json, re, difflib, math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ASR = sys.argv[1] if len(sys.argv) > 1 else ''
LEAD = 0.5
ROWS = [
 "Có người đi đêm về, không say rượu, vậy mà sáng ra lại thấy ngồi giữa bụi tre gai, người không xước một vết.",
 "Người làng bảo, đó là ma dắt.",
 "Tối nay mất điện, mẹ lại về muộn, bé ngồi ngoài hiên với bà, nghe chuyện mà rụt cả cổ.",
 "Bà thắp ngọn đèn lên, kể tiếp.",
 "Người ta kể, ai bị ma dắt thì thấy mình ngồi giữa bụi rậm, miệng còn dính đất.",
 "Có khi cả làng cầm đuốc đi qua bụi tre mấy lần mà không ai thấy.",
 "Bé hỏi, vậy có cách nào gọi người ấy tỉnh lại không bà?",
 "Bà bảo, người xưa truyền nhau một cách nghe lạ lắm, lấy nước tiểu của chính mình rửa mặt, là tỉnh ra thấy đường.",
 "Bé bịt mũi, ôi, bà ơi!",
 "Bà cười, bảo bà chỉ kể lại lời người xưa, chứ không bảo bé làm theo.",
 "Còn đi đêm thì nắm hai ngón cái vào lòng bàn tay, không mở miệng, để tránh bị ma dắt.",
 "Mẹ về tới, đứng nghe một lúc, rồi cười, bảo chuyện đi lạc còn một lời giải khác nữa.",
 "Có nhóm nhà nghiên cứu cho người đi bộ nhiều giờ ngoài rừng và bãi hoang, gắn máy định vị theo dõi từng bước.",
 "Hễ còn thấy mặt trời hay mặt trăng thì họ đi khá thẳng.",
 "Cứ mây che hết ánh sáng là họ đi vòng tròn, mà không hề hay biết.",
 "Đêm tối thì chẳng có mặt trời, cũng chẳng có mốc nào để nhìn.",
 "Bé hỏi, vậy sao người xưa lại gọi là ma dắt?",
 "Mẹ bảo, người ta vẫn dùng chữ ma đưa, ma dắt để giải thích chuyện lạc đường giữa đêm hay giữa rừng.",
 "Mẹ dặn, đi đêm mà thấy mình lạc, thì dừng lại trước, đừng cố chạy.",
 "Đứng yên cho bình tĩnh, rồi chọn một mốc cố định, như cây to hay ánh đèn, và đi thẳng về phía ấy.",
 "Có điện thoại thì mở định vị, gọi người nhà ra đón.",
 "Bà gật gù, đưa cho bé cây đèn pin của bà.",
 "Đúng lúc ấy, đèn ngoài ngõ sáng bừng, điện đã có lại.",
 "Bé nắm tay bà vào nhà, vừa đi vừa nghĩ, thì ra giữa đêm, có mốc để nhìn là quý lắm.",
 "Quê bạn có chuyện đi đêm nào được kể lại không?",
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
