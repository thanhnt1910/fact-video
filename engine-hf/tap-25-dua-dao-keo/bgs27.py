# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
def bg_khau27(n):
    r = _rd.Random(n * 7 + 31)
    o = f'<g id="s{n}_far">' + _grad(n, 'kg', '#f8e8d8', '#e8cfb0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#kg{n})"/>'
    o += '<rect x="620" y="250" width="360" height="460" rx="10" fill="#bfe0ee" stroke="#8a5a3a" stroke-width="14"/><path d="M800 250 V710 M620 480 H980" stroke="#8a5a3a" stroke-width="8"/>'
    o += '<rect x="60" y="300" width="360" height="560" rx="8" fill="#b8825a" stroke="#4a2c10" stroke-width="10"/>' + ''.join(f'<rect x="90" y="{330+k*130}" width="300" height="100" fill="{c}" stroke="#4a2c10" stroke-width="5"/>' for k, c in enumerate(('#d8506a', '#4a8ad8', '#e8c848', '#58b878')))
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/></g>'
    near = _floor(n, '#b07848', '#4a2c10')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a2c10" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 170))
    near += '<ellipse cx="540" cy="1640" rx="400" ry="140" fill="#c8506a" opacity=".35"/>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_tet27(n):
    r = _rd.Random(n * 9 + 5)
    o = f'<g id="s{n}_far">' + _grad(n, 'tg', '#ffe8b0', '#f4c890') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#tg{n})"/>'
    o += ''.join(f'<path d="M{x} -300 V{h}" stroke="#7a1a10" stroke-width="5"/><ellipse cx="{x}" cy="{h+50}" rx="44" ry="56" fill="#e03a2a" stroke="#7a1a10" stroke-width="7"/><path d="M{x-14} {h+110} v40 M{x} {h+110} v50 M{x+14} {h+110} v40" stroke="#ffd24a" stroke-width="6"/>' for x, h in ((140, 80), (540, 40), (940, 80)))
    o += '<rect x="70" y="420" width="940" height="300" rx="10" fill="#c8301a" stroke="#6a1008" stroke-width="10"/><path d="M70 470 H1010" stroke="#ffd24a" stroke-width="8"/><path d="M300 540 q40 -40 80 0 q-40 40 -80 0 M700 540 q40 -40 80 0 q-40 40 -80 0" fill="none" stroke="#ffd24a" stroke-width="8"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/></g>'
    near = _floor(n, '#a0402a', '#4a1408')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a1408" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 160))
    near += '<ellipse cx="540" cy="1650" rx="400" ry="140" fill="#ffd24a" opacity=".25"/>' + _fireflies(n, r, 1060, 1500, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_bep27(n):
    r = _rd.Random(n * 5 + 41)
    o = f'<g id="s{n}_far">' + _grad(n, 'bg', '#e8d8c0', '#c8aa80') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#bg{n})"/>'
    o += '<rect x="60" y="440" width="440" height="40" rx="8" fill="#6a4a2a"/><rect x="60" y="650" width="440" height="40" rx="8" fill="#6a4a2a"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="22" fill="#e8e8f0" stroke="#5a5a6a" stroke-width="5"/>' for x, y in ((130, 420), (240, 420), (350, 420), (440, 420), (130, 630), (240, 630), (350, 630)))
    o += '<rect x="620" y="560" width="360" height="300" rx="10" fill="#7a5a3a" stroke="#2a1a0a" stroke-width="10"/><ellipse cx="800" cy="560" rx="150" ry="30" fill="#3a2a1a"/><path d="M740 530 q-20 -60 10 -110 M800 530 q-20 -80 8 -150 M860 530 q-20 -50 8 -100" stroke="#ddd" stroke-width="10" fill="none" opacity=".6" stroke-linecap="round"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = _floor(n, '#9a7a56', '#4a3420')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a3420" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 180))
    near += _fireflies(n, r, 1060, 1500, 4)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_san27(n):
    r = _rd.Random(n * 3 + 7)
    o = f'<g id="s{n}_far">' + _grad(n, 'ag', '#bfe4f4', '#fbeed0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ag{n})"/>'
    o += '<path d="M-20 560 H1100" stroke="#8a5a2a" stroke-width="16"/>' + ''.join(f'<path d="M{x} 560 q-10 120 8 220" stroke="#4a9a3a" stroke-width="8" fill="none"/><ellipse cx="{x+8}" cy="800" rx="22" ry="54" fill="#e8c838" stroke="#8a7a10" stroke-width="5"/><circle cx="{x+60}" cy="610" r="22" fill="#ffd838" stroke="#8a7a10" stroke-width="4"/>' for x in range(80, 1060, 130))
    o += '<rect x="-20" y="860" width="1120" height="180" fill="#b8c878"/><circle cx="900" cy="200" r="100" fill="#ffe9a0" opacity=".9"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#d0b080"/><rect x="-300" y="1034" width="1680" height="14" fill="#7a5a30"/>'
    near += ''.join(f'<path d="M{x} 1060 q-12 -50 6 -80 M{x+14} 1060 q8 -40 -2 -62" stroke="#5a8a3a" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in range(20, 1080, 100))
    near += _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'khau27': bg_khau27, 'tet27': bg_tet27, 'bep27': bg_bep27, 'san27': bg_san27})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
