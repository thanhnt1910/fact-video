# ---------- nền đêm tập 22 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def bg_ngu22(n):
    r = _rd.Random(n * 7 + 1)
    o = f'<g id="s{n}_far">' + _grad(n, 'pn', '#262650', '#403a74') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#pn{n})"/>'
    o += ''.join(f'<rect x="{x}" y="0" width="40" height="1040" fill="#34346a" opacity=".5"/>' for x in range(-10, 1100, 90))
    o += '<rect x="580" y="220" width="400" height="460" fill="#16204a" stroke="#6a4a2a" stroke-width="14"/><path d="M780 220 V680 M580 450 H980" stroke="#6a4a2a" stroke-width="10"/>' + _moon(840, 330, 70) + _stars(n, 8, 420)
    o += '<path d="M550 190 q70 200 20 520 H660 q-30 -300 40 -520Z" fill="#7a3a5a" stroke="#2a1030" stroke-width="6"/><path d="M1010 190 q-70 200 -20 520 H900 q30 -300 -40 -520Z" fill="#7a3a5a" stroke="#2a1030" stroke-width="6"/>'
    o += '<rect x="60" y="420" width="300" height="400" fill="#4a3a2a" stroke="#1a1008" stroke-width="8"/><rect x="80" y="440" width="260" height="170" fill="#e8d8b0"/><path d="M110 490 h200 M110 540 h200" stroke="#9a8a6a" stroke-width="10"/>'
    o += f'<circle cx="140" cy="720" r="200" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/><rect x="110" y="690" width="60" height="110" rx="12" fill="#c8a04a" stroke="#4a2a10" stroke-width="6"/><circle cx="140" cy="690" r="32" fill="#ffe27a" class="s{n}_fl"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#3a2a22"/><rect x="-300" y="1034" width="1680" height="14" fill="#140a06"/>' + ''.join(f'<path d="M-300 {1040+k*74} H1380" stroke="#1a0e0a" stroke-width="4" opacity=".6"/>' for k in range(15))
    near += '<ellipse cx="540" cy="1560" rx="440" ry="180" fill="#5a3a7a" stroke="#1a0a2a" stroke-width="9"/><ellipse cx="540" cy="1560" rx="350" ry="130" fill="none" stroke="#c8a0e0" stroke-width="6" opacity=".6"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#cfe0ff" opacity=".4"/>' for _ in range(12)) + '</g>' + _fireflies(n, r, 1060, 1700, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_sandem22(n):
    r = _rd.Random(n * 11 + 4)
    o = f'<g id="s{n}_far">' + _grad(n, 'sd', '#08102a', '#2c3a70') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#sd{n})"/>' + _stars(n, 30, 520) + _moon(820, 230, 84)
    o += '<path d="M-300 760 q300 -60 600 0 t600 0 t600 0 V1040 H-300Z" fill="#101c34"/>'
    # nhà
    o += '<rect x="-30" y="560" width="440" height="480" fill="#3a2e44" stroke="#120a1a" stroke-width="8"/><path d="M-60 560 L190 400 L440 560Z" fill="#2a1e34" stroke="#120a1a" stroke-width="8" stroke-linejoin="round"/>'
    o += f'<rect x="110" y="660" width="130" height="130" fill="#ffd27a" stroke="#120a1a" stroke-width="8" class="s{n}_fl"/><path d="M175 660 V790 M110 725 H240" stroke="#120a1a" stroke-width="6"/><circle cx="175" cy="730" r="240" fill="url(#gGlow)" opacity=".4" class="s{n}_fl"/>'
    # chuối
    o += '<g transform="translate(940,1040)"><path d="M0 0 V-330" stroke="#1a3a2a" stroke-width="24"/><path d="M0 -330 q-130 -20 -190 60 M0 -330 q130 -20 190 60 M0 -330 q-90 -90 -170 -90 M0 -330 q90 -90 170 -90" stroke="#2a6a42" stroke-width="30" fill="none" stroke-linecap="round"/></g>'
    # hàng rào
    o += '<rect x="-300" y="900" width="1680" height="14" fill="#4a3022"/>' + ''.join(f'<rect x="{x}" y="800" width="30" height="240" rx="8" fill="#5a3a28" stroke="#1a0e08" stroke-width="5"/>' for x in range(-20, 1100, 64))
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#16281e"/><rect x="-300" y="1034" width="1680" height="12" fill="#06100a"/>'
    near += ''.join(f'<path d="M{r.randint(-20,1100)} {r.randint(1100,1900)} l-8 -40 M{r.randint(-20,1100)} {r.randint(1100,1900)} l8 -44" stroke="#2a4a34" stroke-width="5"/>' for _ in range(30))
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_hien22(n):
    r = _rd.Random(n * 5 + 9)
    o = f'<g id="s{n}_far">' + _grad(n, 'hn', '#2a2030', '#4a3040') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#hn{n})"/>'
    o += ''.join(f'<path d="M-300 {y} H1380" stroke="#1a1018" stroke-width="4" opacity=".5"/>' for y in range(60, 1040, 60))
    o += '<rect x="250" y="120" width="580" height="920" rx="10" fill="#5a3418" stroke="#1a0c04" stroke-width="12"/><path d="M540 120 V1040" stroke="#1a0c04" stroke-width="10"/><rect x="290" y="170" width="220" height="360" rx="8" fill="none" stroke="#3a2008" stroke-width="8"/><rect x="570" y="170" width="220" height="360" rx="8" fill="none" stroke="#3a2008" stroke-width="8"/>'
    o += '<rect x="480" y="610" width="40" height="100" rx="8" fill="#c8a04a" stroke="#3a2008" stroke-width="5"/>'
    o += f'<g class="s{n}_sw" data-x="140"><path d="M140 0 V120" stroke="#1a0c04" stroke-width="6"/><ellipse cx="140" cy="210" rx="56" ry="76" fill="#f0902a" stroke="#4a1a08" stroke-width="7"/><circle cx="140" cy="210" r="210" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/></g>'
    o += f'<g class="s{n}_sw" data-x="940"><path d="M940 0 V120" stroke="#1a0c04" stroke-width="6"/><ellipse cx="940" cy="210" rx="56" ry="76" fill="#f0902a" stroke="#4a1a08" stroke-width="7"/><circle cx="940" cy="210" r="210" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#6a5a52"/><rect x="-300" y="1034" width="1680" height="30" fill="#8a7a72" stroke="#2a1e1a" stroke-width="5"/>'
    near += ''.join(f'<path d="M-300 {1090+k*100} H1380" stroke="#3a2e2a" stroke-width="4" opacity=".6"/>' for k in range(10)) + ''.join(f'<path d="M{x} {1090+k*100} v100" stroke="#3a2e2a" stroke-width="4" opacity=".6"/>' for k in range(10) for x in range(40 + (60 if k % 2 else 0), 1100, 120))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#ffd27a" opacity=".4"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1700, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_rao22(n):
    r = _rd.Random(n * 3 + 8)
    o = f'<g id="s{n}_far">' + _grad(n, 'rn', '#0a0e26', '#30406e') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#rn{n})"/>' + _stars(n, 24, 440) + _moon(260, 220, 74)
    o += '<path d="M-300 700 q300 -80 600 0 t600 0 t600 0 V1040 H-300Z" fill="#0c1a30"/>'
    o += '<g transform="translate(900,1040)"><path d="M0 0 V-560" stroke="#2a2a34" stroke-width="18"/><path d="M0 -560 q-60 0 -80 30" stroke="#2a2a34" stroke-width="14" fill="none"/><circle cx="-84" cy="-520" r="30" fill="#ffd27a"/><circle cx="-84" cy="-520" r="230" fill="url(#gGlow)" class="' + f's{n}_fl' + '" opacity=".5"/></g>'
    o += '<rect x="-300" y="860" width="1680" height="12" fill="#3a2a20"/><rect x="-300" y="940" width="1680" height="12" fill="#3a2a20"/>' + ''.join(f'<path d="M{x} 780 V1040" stroke="#5a4028" stroke-width="22" stroke-linecap="round"/>' for x in range(-20, 1100, 56)) + ''.join(f'<path d="M{x} 780 l8 -14" stroke="#7a5a38" stroke-width="10" stroke-linecap="round"/>' for x in range(-20, 1100, 56))
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#2a2420"/><rect x="-300" y="1034" width="1680" height="12" fill="#0a0806"/>' + '<ellipse cx="300" cy="1540" rx="240" ry="50" fill="#2a3a5a" opacity=".7"/><ellipse cx="780" cy="1720" rx="200" ry="40" fill="#2a3a5a" opacity=".6"/>'
    near += ''.join(f'<circle cx="{r.randint(20,1060)}" cy="{r.randint(1090,1880)}" r="{r.randint(4,12)}" fill="#4a3e34"/>' for _ in range(22))
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'ngu22': bg_ngu22, 'sandem22': bg_sandem22, 'hien22': bg_hien22, 'rao22': bg_rao22})

def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
