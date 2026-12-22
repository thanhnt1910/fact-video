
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
