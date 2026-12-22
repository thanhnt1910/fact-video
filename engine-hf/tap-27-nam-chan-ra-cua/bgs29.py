# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
def _wall_floor(n, c1, c2, f1, f2, gid):
    o = f'<g id="s{n}_far">' + _grad(n, gid, c1, c2) + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#{gid}{n})"/>'
    return o, _floor(n, f1, f2)
def bg_ph29(n):
    r = _rd.Random(n * 7 + 17)
    o, fl = _wall_floor(n, '#f7e6c4', '#e6c694', '#b08050', '#5a3a1e', 'pa')
    o += '<rect x="70" y="360" width="250" height="300" rx="8" fill="#cfeaf6" stroke="#7a4a24" stroke-width="12"/><path d="M195 360 V660 M70 510 H320" stroke="#7a4a24" stroke-width="7"/><path d="M40 330 q40 160 20 360 h70 q-20 -200 20 -360Z" fill="#e0707a" stroke="#7a2a34" stroke-width="5"/><path d="M350 330 q-40 160 -20 360 h-70 q20 -200 -20 -360Z" fill="#e0707a" stroke="#7a2a34" stroke-width="5"/>'
    o += '<rect x="800" y="250" width="270" height="790" fill="#7a4a24"/><rect x="826" y="276" width="244" height="764" fill="url(#gOut%d)"/>' % n
    o += f'<circle cx="980" cy="470" r="90" fill="#fff6b0" opacity=".9"/><path d="M826 820 q60 -120 130 -40 q40 -90 114 -30 V1040 H826Z" fill="#7ab45a" opacity=".85"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = fl + '<path d="M826 1040 L520 1180 L860 1260 L1080 1060Z" fill="#fff3b0" opacity=".28"/>' + _fireflies(n, r, 1060, 1500, 4)
    defs = f'<defs><linearGradient id="gOut{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#fff3b8"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{near}</g>'
def bg_cua29(n):
    r = _rd.Random(n * 5 + 3)
    o, fl = _wall_floor(n, '#efd9b4', '#d8b684', '#a87a4a', '#523418', 'ca')
    o += '<rect x="150" y="230" width="780" height="810" fill="#6a3c1c"/><rect x="190" y="270" width="700" height="770" fill="url(#gOc%d)"/>' % n
    o += '<circle cx="740" cy="480" r="110" fill="#fff6b0" opacity=".9"/><path d="M190 840 q100 -150 220 -50 q80 -120 190 -30 q120 -80 280 20 V1040 H190Z" fill="#7ab45a" opacity=".85"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".25"/></g>'
    defs = f'<defs><linearGradient id="gOc{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#fff3b8"/></linearGradient></defs>'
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
    o += f'<circle cx="200" cy="260" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".45"/></g>'
    return o + f'<g id="s{n}_near">{fl}{_fireflies(n, r, 1060, 1500, 5)}</g>'
BGS_NEW.update({'ph29': bg_ph29, 'cua29': bg_cua29, 'bep29': bg_bep29, 'goc29': bg_goc29})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
