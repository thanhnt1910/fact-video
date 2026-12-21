# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
def _tile(n, c, line, y0=1040):
    return _floor(n, c, line, y0)
def bg_hien26(n):
    r = _rd.Random(n * 7 + 21)
    o = f'<g id="s{n}_far">' + _grad(n, 'hg', '#cfe8f4', '#f6ecd0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#hg{n})"/>'
    o += '<path d="M-60 360 L540 210 L1140 360Z" fill="#8a4a30" stroke="#3a1a10" stroke-width="10" stroke-linejoin="round"/><rect x="-60" y="360" width="1200" height="40" fill="#5a2c18"/>'
    o += '<rect x="-20" y="400" width="1120" height="640" fill="#e6d4a8" stroke="#6a4a2a" stroke-width="10"/>'
    o += ''.join(f'<rect x="{x}" y="400" width="44" height="640" fill="#7a4a24" stroke="#3a2010" stroke-width="6"/>' for x in (40, 970))
    o += '<rect x="330" y="470" width="420" height="570" rx="10" fill="#6a3c1c" stroke="#2a1408" stroke-width="10"/><path d="M540 470 V1040" stroke="#2a1408" stroke-width="8"/><circle cx="510" cy="780" r="12" fill="#ffd24a"/><circle cx="570" cy="780" r="12" fill="#ffd24a"/><rect x="310" y="1000" width="460" height="44" rx="6" fill="#9a8a6a" stroke="#4a3a22" stroke-width="7"/>'
    o += f'<circle cx="540" cy="140" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#c8a878"/><rect x="-300" y="1034" width="1680" height="14" fill="#6a4a22"/>'
    near += ''.join(f'<path d="M{x} 1040 L{x-60+k*20} 2100" stroke="#8a6a3a" stroke-width="3" opacity=".4"/>' for k, x in enumerate(range(-100, 1300, 150)))
    near += '<ellipse cx="540" cy="1640" rx="380" ry="130" fill="#a8885a" opacity=".5"/>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_san26(n):
    r = _rd.Random(n * 11 + 3)
    o = f'<g id="s{n}_far">' + _grad(n, 'sg', '#a8d8f0', '#f6f0d8') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#sg{n})"/>'
    o += '<rect x="-300" y="640" width="1680" height="400" fill="#e0d0a8"/><rect x="-300" y="620" width="1680" height="30" fill="#b89a6a"/>'
    o += '<path d="M-20 640 V420 H1100 V640" fill="none" stroke="#6a4a2a" stroke-width="14"/><path d="M-20 420 H1100" stroke="#4a2c10" stroke-width="22"/>'
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="26" fill="{c}" opacity=".9"/>' for x, y, c in ((120, 470, '#e0408a'), (200, 520, '#ff7ab0'), (330, 480, '#e0408a'), (760, 480, '#ff7ab0'), (880, 520, '#e0408a'), (980, 470, '#ff7ab0')))
    o += '<ellipse cx="960" cy="260" rx="70" ry="24" fill="#fff" opacity=".8"/><circle cx="130" cy="200" r="80" fill="#ffe9a0" opacity=".8"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#d8b890"/><rect x="-300" y="1034" width="1680" height="14" fill="#7a5a30"/>'
    near += ''.join(f'<rect x="{x}" y="{y}" width="150" height="75" fill="none" stroke="#a88858" stroke-width="3" opacity=".6"/>' for x in range(-80, 1200, 150) for y in range(1090, 2100, 75))
    near += _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_nha26(n):
    r = _rd.Random(n * 5 + 17)
    o = f'<g id="s{n}_far">' + _grad(n, 'ng', '#f2dcb4', '#d8b888') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ng{n})"/>'
    o += '<rect x="60" y="320" width="400" height="720" rx="8" fill="#7a4a24" stroke="#3a2010" stroke-width="10"/><rect x="90" y="360" width="340" height="300" fill="#b88a58"/><rect x="90" y="700" width="340" height="300" fill="#b88a58"/><circle cx="260" cy="660" r="10" fill="#ffd24a"/>'
    o += '<rect x="560" y="300" width="400" height="500" fill="#a8d0e0" stroke="#5a3a1c" stroke-width="14"/><path d="M760 300 V800 M560 550 H960" stroke="#5a3a1c" stroke-width="8"/><path d="M580 800 q60 -140 120 -100 q50 -80 110 -10 q60 -60 130 110Z" fill="#7ab05a" opacity=".85"/>'
    o += '<path d="M500 120 V250" stroke="#5a3a1c" stroke-width="5"/><ellipse cx="500" cy="290" rx="36" ry="50" fill="#ff7a4a" stroke="#6a2a0a" stroke-width="6"/>'
    o += f'<circle cx="540" cy="80" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/></g>'
    near = _floor(n, '#8a5a38', '#3a2010')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#3a2010" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 200))
    near += '<rect x="240" y="1560" width="600" height="300" rx="10" fill="#c8a060" opacity=".7" stroke="#6a4a22" stroke-width="6"/>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_goc26(n):
    r = _rd.Random(n * 3 + 29)
    o = f'<g id="s{n}_far">' + _grad(n, 'cg', '#ffd8a0', '#f4e4c0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#cg{n})"/>'
    o += '<rect x="-60" y="260" width="360" height="780" fill="#ecdcb0" stroke="#6a4a2a" stroke-width="10"/><path d="M-80 260 L120 150 L320 260Z" fill="#8a4a30" stroke="#3a1a10" stroke-width="8" stroke-linejoin="round"/>'
    o += '<rect x="780" y="520" width="200" height="520" rx="30" fill="#8a6a4a" stroke="#3a2a1a" stroke-width="10"/><ellipse cx="880" cy="520" rx="110" ry="34" fill="#6a4a2a" stroke="#3a2a1a" stroke-width="8"/>'
    o += '<rect x="470" y="300" width="30" height="740" fill="#8a6a3a"/><path d="M485 300 q-140 -40 -250 40 M485 300 q140 -60 250 20 M485 330 q-100 20 -190 100 M485 330 q100 20 190 100" stroke="#3a7a2a" stroke-width="22" fill="none" stroke-linecap="round"/>'
    o += f'<circle cx="900" cy="140" r="220" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#b89a6a"/><rect x="-300" y="1034" width="1680" height="14" fill="#5a4220"/>'
    near += ''.join(f'<path d="M{x} 1060 q-10 -40 4 -70 M{x+14} 1060 q6 -36 -2 -60" stroke="#6a9a3a" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in range(20, 1080, 110))
    near += _fireflies(n, r, 1060, 1500, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'hien26': bg_hien26, 'san26': bg_san26, 'nha26': bg_nha26, 'goc26': bg_goc26})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
