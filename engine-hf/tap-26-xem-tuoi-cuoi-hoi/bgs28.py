# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
def bg_pk28(n):
    r = _rd.Random(n * 7 + 3)
    o = f'<g id="s{n}_far">' + _grad(n, 'pg', '#efe0c8', '#d8bc90') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#pg{n})"/>'
    o += '<rect x="90" y="360" width="300" height="400" rx="8" fill="#f8f0dc" stroke="#6a4020" stroke-width="12"/><path d="M130 700 q60 -200 120 -60 q40 -140 100 20" fill="none" stroke="#3a7a5a" stroke-width="10"/><circle cx="320" cy="430" r="36" fill="#e0a838"/>'
    o += '<rect x="640" y="300" width="340" height="460" rx="14" fill="#8a5a34" stroke="#3a1c08" stroke-width="10"/><path d="M810 300 V760 M640 530 H980" stroke="#3a1c08" stroke-width="7"/><circle cx="790" cy="540" r="9" fill="#e0b848"/><circle cx="830" cy="540" r="9" fill="#e0b848"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = _floor(n, '#a87850', '#4a2c14') + '<ellipse cx="540" cy="1660" rx="420" ry="150" fill="#c03a2a" opacity=".3"/>' + _fireflies(n, r, 1060, 1500, 4)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_giay28(n):
    r = _rd.Random(n * 5 + 9)
    o = f'<g id="s{n}_far">' + _grad(n, 'yg', '#f6e6bc', '#e0c488') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#yg{n})"/>'
    o += '<rect x="40" y="40" width="1000" height="1000" rx="30" fill="none" stroke="#a06a2a" stroke-width="8" opacity=".5"/>' + ''.join(f'<path d="M{x} 120 V1000" stroke="#c0983a" stroke-width="3" opacity=".25"/>' for x in range(120, 1000, 130))
    o += f'<circle cx="540" cy="120" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#d6b070"/><rect x="-300" y="1034" width="1680" height="14" fill="#8a5a24"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="24" fill="none" stroke="#a06a2a" stroke-width="4" opacity=".3"/>' for x in range(140, 1000, 200) for y in range(1200, 1900, 220)) + _fireflies(n, r, 1060, 1500, 4)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_den28(n):
    r = _rd.Random(n * 9 + 2)
    o = f'<g id="s{n}_far">' + _grad(n, 'dg', '#f8d8a8', '#e8a870') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#dg{n})"/>'
    o += '<rect x="390" y="380" width="300" height="260" rx="10" fill="#d83a2a" stroke="#7a1008" stroke-width="10"/><path d="M470 470 h140 M540 450 v150 M485 510 q55 70 110 0" fill="none" stroke="#ffd24a" stroke-width="12" stroke-linecap="round"/>'
    o += ''.join(f'<path d="M{x} -300 V80" stroke="#7a1a10" stroke-width="5"/><ellipse cx="{x}" cy="130" rx="40" ry="50" fill="#e03a2a" stroke="#7a1a10" stroke-width="6"/>' for x in (100, 980))
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = _floor(n, '#b05a38', '#4a1c10') + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_hien28(n):
    r = _rd.Random(n * 3 + 11)
    o = f'<g id="s{n}_far">' + _grad(n, 'hg', '#cfeaf6', '#fff1d0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#hg{n})"/>'
    o += '<path d="M-20 700 L300 420 L620 700Z" fill="#b8503a" stroke="#5a1a10" stroke-width="8"/><rect x="40" y="700" width="540" height="340" fill="#f2e2c4" stroke="#5a3a1a" stroke-width="8"/><rect x="250" y="800" width="120" height="240" rx="6" fill="#8a5a34" stroke="#3a1c08" stroke-width="7"/>'
    o += '<circle cx="850" cy="220" r="110" fill="#ffe9a0" opacity=".9"/><path d="M780 1040 q-40 -260 20 -400 q60 140 20 400Z M900 1040 q-30 -200 20 -300 q40 100 10 300Z" fill="#4a9a4a" stroke="#2a5a2a" stroke-width="6"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#cfae80"/><rect x="-300" y="1034" width="1680" height="14" fill="#7a5a30"/>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'pk28': bg_pk28, 'giay28': bg_giay28, 'den28': bg_den28, 'hien28': bg_hien28})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
