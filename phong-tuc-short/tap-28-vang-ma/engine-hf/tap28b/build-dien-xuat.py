#!/usr/bin/env python3
# Sinh composition HyperFrames cho tập 25 (hướng B) từ mốc từ của giọng đọc.
import json, re, difflib, math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ASR = sys.argv[1] if len(sys.argv) > 1 else ''
LEAD = 0.5
ROWS = [
 "Trước cửa một tiệm đồ mã có chiếc xe hơi bằng giấy, đỏ bóng, đủ đèn, đủ bánh.",
 "Có người cầm que diêm bước lại gần.",
 "Ai đã nghĩ ra việc đốt cả một chiếc xe thế này?",
 "Nghe nhiều nhất là chuyện người làm giấy bán mãi không được.",
 "Ông bèn giả chết, nằm vào quan tài, để người nhà ngồi bên đốt giấy.",
 "Rồi ông \"sống lại\", bảo giấy đốt ở trần sẽ thành tiền ở cõi âm.",
 "Hay thật, nhưng đó chỉ là chuyện kể cho vui, không phải sử.",
 "Bóc lớp ấy ra, một cuốn sách ghi phong tục từ hơn một trăm năm trước tả đồ mã khá kỹ.",
 "Mùng bốn Tết thì hóa vàng.",
 "Ngày ấy xấu hay chạm tuổi chủ nhà thì hóa muộn hơn, có nhà để đến mùng bảy.",
 "Rằm tháng bảy, nhiều nhà mua vàng mã cúng gia tiên.",
 "Đám tang có hai kỳ đốt mã, kỳ đầu gọi là mã biếu, kỳ sau là mã dâng cho người mất dùng.",
 "Đồ mã khi ấy đã đủ thứ, từ chăn màn, quần áo, hòm xiểng, mâm bát, đến cả con chó, con mèo.",
 "Có nhà sắm đồ mã tốn đến vài trăm đồng bạc, nghĩa là từ hơn một trăm năm trước đã có nhà sắm đồ mã khá lớn.",
 "Bóc tiếp là một trang sử cũ, chép về một viên quan coi việc tế lễ trong triều.",
 "Mỗi lần cầu đảo, ông có khi đốt tiền giấy để cầu phúc.",
 "Điều đáng để ý là người viết sử không khen, còn ghi rằng việc ấy gần với đồng cốt.",
 "Cùng thời ấy có bài thơ nhắc rằng tiền giấy phải có lửa mới tới được cõi chết.",
 "Nhưng sách chỉ chép một viên quan đốt giấy trong lễ cúng, không chép ông là người nghĩ ra việc này.",
 "Bóc thêm một lớp, nhiều nhà nghiên cứu cho rằng tiền giấy dùng để cúng còn có từ trước cả những trang sử ấy.",
 "Người xưa tin người đã khuất vẫn cần của cải ở cõi bên kia, dân gian gọi là \"trần sao, âm vậy\".",
 "Thuở đầu, họ cho vật thật đi theo người đi trước, có khi là tiền.",
 "Về sau có đồ gốm, đồ gỗ, hình nhân làm thay, vì đồ làm thay thì đỡ tốn hơn đồ thật.",
 "Rồi giấy xuất hiện.",
 "Giấy nhẹ, rẻ, cắt ra dễ, lại đốt được.",
 "Ở tận đáy là những món đồ thật.",
 "Lúc đầu, đồ giấy thay cho đồ thật, tức là bớt của đi.",
 "Về sau, có nhà bày ra ngày một nhiều, từ tiền đến nhà, đến cả xe hơi.",
 "Có người coi đó là lòng thành, là nếp quen của nhà mình.",
 "Có người lại thấy tốn kém và nhiều khói bụi.",
 "Còn bao nhiêu là đủ thì mỗi nhà tự chọn.",
 "Nhà bạn hóa vàng vào ngày nào, và đốt những gì?",
 "Bao nhiêu là đủ theo bạn?",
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
    out += f'<rect x="450" y="780" width="180" height="260" fill="#3a1e10" stroke="{edge}" stroke-width="6"/><path d="M540 780 v260" stroke="{edge}" stroke-width="4"/><circle cx="520" cy="920" r="8" fill="#ffd24a"/><circle cx="560" cy="920" r="8" fill="#ffd24a"/>'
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

# ===== cảnh =====
# 0 Có một giai thoại...
@shot(0, 1.0)
def s_story_book(n, a, d):
    c = G(n, 'bk', U('bookO', 540, 960, 2.6))
    c += ''.join(f'<path class="s{n}_sp" d="M{x} {y} l8 -22 l8 22 l22 8 l-22 8 l-8 22 l-8 -22 l-22 -8z" fill="#fff3c4"/>' for x, y in [(210, 620), (840, 560), (330, 480), (720, 700), (540, 420)])
    js(f"tl.from('#s{n}_bk',{{opacity:0,y:60,duration:.7,ease:'power2.out'}},{a+.1:.2f});tl.fromTo('.s{n}_sp',{{opacity:.1}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))},stagger:.12}},{a+.5:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dusk'
@shot(0, 1.2)
def s_stall(n, a, d):
    c = '<rect x="520" y="900" width="440" height="30" rx="6" fill="#7a4a24" stroke="#3a1a0c" stroke-width="5"/><rect x="540" y="930" width="24" height="120" fill="#6a3a1c"/><rect x="916" y="930" width="24" height="120" fill="#6a3a1c"/>'
    c += G(n, 'pp', ''.join(U('paperM', 580 + (k % 4) * 90, 900 - (k // 4) * 18, .9) for k in range(8)))
    c += G(n, 'tho', U('tho', 300, 1040, 1.5))
    c += txt(300, 560, '…', 150, '#fff3d6')
    js(f"tl.from('#s{n}_pp',{{opacity:0,y:30,duration:.5}},{a+.2:.2f});tl.to('#s{n}_tho',{{y:-8,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))},ease:'sine.inOut'}},{a:.2f});")
    cam(n, a, d, 'panR', '540 800'); return c, 'street'

# 1 Ông bèn giả chết
def coffin_scene(n, a, d, rise=False):
    c = '<path d="M-200 0 L-176 -96 L176 -96 L200 0Z" fill="#6a3a1c" stroke="#3a1a0c" stroke-width="6"/>'
    cof = f'<g transform="translate(540,1330)">'
    cof += f'<g id="s{n}_th" ><g transform="translate(0,0)">{U("tho", -90, -50, 1.0)}</g></g>'
    cof += '<path d="M-200 0 L-176 -96 L176 -96 L200 0Z" fill="#6a3a1c" stroke="#3a1a0c" stroke-width="6"/><path d="M-170 -30 L170 -30" stroke="#8a5a30" stroke-width="5"/><path d="M-186 -60 L186 -60" stroke="#8a5a30" stroke-width="3" opacity=".6"/></g>'
    return cof
@shot(1, 1.2, dy=-290)
def s_coffin(n, a, d):
    c = f'<g transform="translate(540,1330)"><g id="s{n}_head"><circle cx="-100" cy="-146" r="38" fill="#e0b88c" stroke="#3a1a0c" stroke-width="4"/><path d="M-138 -154 Q-136 -196 -100 -196 Q-64 -196 -62 -154 Q-80 -172 -100 -170 Q-120 -172 -138 -154Z" fill="#1c1410"/><path d="M-118 -146 q8 6 16 0 M-94 -146 q8 6 16 0" stroke="#2a1a10" stroke-width="3" fill="none"/></g>'
    c += '<path d="M-220 0 L-190 -110 L190 -110 L220 0Z" fill="#6a3a1c" stroke="#3a1a0c" stroke-width="6"/><path d="M-196 -40 L196 -40" stroke="#8a5a30" stroke-width="5"/><path d="M-206 -76 L206 -76" stroke="#8a5a30" stroke-width="3" opacity=".6"/></g>'
    c += G(n, 'm1', U('manW', 160, 1330, 1.3)) + G(n, 'm2', U('manW', 920, 1330, 1.3))
    c += furnace(n, 160, 1330, .9) if False else ''
    c += furnace(n, 790, 1330, 1.1)
    js(f"tl.from('#s{n}_m1',{{opacity:0,x:-40,duration:.5}},{a+.3:.2f});tl.from('#s{n}_m2',{{opacity:0,x:40,duration:.5}},{a+.5:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'
@shot(1, 1.0, dy=-290)
def s_burn_paper(n, a, d):
    c = furnace(n, 540, 1330, 1.7) + sheets(n, 'pp', [440, 540, 640, 490, 590], 1130, .6)
    c += G(n, 'm1', U('manW', 190, 1330, 1.5)) + G(n, 'm2', U('manW', 900, 1330, 1.5))
    rising(n, 'pp', [], 0, a + .3, 380, 1.6, .3)
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'

# 2 sống lại
@shot(2, 1.0, dy=-290)
def s_alive(n, a, d):
    c = G(n, 'th', U('tho', 540, 1300, 1.5))
    c += '<g transform="translate(540,1330)"><path d="M-240 0 L-206 -100 L206 -100 L240 0Z" fill="#6a3a1c" stroke="#3a1a0c" stroke-width="6"/><path d="M-214 -40 L214 -40" stroke="#8a5a30" stroke-width="5"/></g>'
    c += G(n, 'm1', U('manW', 150, 1330, 1.3)) + G(n, 'm2', U('manW', 930, 1330, 1.3))
    c += furnace(n, 780, 1330, .8)
    c += ''.join(f'<g class="s{n}_cn" opacity="0">{U("coinG", 440 + k * 100, 760, 1.0)}</g>' for k in range(3))
    js(f"tl.from('#s{n}_th',{{y:200,duration:.5,ease:'back.out(2)'}},{a+.4:.2f});tl.to('#s{n}_m1',{{x:-40,duration:.25}},{a+.8:.2f});tl.to('#s{n}_m2',{{x:40,duration:.25}},{a+.8:.2f});tl.fromTo('.s{n}_cn',{{y:80,opacity:0}},{{y:-60,opacity:1,duration:.6,stagger:.2}},{a+d*.5:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'

# 3 sách cũ chép khác hẳn
@shot(3, 1.0)
def s_old_book(n, a, d):
    c = '<polygon points="300,0 780,0 1000,1100 80,1100" fill="url(#gBeam)" opacity=".6"/>'
    c += G(n, 'bk', U('bookO', 540, 980, 2.8))
    c += txt(540, 420, '≠', 200, '#ffd24a', f' id="s{n}_ne"')
    js(f"tl.from('#s{n}_bk',{{opacity:0,scale:.8,svgOrigin:'540 840',duration:.6,ease:'power2.out'}},{a:.2f});tl.from('#s{n}_ne',{{opacity:0,duration:.4}},{a+d*.55:.2f});")
    cam(n, a, d, 'in', '540 840'); return c, 'dark'
# 4 Vậy tục này bắt đầu từ đâu?
@shot(4, 1.0, dy=-290)
def s_q_burn(n, a, d):
    c = furnace(n, 540, 1330, 1.9) + sheets(n, 'pp', [460, 540, 620], 1100, .6) + txt(540, 640, '?', 330, '#ffd24a', f' id="s{n}_q"')
    rising(n, 'pp', [], 0, a + .1, 300, 1.4, .35)
    js(f"tl.from('#s{n}_q',{{opacity:0,y:40,duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'out', '540 900'); return c, 'room'

# 5 trần sao âm vậy
@shot(5, 1.0)
def s_two_worlds(n, a, d):
    c = '<rect x="-300" y="720" width="1680" height="1400" fill="url(#gNight)"/><rect x="-300" y="700" width="1680" height="40" fill="#6a4020"/><rect x="-300" y="696" width="1680" height="14" fill="#5f8a3a"/>'
    c += hut(540, 700, 2.2) + G(n, 'low', f'<g transform="translate(0,1440) scale(1,-1)" opacity=".75">{hut(540, 700, 2.2)}</g>')
    c += U('manO', 290, 700, 1.0)
    c += G(n, 'gh', U('ghostF', 300, 1230, 1.0, ' opacity=".7"'))
    c += txt(900, 640, 'TRẦN', 56, '#7a3a24') + txt(900, 1330, 'ÂM', 56, '#cfd6ff')
    js(f"tl.from('#s{n}_low',{{opacity:0,duration:.8}},{a+.5:.2f});tl.from('#s{n}_gh',{{opacity:0,duration:.8}},{a+1.2:.2f});")
    cam(n, a, d, 'in', '540 900'); return c, 'dawn'
# 6 vật thật đi theo
@shot(6, 1.0)
def s_pit(n, a, d):
    c = '<rect x="260" y="440" width="560" height="560" fill="#24120a" stroke="#4a2a14" stroke-width="6"/>'
    c += G(n, 'mn', U('manW', 130, 440, .8) + U('manW', 950, 440, .8))
    its = [('drumB', 380, 940, 1.0), ('coinG', 520, 960, 1.6), ('vase', 660, 940, 1.0), ('coinG', 590, 880, 1.4), ('bellB', 440, 870, 1.0), ('coinG', 700, 860, 1.5)]
    for k, (i, x, y, s) in enumerate(its):
        c += G(n, f'i{k}', U(i, x, y, s))
        js(f"tl.from('#s{n}_i{k}',{{y:-640,duration:.55,ease:'bounce.out'}},{a+.3+k*d*.11:.2f});")
    cam(n, a, d, 'in', '540 700'); return c, 'earth'
# 7 đồ gốm, gỗ, hình nhân
@shot(7, 1.0, dy=-290)
def s_subs(n, a, d):
    its = [('pot', 200, 1.7), ('horseW', 400, 1.6), ('figN', 590, 1.7), ('figN', 700, 1.5), ('pot', 880, 1.4)]
    c = ''.join(G(n, f'i{k}', U(i, x, 1330, s)) for k, (i, x, s) in enumerate(its))
    for k in range(len(its)): pop(n, f'i{k}', a + .3 + k * d * .17)
    cam(n, a, d, 'panR', '540 1000'); return c, 'room'
# 8 đỡ tốn hơn
@shot(8, 1.0)
def s_cost(n, a, d):
    c = '<rect x="200" y="1030" width="680" height="8" fill="#6b3a1c"/>'
    c += G(n, 'hi', ''.join(U('barG', 330, 1030 - k * 52, 1.5) for k in range(6)))
    c += G(n, 'lo', U('pot', 760, 1030, 1.6))
    c += G(n, 'ar', '<path d="M760 560 L760 760 M700 710 L760 780 L820 710" stroke="#59b36a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    js(f"tl.from('#s{n}_hi',{{opacity:0,y:60,duration:.6}},{a+.2:.2f});tl.from('#s{n}_lo',{{opacity:0,y:40,duration:.5}},{a+d*.4:.2f});tl.from('#s{n}_ar',{{opacity:0,y:-40,duration:.5}},{a+d*.6:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 9 Rồi giấy xuất hiện
@shot(9, 1.0)
def s_paper_fall(n, a, d):
    c = '<polygon points="380,0 700,0 900,1100 180,1100" fill="url(#gBeam)" opacity=".7"/>' + G(n, 'pp', U('paperM', 540, 1000, 2.6))
    js(f"tl.from('#s{n}_pp',{{y:-900,rotation:-14,svgOrigin:'540 800',duration:{d*.8:.2f},ease:'sine.out'}},{a:.2f});tl.to('#s{n}_pp',{{rotation:5,duration:{d*.2:.2f}}},{a+d*.8:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 10 Giấy nhẹ, rẻ, cắt dễ, đốt được
@shot(10, 1.0)
def s_paper_traits(n, a, d):
    c = '<polygon points="380,0 700,0 900,1100 180,1100" fill="url(#gBeam)" opacity=".5"/>'
    c += G(n, 'p1', U('paperM', 540, 960, 2.2)) + G(n, 'p2', U('ingotP', 540, 960, 3.0), ' opacity="0"')
    c += f'<g id="s{n}_sc" opacity="0"><path d="M300 640 L780 940 M780 640 L300 940" stroke="#e8e8f0" stroke-width="14" stroke-linecap="round"/></g>'
    c += f'<g transform="translate(700,930)"><ellipse class="s{n}_fl" cx="0" cy="-10" rx="30" ry="64" fill="#ffb347" opacity="0" id="s{n}_f1"/><ellipse class="s{n}_fl" cx="0" cy="0" rx="14" ry="34" fill="#fff0b0" opacity="0" id="s{n}_f2"/></g>'
    js(f"tl.to('#s{n}_p1',{{y:-60,duration:{d*.3:.2f},ease:'sine.inOut'}},{a:.2f});tl.to('#s{n}_sc',{{opacity:1,duration:.15}},{a+d*.38:.2f});tl.to('#s{n}_sc',{{opacity:0,duration:.2}},{a+d*.5:.2f});tl.to('#s{n}_p1',{{opacity:0,duration:.15}},{a+d*.5:.2f});tl.to('#s{n}_p2',{{opacity:1,duration:.2}},{a+d*.5:.2f});tl.to('#s{n}_f1,#s{n}_f2',{{opacity:1,duration:.2}},{a+d*.72:.2f});")
    flames(n, a, d); cam(n, a, d, 'hold', '540 800'); return c, 'dark'
# 11 có từ rất lâu
@shot(11, 1.0)
def s_long_ago(n, a, d):
    c = '<path id="s%d_ln" class="s%d_dr" d="M100 1000 L980 1000" stroke="#ffd24a" stroke-width="12" stroke-dasharray="900" stroke-dashoffset="900" stroke-linecap="round"/>' % (n, n)
    c += ''.join(f'<path d="M{150 + k * 100} 982 v36" stroke="#fff3d6" stroke-width="6"/>' for k in range(9))
    c += '<path d="M960 960 L1010 1000 L960 1040" fill="none" stroke="#ffd24a" stroke-width="12" stroke-linecap="round"/>'
    c += G(n, 'old', f'<circle cx="190" cy="760" r="170" fill="url(#gGlow)"/>' + U('paperM', 190, 900, 1.4, ' opacity=".85"')) + G(n, 'bk', U('bookO', 800, 900, 1.2))
    draw(n, 'dr', a + .1, d * .7, .1)
    js(f"tl.from('#s{n}_old',{{opacity:0,duration:.6}},{a+.5:.2f});tl.from('#s{n}_bk',{{opacity:0,y:40,duration:.5}},{a+d*.7:.2f});tl.to('#s{n}_old',{{y:-14,duration:.6,yoyo:true,repeat:{max(1,int(d/.6))},ease:'sine.inOut'}},{a+1:.2f});")
    cam(n, a, d, 'panR', '540 900'); return c, 'dark'

# 12 bộ sử cũ, viên quan
@shot(12, 1.0)
def s_sci_book(n, a, d):
    c = '<polygon points="260,0 820,0 1000,1100 80,1100" fill="url(#gBeam)" opacity=".5"/>' + G(n, 'bk', U('bookO', 540, 980, 2.6))
    js(f"tl.from('#s{n}_bk',{{opacity:0,y:80,duration:.7,ease:'power2.out'}},{a:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(12, 1.0, dy=-290)
def s_quan_stand(n, a, d):
    c = altar(n, 640, 1000, photo=False) + G(n, 'q', U('quan', 300, 1330, 1.6))
    pop(n, 'q', a + .2, .6, 30)
    flames(n, a, d); cam(n, a, d, 'in', '540 900'); return c, 'room'
# 13 đốt tiền giấy cầu phúc
@shot(13, 1.0, dy=-290)
def s_quan_burn(n, a, d):
    c = altar(n, 440, 1000, photo=False) + G(n, 'q', U('quan', 640, 1330, 1.5)) + furnace(n, 880, 1330, 1.2)
    c += sheets(n, 'pp', [850, 910, 880, 830], 1150, .5)
    rising(n, 'pp', [], 0, a + .3, 360, 1.6, .3)
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'panL', '540 1000'); return c, 'room'
# 14 người viết sử không khen
@shot(14, 1.0, dy=-290)
def s_historian(n, a, d):
    c = '<rect x="470" y="1200" width="480" height="30" rx="6" fill="#7a4a24" stroke="#3a1a0c" stroke-width="5"/><rect x="500" y="1230" width="24" height="100" fill="#6a3a1c"/><rect x="900" y="1230" width="24" height="100" fill="#6a3a1c"/>'
    c += U('manO', 280, 1330, 1.6) + '<rect x="560" y="1172" width="300" height="30" rx="6" fill="#f1e2bd" stroke="#8a5a34" stroke-width="4"/>'
    c += f'<path id="s{n}_br" d="M600 1186 h220" class="s{n}_dr" stroke="#2a1a10" stroke-width="6" stroke-dasharray="220" stroke-dashoffset="220" stroke-linecap="round"/>'
    c += f'<path d="M820 1120 L800 1180" stroke="#2a1a10" stroke-width="8" stroke-linecap="round" id="s{n}_pen"/>'
    draw(n, 'dr', a + .3, d * .7)
    js(f"tl.fromTo('#s{n}_pen',{{x:-220}},{{x:0,duration:{d*.7:.2f},ease:'sine.out'}},{a+.3:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'
# 15 gần với đồng cốt
@shot(15, 1.0)
def s_scroll_lines(n, a, d):
    c = '<rect x="260" y="480" width="560" height="560" rx="10" fill="#f1e2bd" stroke="#8a5a34" stroke-width="8"/><rect x="230" y="460" width="620" height="40" rx="20" fill="#8a5a34"/><rect x="230" y="1020" width="620" height="40" rx="20" fill="#8a5a34"/>'
    for k in range(6): c += f'<path class="s{n}_dr" d="M320 {560 + k * 78} h440" stroke="#5a3a1c" stroke-width="10" stroke-dasharray="440" stroke-dashoffset="440" stroke-linecap="round"/>'
    c += f'<ellipse id="s{n}_ring" cx="540" cy="716" rx="260" ry="46" fill="none" stroke="#c0392b" stroke-width="10" opacity="0"/>'
    draw(n, 'dr', a + .2, .5, .35)
    js(f"tl.fromTo('#s{n}_ring',{{opacity:0,scale:1.4,svgOrigin:'540 716'}},{{opacity:1,scale:1,duration:.4,ease:'back.out(2)'}},{a+d*.6:.2f});")
    cam(n, a, d, 'in', '540 760'); return c, 'dark'
# 16 bài thơ, cần có lửa
@shot(16, 1.0)
def s_poem_fire(n, a, d):
    c = ''.join(f'<rect x="{120 + k * 80}" y="400" width="56" height="300" rx="6" fill="#f1e2bd" stroke="#8a5a34" stroke-width="5"/><path d="M{148 + k * 80} 430 v240" stroke="#8a6a44" stroke-width="6" stroke-dasharray="14 10"/>' for k in range(3))
    c += G(n, 'gh', U('ghostF', 780, 760, 1.1, ' opacity=".7"'))
    c += furnace(n, 540, 1040, 1.4) + sheets(n, 'pp', [500, 540, 580], 840, .5)
    c += smoke(n, 540, 940, 0, 'sm', h=520)
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:{d*.7:.2f},stagger:.2}},{a+.3:.2f});tl.from('#s{n}_gh',{{opacity:0,duration:.8}},{a+d*.55:.2f});")
    rising(n, 'pp', [], 0, a + .3, 260, 1.4, .35)
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'rise', '540 800'); return c, 'yard_night'
# 17 không chép ông nghĩ ra
@shot(17, 1.0, dy=-290)
def s_not_inventor(n, a, d):
    c = G(n, 'q', U('quan', 300, 1330, 1.5)) + furnace(n, 560, 1330, 1.1)
    c += G(n, 'bl', U('bulb', 810, 1100, 2.0) + '<path d="M690 760 L930 1100" stroke="#d63a2a" stroke-width="22" stroke-linecap="round"/><circle cx="810" cy="940" r="160" fill="none" stroke="#d63a2a" stroke-width="20"/>')
    pop(n, 'bl', a + d * .45, .45)
    flames(n, a, d); cam(n, a, d, 'hold', '540 1000'); return c, 'room'

# 18 giai thoại sống dai
@shot(18, 1.0)
def s_spread(n, a, d):
    pos = [(200, 660), (540, 560), (880, 660), (370, 820), (710, 820)]
    c = ''
    for k, (x, y) in enumerate(pos):
        c += G(n, f'b{k}', f'<g transform="translate({x},{y})">' + '<use href="#bubbleS" x="0" y="0"/><path d="M-30 -56 L-24 -84 L24 -84 L30 -56Z" fill="#6a3a1c" stroke="#3a1a0c" stroke-width="3"/><circle cx="-10" cy="-96" r="10" fill="#e0b88c"/></g>')
        pop(n, f'b{k}', a + .2 + k * d * .16, .4, 20)
    c += U('tho', 150, 1040, 1.2) + U('kid', 540, 1040, 1.5) + U('manO', 930, 1040, 1.2)
    cam(n, a, d, 'in', '540 800'); return c, 'dusk'
# 19 nối hai thứ dễ nhớ
@shot(19, 1.0)
def s_link(n, a, d):
    c = U('tho', 230, 1040, 1.5) + G(n, 'pp', ''.join(U('paperM', 130 + k * 70, 700 - k * 8, .8) for k in range(3)))
    c += U('manW', 850, 1040, 1.5) + furnace(n, 690, 1040, 1.0)
    c += f'<path class="s{n}_dr" d="M330 640 Q540 480 750 640" fill="none" stroke="#ffd24a" stroke-width="14" stroke-dasharray="520" stroke-dashoffset="520" stroke-linecap="round"/><g id="s{n}_hr">{U("heart", 540, 590, .6)}</g>'
    draw(n, 'dr', a + .3, d * .5)
    js(f"tl.from('#s{n}_hr',{{opacity:0,scale:.4,svgOrigin:'540 540',duration:.4,ease:'back.out(2)'}},{a+d*.6:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 800'); return c, 'dusk'
# 20 cải tiến giấy, không gán vàng mã
@shot(20, 1.0)
def s_papermaking(n, a, d):
    c = '<ellipse cx="540" cy="1000" rx="260" ry="60" fill="#8a5a30" stroke="#3a1a0c" stroke-width="6"/><ellipse cx="540" cy="990" rx="226" ry="42" fill="#e8dcb8"/><rect x="280" y="1000" width="520" height="40" fill="#7a4a24" stroke="#3a1a0c" stroke-width="5"/>'
    c += G(n, 'sh', U('paperM', 540, 1000, 1.8)) + U('tho', 190, 1040, 1.5)
    c += G(n, 'spk', ''.join(f'<path d="M{440 + k * 100} 560 l8 -22 l8 22 l22 8 l-22 8 l-8 22 l-8 -22 l-22 -8z" fill="#fff3c4"/>' for k in range(3)))
    js(f"tl.from('#s{n}_sh',{{y:90,opacity:0,duration:{d*.6:.2f},ease:'power2.out'}},{a+.2:.2f});tl.from('#s{n}_spk',{{opacity:0,duration:.4}},{a+d*.6:.2f});")
    cam(n, a, d, 'in', '540 900'); return c, 'dusk'
@shot(20, 1.0, dy=-290)
def s_no_basis(n, a, d):
    c = furnace(n, 540, 1330, 1.8) + sheets(n, 'pp', [480, 600], 1120, .6)
    c += G(n, 'no', '<circle cx="540" cy="1060" r="260" fill="none" stroke="#d63a2a" stroke-width="30"/><path d="M356 876 L724 1244" stroke="#d63a2a" stroke-width="30" stroke-linecap="round"/>')
    pop(n, 'no', a + d * .35, .4, 0)
    flames(n, a, d); cam(n, a, d, 'out', '540 1000'); return c, 'room'
# 21 chuyện kể cho vui, không phải sử
@shot(21, 1.0)
def s_tale_vs_history(n, a, d):
    c = G(n, 'tl', U('bookO', 290, 960, 1.5) + ''.join(f'<path class="s{n}_sp" d="M{x} {y} l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7z" fill="#fff3c4"/>' for x, y in [(130, 640), (440, 600), (290, 520)]))
    c += G(n, 'hs', U('bookO', 800, 960, 1.5, ' filter="url(#soft)" opacity=".55"'))
    js(f"tl.fromTo('.s{n}_sp',{{opacity:.1}},{{opacity:1,duration:.3,yoyo:true,repeat:{max(1,int(d/.3))},stagger:.1}},{a+.2:.2f});tl.from('#s{n}_tl',{{y:40,opacity:0,duration:.5}},{a:.2f});tl.from('#s{n}_hs',{{opacity:0,duration:.5}},{a+d*.4:.2f});")
    cam(n, a, d, 'hold', '540 800'); return c, 'dark'

# 22 từ rất xa xưa theo qua lại văn hóa
@shot(22, 1.0)
def s_road(n, a, d):
    c = '<path d="M-100 820 Q300 780 540 880 T1180 900" fill="none" stroke="#d8c090" stroke-width="70" stroke-linecap="round"/>'
    for k, (i, s) in enumerate([('manO', 1.0), ('kid', 1.2), ('manW', 1.0)]):
        c += G(n, f't{k}', U(i, 0, 960, s) + U('paperM', 40, 830, .5)) if False else G(n, f't{k}', f'<g transform="translate(0,0)">' + U(i, 0, 960, s) + '</g>')
        js(f"tl.fromTo('#s{n}_t{k}',{{x:-160}},{{x:1260,duration:{d*1.05:.2f},ease:'none'}},{a + k * d * .12:.2f});")
    c += hut(930, 830, 1.2)
    cam(n, a, d, 'hold', '540 800'); return c, 'dawn'
# 23 sách ghi phong tục
@shot(23, 1.0, dy=-290)
def s_old_book_read(n, a, d):
    c = '<rect x="480" y="1230" width="440" height="26" rx="6" fill="#7a4a24" stroke="#3a1a0c" stroke-width="5"/><rect x="510" y="1256" width="22" height="74" fill="#6a3a1c"/><rect x="870" y="1256" width="22" height="74" fill="#6a3a1c"/>'
    c += G(n, 'bk', U('bookO', 700, 1230, 1.2)) + U('manO', 300, 1330, 1.6) + U('lampG', 900, 1230, 1.0)
    c += f'<ellipse class="s{n}_fl" cx="900" cy="1150" rx="12" ry="28" fill="#ffb347"/>'
    js(f"tl.from('#s{n}_bk',{{scale:.7,opacity:0,svgOrigin:'700 1230',duration:.6,ease:'back.out(1.5)'}},{a+.2:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'
# 24 Mùng bốn Tết hóa vàng
@shot(24, 1.0)
def s_tet_burn(n, a, d):
    c = '<rect x="270" y="330" width="540" height="330" rx="24" fill="#f6ecc8" stroke="#8a5a34" stroke-width="8"/><rect x="270" y="330" width="540" height="96" rx="24" fill="#c0392b" stroke="#8a5a34" stroke-width="8"/>'
    c += txt(540, 400, 'MÙNG', 66, '#fff3d6') + txt(540, 605, '4', 200, '#c0392b')
    c = G(n, 'cal', c)
    c += furnace(n, 540, 1040, 1.5) + sheets(n, 'pp', [490, 540, 590, 515], 800, .55) + U('manO', 230, 1040, 1.3) + U('kid', 850, 1040, 1.5)
    js(f"tl.from('#s{n}_cal',{{y:-100,opacity:0,duration:.5,ease:'back.out(1.6)'}},{a+.1:.2f});")
    rising(n, 'pp', [], 0, a + .8, 260, 1.5, .3)
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 25 hóa sớm muộn, đến mùng bảy
@shot(25, 1.0)
def s_days_row(n, a, d):
    c = ''
    for k, v in enumerate([3, 4, 5, 6, 7]):
        x = 90 + k * 190
        c += G(n, f'd{k}', f'<rect x="{x}" y="780" width="160" height="200" rx="18" fill="#f6ecc8" stroke="#8a5a34" stroke-width="7"/>' + txt(x + 80, 920, str(v), 120, '#8a3a1a'))
    c += f'<rect id="s{n}_hl" x="274" y="770" width="192" height="220" rx="26" fill="none" stroke="#ffd24a" stroke-width="14"/>'
    c += G(n, 'a1', '<path d="M360 720 L190 720 M230 680 L180 720 L230 760" stroke="#ffd24a" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    c += G(n, 'a2', '<path d="M380 720 L550 720 M510 680 L560 720 L510 760" stroke="#ffd24a" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    for k in range(5): fadein(n, f'd{k}', a + .1 + k * .1, .3)
    js(f"tl.from('#s{n}_hl',{{opacity:0,duration:.3}},{a+.7:.2f});tl.from('#s{n}_a1',{{opacity:0,duration:.3}},{a+d*.3:.2f});tl.from('#s{n}_a2',{{opacity:0,duration:.3}},{a+d*.4:.2f});tl.to('#s{n}_hl',{{x:570,duration:.5,ease:'power2.inOut'}},{a+d*.62:.2f});")
    cam(n, a, d, 'hold', '540 840'); return c, 'dark'
# 26 Rằm tháng bảy
@shot(26, 1.0)
def s_moon_market(n, a, d):
    c = '<circle cx="540" cy="520" r="230" fill="#f6f0dc" opacity=".14"/><circle cx="540" cy="520" r="150" fill="#f6f0dc"/><circle cx="500" cy="480" r="24" fill="#e0d8bc"/><circle cx="590" cy="560" r="16" fill="#e0d8bc"/>'
    c += '<rect x="250" y="900" width="580" height="30" rx="6" fill="#7a4a24" stroke="#3a1a0c" stroke-width="5"/><rect x="280" y="930" width="24" height="110" fill="#6a3a1c"/><rect x="776" y="930" width="24" height="110" fill="#6a3a1c"/>'
    c += G(n, 'pp', ''.join(U('paperM', 320 + k * 80, 900, .75) for k in range(6)) + U('ingotP', 480, 900, .9) + U('ingotP', 700, 900, .9))
    c += U('manO', 120, 1040, 1.2) + U('kid', 940, 1040, 1.4)
    js(f"tl.from('#s{n}_pp',{{opacity:0,y:30,duration:.5}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard_night'
# 27 đám tang hai kỳ
@shot(27, 1.0, dy=-290)
def s_two_burns(n, a, d):
    c = altar(n, 540, 920, lamp=False) + furnace(n, 240, 1330, 1.1) + furnace(n, 840, 1330, 1.1)
    c += txt(240, 1100, '1', 120) + txt(840, 1100, '2', 120)
    c += U('manW', 540, 1330, 1.3)
    flames(n, a, d); cam(n, a, d, 'hold', '540 1000'); return c, 'room'
# 28 mã biếu, mã dâng
@shot(28, 0.8, dy=-290)
def s_ma_bieu(n, a, d):
    c = furnace(n, 400, 1330, 1.3) + sheets(n, 'pp', [370, 430], 1130, .5)
    c += G(n, 'gh', U('ghostF', 840, 1330, 1.2, ' opacity=".6"'))
    c += G(n, 'ar', '<path d="M520 1000 L720 1000 M670 960 L730 1000 L670 1040" stroke="#ffd24a" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    rising(n, 'pp', [], 0, a + .2, 200, 1.2, .3)
    js(f"tl.from('#s{n}_ar',{{opacity:0,x:-60,duration:.4}},{a+d*.4:.2f});tl.from('#s{n}_gh',{{opacity:0,duration:.6}},{a+.3:.2f});")
    flames(n, a, d); cam(n, a, d, 'panR', '540 1000'); return c, 'room'
@shot(28, 1.2, dy=-290)
def s_ma_dang(n, a, d):
    c = furnace(n, 300, 1330, 1.5) + sheets(n, 'pp', [240, 300, 360, 270, 330], 1100, .6)
    c += G(n, 'gh', U('ghostF', 800, 1330, 1.4, ' opacity=".65"')) + f'<circle cx="800" cy="1100" r="230" fill="url(#gGlow)" opacity="0" id="s{n}_gl"/>'
    rising(n, 'pp', [], 0, a + .3, 300, 1.6, .3)
    js(f"tl.to('#s{n}_gl',{{opacity:.9,duration:1.2}},{a+d*.45:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'

# 29 Đồ mã không chỉ là tiền giấy
@shot(29, 1.0)
def s_paper_to_items(n, a, d):
    c = G(n, 'pp', U('paperM', 540, 960, 1.6))
    its = [('cloth', 230, 700, 1.3), ('chest', 850, 700, 1.3), ('blanket', 200, 1000, 1.3), ('pot', 880, 1000, 1.2)]
    for k, (i, x, y, s) in enumerate(its):
        c += G(n, f'i{k}', U(i, x, y, s)); pop(n, f'i{k}', a + .4 + k * d * .17, .4)
    cam(n, a, d, 'out', '540 800'); return c, 'dark'
# 30 đủ thứ người sống hay dùng
@shot(30, 1.2, dy=-290)
def s_items_a(n, a, d):
    its = [('blanket', 230, 1.8), ('cloth', 540, 1.8), ('chest', 850, 1.7)]
    c = ''.join(G(n, f'i{k}', U(i, x, 1330, s)) for k, (i, x, s) in enumerate(its))
    for k in range(3): pop(n, f'i{k}', a + .2 + k * d * .25)
    cam(n, a, d, 'panR', '540 1000'); return c, 'room'
@shot(30, 1.0, dy=-290)
def s_items_b(n, a, d):
    c = '<rect x="200" y="1260" width="680" height="30" rx="8" fill="#7a4a24" stroke="#3a1a0c" stroke-width="5"/><rect x="230" y="1290" width="24" height="40" fill="#6a3a1c"/><rect x="826" y="1290" width="24" height="40" fill="#6a3a1c"/>'
    c += ''.join(G(n, f'i{k}', U('bowlS', 290 + k * 150, 1260, 1.6)) for k in range(4))
    for k in range(4): pop(n, f'i{k}', a + .2 + k * d * .18)
    cam(n, a, d, 'in', '540 1100'); return c, 'room'
@shot(30, 1.0, dy=-290)
def s_items_c(n, a, d):
    c = G(n, 'dg', U('dogP', 340, 1330, 2.0)) + G(n, 'ct', U('catP', 760, 1330, 2.0))
    pop(n, 'dg', a + .2, .5); pop(n, 'ct', a + d * .35, .5)
    js(f"tl.to('#s{n}_dg',{{y:-16,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))},ease:'sine.inOut'}},{a+.8:.2f});")
    cam(n, a, d, 'in', '540 1000'); return c, 'room'
# 31 vài trăm đồng bạc
@shot(31, 1.0)
def s_silver(n, a, d):
    c = ''
    for k in range(26):
        x = 330 + (k % 7) * 62 + (k // 7) * 14; y = 1030 - (k // 7) * 22
        c += G(n, f'c{k}', U('coinS', x, y, 1.5))
        js(f"tl.from('#s{n}_c{k}',{{y:-{760 + (k % 5) * 40},duration:.55,ease:'bounce.out'}},{a+.15+k*d*.028:.2f});")
    c += U('mansion', 190, 1040, .8)
    cam(n, a, d, 'in', '540 900'); return c, 'yard'
# 32 từ hơn trăm năm trước nhà sắm lớn
@shot(32, 1.0)
def s_old_big(n, a, d):
    c = G(n, 'mn', U('mansion', 540, 1040, 1.6)) + U('manO', 180, 1040, 1.1) + U('kid', 920, 1040, 1.3)
    c += ''.join(U('paperM', 320 + k * 60, 1040, .5) for k in range(4))
    pop(n, 'mn', a + .1, .6, 60)
    cam(n, a, d, 'out', '540 800'); return c, 'yard'
# 33 nhà lầu, xe hơi bằng giấy
@shot(33, 1.0)
def s_mansion(n, a, d):
    c = G(n, 'mn', U('mansion', 540, 1040, 2.0)) + ''.join(f'<path class="s{n}_sp" d="M{x} {y} l7 -20 l7 20 l20 7 l-20 7 l-7 20 l-7 -20 l-20 -7z" fill="#fff3c4"/>' for x, y in [(160, 560), (900, 620), (220, 800), (860, 900)])
    pop(n, 'mn', a + .1, .6, 70)
    js(f"tl.fromTo('.s{n}_sp',{{opacity:.1}},{{opacity:1,duration:.3,yoyo:true,repeat:{max(1,int(d/.3))},stagger:.1}},{a+.5:.2f});")
    cam(n, a, d, 'in', '540 700'); return c, 'dawn'
@shot(33, 1.0)
def s_car(n, a, d):
    c = G(n, 'mn', U('mansion', 800, 1000, 1.2, ' opacity=".7"')) + G(n, 'cr', U('carP', 520, 1040, 2.3))
    js(f"tl.from('#s{n}_cr',{{x:-1300,duration:{d*.6:.2f},ease:'power3.out'}},{a:.2f});")
    cam(n, a, d, 'panR', '540 800'); return c, 'dawn'
# 34 lòng thành, nếp quen
@shot(34, 1.0, dy=-290)
def s_heart(n, a, d):
    c = altar(n, 540, 1000) + sticks(n, 540, 930, 3, ln=210) + smoke(n, 540, 700, 0, 'sm', h=300)
    c += U('manO', 280, 1330, 1.5) + U('kid', 800, 1330, 1.7)
    c += G(n, 'hr', U('heart', 540, 560, 1.4))
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:1.5}},{a+.3:.2f});tl.from('#s{n}_hr',{{opacity:0,scale:.3,svgOrigin:'540 480',duration:.5,ease:'back.out(2)'}},{a+.5:.2f});tl.to('#s{n}_hr',{{scale:1.12,svgOrigin:'540 480',duration:.5,yoyo:true,repeat:{max(1,int(d/.5))},ease:'sine.inOut'}},{a+1.1:.2f});")
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'in', '540 900'); return c, 'room'
# 35 tốn kém, khói bụi
@shot(35, 1.0)
def s_smoke_cost(n, a, d):
    c = hut(180, 1000, 1.1) + hut(540, 1010, 1.3) + hut(900, 1000, 1.1)
    c += G(n, 'sk', ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9a9a9a" opacity=".6"/>' for x, y, r in [(520, 560, 120), (620, 500, 100), (440, 480, 110), (560, 420, 130), (680, 600, 90), (380, 580, 80)]))
    c += G(n, 'co', ''.join(U('coinS', 800, 800 - k * 26, 1.6) for k in range(4)) + '<path d="M900 620 L900 780 M850 730 L900 790 L950 730" stroke="#d63a2a" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    js(f"tl.from('#s{n}_sk',{{opacity:0,y:120,scale:.6,svgOrigin:'540 760',duration:{d*.6:.2f},ease:'power2.out'}},{a+.2:.2f});tl.from('#s{n}_co',{{opacity:0,x:60,duration:.5}},{a+d*.45:.2f});")
    cam(n, a, d, 'rise', '540 800'); return c, 'yard'
# 36 hai cách nghĩ trong nhiều gia đình
@shot(36, 1.0)
def s_two_views(n, a, d):
    c = hut(540, 1040, 4.4)
    c += U('kid', 330, 1040, 1.6) + U('manO', 750, 1040, 1.4)
    c += G(n, 'h1', '<g transform="translate(300,720)"><use href="#bubbleS" x="0" y="0"/>' + U('heart', 0, -22, .4) + '</g>')
    c += G(n, 'h2', '<g transform="translate(780,720)"><use href="#bubbleS" x="0" y="0"/>' + U('coinS', -16, -56, 1.3) + '<circle cx="22" cy="-74" r="16" fill="#9a9a9a"/><circle cx="34" cy="-52" r="12" fill="#9a9a9a"/></g>')
    pop(n, 'h1', a + .3, .4, 20); pop(n, 'h2', a + d * .5, .4, 20)
    cam(n, a, d, 'hold', '540 800'); return c, 'dusk'
# 37 đi một đường thú vị
@shot(37, 1.0)
def s_path(n, a, d):
    c = f'<path class="s{n}_dr" d="M60 1000 C260 700 420 1160 560 880 S820 640 1020 760" fill="none" stroke="#ffd24a" stroke-width="18" stroke-dasharray="1500" stroke-dashoffset="1500" stroke-linecap="round"/>'
    its = [('pot', 120, 1000, 1.0), ('paperM', 360, 900, .8), ('mansion', 640, 800, .55), ('carP', 930, 740, .6)]
    for k, (i, x, y, s) in enumerate(its):
        c += G(n, f'i{k}', U(i, x, y, s)); pop(n, f'i{k}', a + .3 + k * d * .22, .4)
    draw(n, 'dr', a + .1, d * .8)
    cam(n, a, d, 'panR', '540 800'); return c, 'dark'
# 38 đồ giấy thay đồ thật, bớt của
@shot(38, 1.0)
def s_less(n, a, d):
    c = G(n, 'g', ''.join(U('barG', 300, 1020 - k * 52, 1.5) for k in range(4))) + G(n, 'pp', U('ingotP', 780, 1020, 1.7))
    c += '<path d="M470 800 L610 800 M570 760 L620 800 L570 840" stroke="#ffd24a" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    js(f"tl.to('#s{n}_g',{{opacity:.25,y:30,duration:.7}},{a+d*.35:.2f});tl.from('#s{n}_pp',{{opacity:0,scale:.5,svgOrigin:'780 960',duration:.5,ease:'back.out(2)'}},{a+d*.5:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 39 ngày một nhiều
@shot(39, 1.0)
def s_grow(n, a, d):
    its = [('paperM', 190, 1040, 1.1), ('mansion', 540, 1040, 1.1), ('carP', 880, 1040, 1.3)]
    c = ''
    for k, (i, x, y, s) in enumerate(its):
        c += G(n, f'i{k}', U(i, x, y, s)); pop(n, f'i{k}', a + .3 + k * d * .25, .5, 40)
    cam(n, a, d, 'out', '540 800'); return c, 'street'
# 40 mỗi nhà tự chọn
@shot(40, 1.0)
def s_slider(n, a, d):
    cam(n, a, d, 'hold', '540 900'); return slider(n, a, d), 'dark'
# 41 hóa vàng ngày nào, đốt gì
@shot(41, 1.0, dy=-290)
def s_ask_day(n, a, d):
    c = furnace(n, 340, 1330, 1.6) + sheets(n, 'pp', [300, 360, 330], 1100, .55)
    c += G(n, 'cal', '<rect x="520" y="760" width="360" height="360" rx="24" fill="#f6ecc8" stroke="#8a5a34" stroke-width="8"/><rect x="520" y="760" width="360" height="86" rx="24" fill="#c0392b" stroke="#8a5a34" stroke-width="8"/>' + txt(700, 1050, '?', 230, '#c0392b'))
    pop(n, 'cal', a + .3, .5, -40)
    rising(n, 'pp', [], 0, a + .5, 260, 1.4, .35)
    flames(n, a, d); embers(n, a, d); cam(n, a, d, 'in', '540 1000'); return c, 'room'
@shot(42, 1.0)
def s_ask_slider(n, a, d):
    cam(n, a, d, 'hold', '540 900'); return slider(n, a, d, True), 'dark'
@shot(43, 1.0)
def s_end_comment(n, a, d):
    c = U('manO', 540, 1040, 1.3)
    c += f'<g id="s{n}_bb"><rect x="190" y="360" width="700" height="190" rx="50" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><polygon points="500,548 560,548 520,620" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><rect x="496" y="542" width="70" height="14" fill="#fff3d6"/>'
    c += '<text x="540" y="475" text-anchor="middle" font-size="86" font-weight="900" fill="#4a1814" font-family="Noto Sans,sans-serif">Bình luận nhé!</text></g>'
    js(f"tl.from('#s{n}_bb',{{scale:.5,opacity:0,svgOrigin:'540 600',duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dusk'


# ===== cảnh mới cho hướng B (xe hơi giấy) và ghép lại =====
_OLD = {f.__name__: (f, dy) for r, w, f, dy in SCENES}

def car_big(n, x=540, y=1040, s=2.6): return G(n, 'car', U('carP', x, y, s))

@shot(0, 1.0)
def s_car_shop(n, a, d):
    c = ''
    c += ''.join(U('paperM', 90 + k * 150, 540, .5) for k in range(7)) if False else ''
    c += '<g opacity=".9">' + U('mansion', 110, 1040, .5) + U('mansion', 980, 1040, .5) + '</g>'
    c += car_big(n, 540, 1030, 2.7) + f'<circle cx="760" cy="860" r="14" fill="#fff6b0"/><circle cx="760" cy="860" r="70" fill="url(#gGlow)" id="s{n}_hl"/>'
    js(f"tl.from('#s{n}_car',{{opacity:0,y:60,duration:.7,ease:'power2.out'}},{a+.1:.2f});tl.fromTo('#s{n}_hl',{{opacity:.3}},{{opacity:1,duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+.6:.2f});")
    cam(n, a, d, 'in', '540 900'); return c, 'street'
@shot(1, 1.0)
def s_match(n, a, d):
    c = car_big(n, 760, 1040, 2.4)
    c += G(n, 'mt', '<g transform="translate(230,760) rotate(25)"><rect x="-8" y="-6" width="260" height="12" rx="6" fill="#e0b070" stroke="#3a1a0c" stroke-width="3"/><ellipse cx="270" cy="0" rx="22" ry="38" fill="#ffb347" class="s%d_fl"/><ellipse cx="270" cy="0" rx="10" ry="20" fill="#fff0b0" class="s%d_fl"/><circle cx="262" cy="0" r="14" fill="#c0392b"/></g>' % (n, n))
    js(f"tl.fromTo('#s{n}_mt',{{x:-300,y:100}},{{x:0,y:0,duration:{d*.8:.2f},ease:'power2.out'}},{a:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '700 900'); return c, 'street'
@shot(2, 1.0)
def s_q_car(n, a, d):
    c = car_big(n, 540, 1040, 2.7) + txt(540, 430, '?', 360, '#ffd24a', f' id="s{n}_q"')
    c += f'<g transform="translate(700,860) rotate(25)"><ellipse cx="0" cy="0" rx="18" ry="32" fill="#ffb347" class="s{n}_fl"/></g>'
    js(f"tl.from('#s{n}_q',{{opacity:0,y:40,scale:.6,svgOrigin:'540 330',duration:.5,ease:'back.out(2)'}},{a+.3:.2f});")
    flames(n, a, d); cam(n, a, d, 'out', '540 900'); return c, 'street'
@shot(25, 1.0)
def s_bottom(n, a, d):
    c = '<polygon points="260,0 820,0 1000,1100 80,1100" fill="url(#gBeam)" opacity=".6"/>'
    its = [('barG', 330, 1040, 1.6), ('barG', 330, 988, 1.6), ('coinG', 540, 1020, 1.8), ('drumB', 760, 1040, 1.5), ('bellB', 650, 1040, 1.4), ('vase', 440, 1040, 1.2), ('coinG', 590, 1000, 1.5), ('barG', 760, 960, 1.2)]
    c += '<circle cx="540" cy="900" r="420" fill="url(#gGlow)" opacity=".7"/>'
    for k, (i, x, y, s) in enumerate(its):
        c += G(n, f'i{k}', U(i, x, y, s)); pop(n, f'i{k}', a + .15 + k * d * .08, .4, 50)
    cam(n, a, d, 'out', '540 900'); return c, 'dark'

def peeled(fn):
    def w(n, a, d):
        c, bg = fn(n, a, d)
        skin = ('<rect x="-400" y="-400" width="1880" height="2800" fill="url(#gGold)"/><rect x="-400" y="-400" width="1880" height="2800" fill="#c0392b" opacity=".35"/>'
                + ''.join(f'<path d="M-400 {k * 160 - 200} h1880" stroke="#8a3a1a" stroke-width="6" opacity=".5"/>' for k in range(16)))
        c += G(n, 'skin', skin)
        js(f"tl.fromTo('#s{n}_skin',{{y:0,rotation:0}},{{y:-2500,rotation:-6,svgOrigin:'0 2000',duration:.75,ease:'power2.in'}},{a+.05:.2f});")
        return c, bg
    w.__name__ = fn.__name__ + '_p'
    return w
def mk(name, peel=False):
    f, dy = _OLD[name]; return (peeled(f) if peel else f), dy

PLAN = [
 (0, 1.0, 's_car_shop', 0), (1, 1.0, 's_match', 0), (2, 1.0, 's_q_car', 0), (3, 1.0, 's_stall', 0),
 (4, 1.2, 's_coffin', 0), (4, 1.0, 's_burn_paper', 0), (5, 1.0, 's_alive', 0), (6, 1.0, 's_tale_vs_history', 0),
 (7, 1.0, 's_old_book_read', 1), (8, 1.0, 's_tet_burn', 0), (9, 1.0, 's_days_row', 0), (10, 1.0, 's_moon_market', 0),
 (11, .6, 's_two_burns', 0), (11, .8, 's_ma_bieu', 0), (11, 1.2, 's_ma_dang', 0),
 (12, 1.2, 's_items_a', 0), (12, 1.0, 's_items_b', 0), (12, 1.0, 's_items_c', 0),
 (13, 1.0, 's_silver', 0), (13, 1.0, 's_old_big', 0),
 (14, .8, 's_sci_book', 1), (14, 1.0, 's_quan_stand', 0), (15, 1.0, 's_quan_burn', 0),
 (16, 1.0, 's_historian', 0), (16, 1.0, 's_scroll_lines', 0), (17, 1.0, 's_poem_fire', 0), (18, 1.0, 's_not_inventor', 0),
 (19, 1.0, 's_long_ago', 1), (20, 1.0, 's_two_worlds', 0), (21, 1.0, 's_pit', 0),
 (22, 1.0, 's_subs', 0), (22, 1.0, 's_cost', 0), (23, 1.0, 's_paper_fall', 0), (24, 1.0, 's_paper_traits', 0),
 (25, 1.0, 's_bottom', 0), (26, 1.0, 's_less', 0), (27, 1.0, 's_grow', 0), (28, 1.0, 's_heart', 0), (29, 1.0, 's_smoke_cost', 0),
 (30, 1.0, 's_slider', 0), (31, 1.0, 's_ask_day', 0), (32, 1.0, 's_ask_slider', 0), (33, 1.0, 's_end_comment', 0),
]
_FN = {f.__name__: (f, dy) for r, w, f, dy in SCENES}
SCENES = []
for r, w, nm, pl in PLAN:
    f, dy = _FN[nm]
    SCENES.append((r, w, peeled(f) if pl else f, dy))

BGS = {'dawn': lambda n: bg_field(n, 'dawn'), 'dawn_nofield': lambda n: '<rect x="-300" y="-300" width="1680" height="2600" fill="#93b858"/>', 'dusk': lambda n: bg_field(n, 'dusk'),
       'street': bg_street, 'yard': bg_yard, 'yard_night': lambda n: bg_yard(n, True), 'room': bg_room, 'earth': bg_earth, 'night': bg_night, 'dark': bg_dark}


# ---------- diễn xuất ----------
# tên cảnh -> {chỉ số người: [(giây tương đối so với đầu cảnh, hành động, ...)]}
MOODS = {
 's_stall': {0: [(.3, 'sad')]},
 's_coffin': {0: [(.3, 'sob', 4)], 1: [(.5, 'sob', 3)]},
 's_burn_paper': {0: [(.4, 'offer', 1.4)], 1: [(.3, 'sad')]},
 's_alive': {0: [(.5, 'smile'), (.8, 'hop', 2)], 1: [(.3, 'surprise')], 2: [(.35, 'surprise')]},
 's_old_book_read': {0: [(.4, 'think')]},
 's_tet_burn': {0: [(.5, 'offer', 1.5)], 1: [(.3, 'smile'), (1.0, 'hop', 2)]},
 's_moon_market': {0: [(.4, 'bow', 2)], 1: [(.6, 'smile'), (.8, 'bow', 2)]},
 's_two_burns': {0: [(.3, 'nod', 3)]},
 's_old_big': {0: [(.3, 'think')], 1: [(.4, 'smile')]},
 's_quan_stand': {0: [(.4, 'nod', 2)]},
 's_quan_burn': {0: [(.5, 'offer', 1.5)]},
 's_historian': {0: [(.6, 'no')]},
 's_not_inventor': {0: [(.4, 'no')]},
 's_two_worlds': {0: [(.5, 'think')]},
 's_pit': {0: [(.3, 'bow', 1)], 1: [(.5, 'bow', 1)]},
 's_heart': {0: [(.3, 'smile'), (.9, 'bow', 1)], 1: [(.4, 'smile'), (1.0, 'hop', 2)]},
 's_end_comment': {0: [(.1, 'talk', 4), (.3, 'wave', 3)]},
}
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
        for cue in mood.get(k, []):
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
            elif kindc == 'lie': pass
    if PEOPLE and not mood and os.environ.get('NX_LIST'): print('NOMOOD', name, [(p[1], p[2]) for p in PEOPLE])
    elif PEOPLE and os.environ.get('NX_LIST'): print('MOOD', name, [(p[1], p[2]) for p in PEOPLE])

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
        PEOPLE.clear(); content, bgk = f(n, a, d)
        act(n, a, d, getattr(f, '__name__', '').removesuffix('_p'))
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
  #title .t1{{font-size:78px;line-height:1.2}}#title .t2{{font-size:84px;line-height:1.15;color:#ffd24a}}
  #warm{{position:absolute;inset:0;pointer-events:none;background:rgba(255,170,70,.05)}}
  #caps{{position:absolute;left:120px;right:300px;top:1100px;height:200px}}
  .chunk{{position:absolute;left:0;right:0;top:0;text-align:center;opacity:0;font-weight:800;font-size:64px;line-height:1.24;color:var(--ink)}}
  .w{{display:inline-block;margin:0 .16em;color:#d9ceb4;text-shadow:-4px -4px 0 #140604,4px -4px 0 #140604,-4px 4px 0 #140604,4px 4px 0 #140604,0 6px 14px rgba(0,0,0,.75)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>
  <audio id="voice" src="assets/voice.mp3" data-start="{LEAD}" data-duration="149.1" data-track-index="9" data-volume="1"></audio>
  <audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
{chr(10).join(htmls)}
  <div id="warm"></div><div id="vig"></div><div id="grain"></div>
  <div id="title" class="clip" data-start="0" data-duration="2.6" data-track-index="6"><div class="t1">Đốt vàng mã</div><div class="t2">BẮT ĐẦU TỪ ĐÂU?</div></div>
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
