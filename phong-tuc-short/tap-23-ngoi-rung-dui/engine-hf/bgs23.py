# ---------- nền tập 23 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_com23(n):
    r = _rd.Random(n * 5 + 2)
    o = f'<g id="s{n}_far">' + _grad(n, 'cg', '#f0c27a', '#c98a4e') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#cg{n})"/>'
    o += '<rect x="-300" y="700" width="1680" height="340" fill="#9a5a30" opacity=".55"/><path d="M-300 700 H1380" stroke="#5a2e14" stroke-width="8"/>'
    o += '<rect x="90" y="380" width="300" height="300" rx="10" fill="#7ab0d8" stroke="#6a3a1a" stroke-width="14"/><path d="M240 380 V680 M90 530 H390" stroke="#6a3a1a" stroke-width="10"/><circle cx="320" cy="460" r="36" fill="#ffe9a0" opacity=".9"/>'
    o += '<rect x="690" y="390" width="280" height="190" fill="#f6e6c0" stroke="#6a3a1a" stroke-width="10"/><path d="M720 470 q60 -60 120 0 t110 0 M720 530 h230" stroke="#b08a50" stroke-width="8" fill="none"/>'
    o += '<path d="M540 -300 V50" stroke="#5a2e14" stroke-width="6"/>' + f'<circle cx="540" cy="140" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/>' + '<ellipse cx="540" cy="120" rx="80" ry="62" fill="#e03a2a" stroke="#5a0a14" stroke-width="8"/><rect x="508" y="46" width="64" height="24" fill="#ffd24a" stroke="#5a0a14" stroke-width="6"/><path d="M515 176 v36 M540 180 v44 M565 176 v36" stroke="#ffd24a" stroke-width="8"/>'
    o += '</g>'
    near = _floor(n, '#a8663a', '#5a2e14')
    near += '<ellipse cx="540" cy="1580" rx="470" ry="190" fill="#d8b878" stroke="#7a5a2a" stroke-width="8"/>' + ''.join(f'<path d="M{80+k*40} 1420 Q540 1500 {80+k*40} 1740" stroke="#b8904a" stroke-width="4" fill="none" opacity=".6"/>' for k in range(0, 24))
    near += '<ellipse cx="540" cy="1590" rx="300" ry="112" fill="#8a2a1a" stroke="#3a0a08" stroke-width="8"/><ellipse cx="540" cy="1590" rx="240" ry="82" fill="none" stroke="#e8c88a" stroke-width="4" opacity=".7"/>'
    near += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="20" fill="#f6ecd0" stroke="#5a3a1a" stroke-width="5"/><ellipse cx="{x}" cy="{y-4}" rx="40" ry="12" fill="#e8d8a8"/>' for x, y in ((430, 1560), (650, 1560), (540, 1625), (470, 1610), (620, 1612)))
    near += f'<g class="s{n}_st">' + ''.join(f'<path d="M{x} 1530 q-18 -36 0 -64 t0 -60" stroke="#fff3d6" stroke-width="9" fill="none" stroke-linecap="round" opacity=".55"/>' for x in (450, 540, 630)) + '</g>' + _fireflies(n, r, 1060, 1400, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_nha23(n):
    r = _rd.Random(n * 9 + 4)
    o = f'<g id="s{n}_far">' + _grad(n, 'ng', '#cfe0b8', '#9ab888') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ng{n})"/>'
    o += ''.join(f'<rect x="{x}" y="0" width="26" height="700" fill="#b8cfa0" opacity=".5"/>' for x in range(-20, 1100, 110))
    o += '<rect x="360" y="370" width="360" height="250" fill="#f8f0d8" stroke="#6a4a2a" stroke-width="14"/><path d="M400 590 L500 480 L560 540 L620 460 L690 590Z" fill="#6aa86a" stroke="#3a6a3a" stroke-width="6"/><circle cx="650" cy="430" r="26" fill="#ffd24a"/>'
    o += '<rect x="40" y="560" width="420" height="30" rx="8" fill="#7a4a24" stroke="#3a1c0a" stroke-width="6"/><rect x="60" y="590" width="30" height="450" fill="#6a3c1c"/><rect x="410" y="590" width="30" height="450" fill="#6a3c1c"/>'
    o += '<rect x="780" y="620" width="240" height="30" rx="8" fill="#7a4a24" stroke="#3a1c0a" stroke-width="6"/><path d="M830 620 q-30 -130 20 -200 M900 620 q10 -150 -10 -230 M960 620 q40 -110 0 -190" stroke="#3a7a3a" stroke-width="10" fill="none"/><circle cx="850" cy="420" r="26" fill="#ff7a9a"/><circle cx="890" cy="390" r="26" fill="#ffd24a"/><circle cx="960" cy="430" r="26" fill="#ff7a9a"/><rect x="820" y="650" width="160" height="140" rx="30" fill="#4a7ab0" stroke="#1a2a4a" stroke-width="7"/>'
    o += f'<circle cx="540" cy="120" r="220" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/>' + '</g>'
    near = _floor(n, '#c8b48a', '#6a5a3a')
    near += ''.join(f'<path d="M{x} 1040 L{x-160} 2100" stroke="#6a5a3a" stroke-width="3" opacity=".4"/>' for x in range(-100, 1300, 120))
    near += '<ellipse cx="540" cy="1600" rx="430" ry="170" fill="#b8402a" stroke="#4a1208" stroke-width="9"/><ellipse cx="540" cy="1600" rx="340" ry="120" fill="none" stroke="#ffd24a" stroke-width="6" opacity=".7"/>'
    near += f'<g class="s{n}_st">' + ''.join(f'<path d="M{x} 1500 q-18 -36 0 -64 t0 -60" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".35"/>' for x in (430, 650)) + '</g>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_tiem23(n):
    r = _rd.Random(n * 3 + 8)
    o = f'<g id="s{n}_far">' + _grad(n, 'tg', '#e8e0c8', '#c8b890') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#tg{n})"/>'
    o += ''.join(f'<rect x="{x}" y="-300" width="90" height="480" fill="{c}"/>' for x, c in zip(range(-90, 1200, 90), ['#d84a3a', '#f6ecd0'] * 9))
    o += '<path d="M-300 180 q45 60 90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0" stroke="#7a2a1a" stroke-width="6" fill="#d84a3a"/>'
    for yy in (500, 690):
        o += f'<rect x="40" y="{yy}" width="1000" height="22" fill="#7a4a24" stroke="#3a1c0a" stroke-width="5"/>'
        for k in range(9):
            c = r.choice(['#4a8ab8', '#c8a04a', '#8a4a8a', '#5aa85a', '#d86a4a'])
            o += f'<rect x="{70+k*108}" y="{yy-110}" width="82" height="110" rx="14" fill="{c}" stroke="#2a1a10" stroke-width="5"/><rect x="{82+k*108}" y="{yy-80}" width="58" height="34" rx="6" fill="#f6ecd0" opacity=".8"/>'
    o += ''
    o += f'<circle cx="540" cy="300" r="300" fill="url(#gGlow)" class="s{n}_fl" opacity=".25"/></g>'
    near = _floor(n, '#8a8478', '#4a463c')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a463c" stroke-width="3" opacity=".4"/>' for x in range(-150, 1300, 150))
    near += '<rect x="-30" y="1330" width="330" height="270" rx="40" fill="#d8c898" stroke="#6a5a2a" stroke-width="8"/><path d="M0 1400 h270 M0 1460 h270" stroke="#a89868" stroke-width="5"/><rect x="800" y="1380" width="330" height="270" rx="40" fill="#d8c898" stroke="#6a5a2a" stroke-width="8"/><path d="M830 1450 h270 M830 1510 h270" stroke="#a89868" stroke-width="5"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1700, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_ao23(n):
    r = _rd.Random(n * 11 + 6)
    o = f'<g id="s{n}_far">' + _grad(n, 'ag', '#ffd9a8', '#c8a0d8') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ag{n})"/>'
    o += '<circle cx="820" cy="360" r="120" fill="#fff0c0" opacity=".9"/><path d="M-300 640 Q100 420 420 600 T900 520 T1380 640 V760 H-300Z" fill="#8a7ab0" opacity=".7"/><path d="M-300 700 Q200 540 520 690 T1380 660 V800 H-300Z" fill="#6a8a9a" opacity=".8"/>'
    o += ''.join(f'<path d="M{x} 760 q-20 -200 6 -420 M{x+30} 760 q10 -170 -10 -360" stroke="#4a7a4a" stroke-width="14" fill="none" stroke-linecap="round"/>' for x in (60, 1000))
    o += '<rect x="-300" y="760" width="1680" height="290" fill="#5a9ab0"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w//5}" fill="none" stroke="#e8f6ff" stroke-width="4" opacity=".6" class="s{n}_ml"/>' for x, y, w in ((200, 840, 110), (700, 900, 150), (420, 980, 90), (900, 1000, 120)))
    for x, y in ((150, 880), (520, 940), (880, 860), (330, 1000), (760, 1010)):
        o += f'<ellipse cx="{x}" cy="{y}" rx="70" ry="20" fill="#4a9a5a" stroke="#2a5a3a" stroke-width="5"/>'
    for x, y in ((520, 920), (880, 842)):
        o += f'<g><path d="M{x-40} {y} q40 -80 80 0 q-40 24 -80 0Z" fill="#ff9ac0" stroke="#a03a6a" stroke-width="5"/><path d="M{x-14} {y} q14 -70 28 0Z" fill="#ffd0e4" stroke="#a03a6a" stroke-width="4"/></g>'
    o += '</g>'
    near = _floor(n, '#9a6a3a', '#4a2a10')
    near += ''.join(f'<path d="M-300 {1040+k*120} H1380" stroke="#4a2a10" stroke-width="6" opacity=".7"/>' for k in range(10)) + ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a2a10" stroke-width="3" opacity=".3"/>' for x in range(-200, 1400, 260))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1600, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'com23': bg_com23, 'nha23': bg_nha23, 'tiem23': bg_tiem23, 'ao23': bg_ao23})

def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
