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
