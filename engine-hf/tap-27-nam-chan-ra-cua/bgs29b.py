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
