# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
# ---------- nền tập 25 ----------
def bg_lop25(n):
    r = _rd.Random(n * 7 + 11)
    o = f'<g id="s{n}_far">' + _grad(n, 'lg', '#f4efe0', '#e0d6bc') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#lg{n})"/>'
    o += '<rect x="80" y="330" width="920" height="460" rx="10" fill="#2f5a46" stroke="#6a4a2a" stroke-width="18"/><path d="M140 420 h300 M140 490 h220 M600 560 h300" stroke="#e8f0e0" stroke-width="7" opacity=".55" stroke-linecap="round"/><rect x="120" y="796" width="840" height="16" fill="#6a4a2a"/>'
    o += '<rect x="-60" y="260" width="130" height="300" fill="#b8e0f0" stroke="#6a4a2a" stroke-width="10"/><circle cx="960" cy="200" r="110" fill="#ffe9a0" opacity=".5"/>'
    o += '<rect x="-300" y="860" width="1680" height="180" fill="#c8a870"/></g>'
    near = _floor(n, '#b88a58', '#5a3a1c')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#5a3a1c" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 170))
    near += ''.join(f'<rect x="{x}" y="1500" width="300" height="26" rx="6" fill="#8a5a2a" stroke="#4a2c10" stroke-width="5"/><rect x="{x+30}" y="1526" width="14" height="150" fill="#6a4020"/><rect x="{x+256}" y="1526" width="14" height="150" fill="#6a4020"/>' for x in (60, 480, 780)) if False else ''
    near += _fireflies(n, r, 1060, 1500, 4)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_nha25(n):
    r = _rd.Random(n * 9 + 2)
    o = f'<g id="s{n}_far">' + _grad(n, 'ng', '#fbe0c0', '#f2c8a0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ng{n})"/>'
    o += '<rect x="-300" y="700" width="1680" height="340" fill="#b0603a" opacity=".5"/>'
    o += '<rect x="90" y="260" width="110" height="640" rx="6" fill="#c8301a" stroke="#5a1008" stroke-width="8"/><rect x="880" y="260" width="110" height="640" rx="6" fill="#c8301a" stroke="#5a1008" stroke-width="8"/><path d="M110 360 h70 M110 440 h70 M110 520 h70 M900 360 h70 M900 440 h70 M900 520 h70" stroke="#ffd24a" stroke-width="8"/>'
    o += '<path d="M300 760 q-20 -200 40 -330 M300 760 q60 -180 110 -280 M300 760 q130 -110 210 -170" stroke="#5a3a1c" stroke-width="12" fill="none"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="#ff8aa8" stroke="#b03a5a" stroke-width="4"/>' for x, y in ((340, 440), (410, 480), (300, 520), (500, 590), (380, 600), (330, 360)))
    o += '<rect x="620" y="300" width="260" height="300" rx="12" fill="#a8d8f0" stroke="#6a3a1c" stroke-width="14"/><path d="M750 300 V600 M620 450 H880" stroke="#6a3a1c" stroke-width="8"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/></g>'
    near = _floor(n, '#a0522d', '#4a2010')
    near += '<rect x="-300" y="1040" width="1680" height="14" fill="#3a1808"/>' + ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a2010" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 150))
    near += _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_dong25(n):
    r = _rd.Random(n * 5 + 9)
    o = f'<g id="s{n}_far">' + _grad(n, 'dg', '#ffd89a', '#f6f0c0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#dg{n})"/>'
    o += '<circle cx="540" cy="520" r="150" fill="#ffb84a" opacity=".85"/><path d="M-300 760 Q200 640 540 740 T1380 700 V1040 H-300Z" fill="#7a9a4a"/><path d="M-300 860 Q300 780 700 850 T1380 820 V1040 H-300Z" fill="#9ab85a"/>'
    o += '<rect x="780" y="520" width="12" height="260" fill="#5a3a1c"/><path d="M790 520 q-120 -60 -240 20 M790 520 q110 -80 230 0 M790 540 q-90 30 -150 120 M790 540 q90 40 150 120" stroke="#3a7a2a" stroke-width="20" fill="none" stroke-linecap="round"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#d8b050"/><rect x="-300" y="1034" width="1680" height="14" fill="#8a6a20"/>'
    near += ''.join(f'<path d="M{x} 1060 q-20 -90 10 -170 M{x+16} 1060 q10 -80 -4 -150 M{x-14} 1060 q-30 -70 -22 -130" stroke="#c89a20" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="{x+10}" cy="890" r="9" fill="#e8b830"/>' for x in range(-60, 1200, 80))
    near += ''.join(f'<path d="M-300 {y} H1380" stroke="#b89020" stroke-width="4" opacity=".45"/>' for y in range(1160, 2100, 120))
    near += _fireflies(n, r, 1100, 1600, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_sang25(n):
    r = _rd.Random(n * 3 + 13)
    o = f'<g id="s{n}_far">' + _grad(n, 'ag', '#fff0c0', '#ffb89a') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ag{n})"/>'
    o += f'<g class="s{n}_sun"><circle cx="540" cy="780" r="160" fill="#ffd24a" opacity=".95"/><circle cx="540" cy="780" r="260" fill="url(#gGlow)" opacity=".6"/></g>'
    o += '<path d="M-300 820 Q100 700 400 790 T900 760 T1380 800 V1040 H-300Z" fill="#6a8a5a"/><rect x="60" y="640" width="280" height="190" fill="#e8d8b0" stroke="#6a4a2a" stroke-width="8"/><path d="M30 640 L200 540 L370 640Z" fill="#a84a30" stroke="#4a1e10" stroke-width="7" stroke-linejoin="round"/><rect x="740" y="660" width="250" height="170" fill="#e8d8b0" stroke="#6a4a2a" stroke-width="8"/><path d="M710 660 L865 570 L1020 660Z" fill="#a84a30" stroke="#4a1e10" stroke-width="7" stroke-linejoin="round"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#a8b86a"/><rect x="-300" y="1034" width="1680" height="14" fill="#5a6a2a"/><path d="M340 1040 L120 2100 H980 L760 1040Z" fill="#d8c890" opacity=".7"/>'
    near += ''.join(f'<path d="M{x} 1070 q-10 -50 6 -80 M{x+14} 1070 q8 -40 -2 -70" stroke="#5a8a3a" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in range(30, 1080, 90))
    near += _fireflies(n, r, 1100, 1600, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'lop25': bg_lop25, 'nha25': bg_nha25, 'dong25': bg_dong25, 'sang25': bg_sang25})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
