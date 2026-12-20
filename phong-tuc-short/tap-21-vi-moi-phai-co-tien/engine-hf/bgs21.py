# ---------- nền mới tập 21 (phòng khách Tết, đường phố ban ngày, phòng ấm, sân nhà có cây mai) ----------
def _mai(x, y, n, r, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 C-10 -120 30 -220 -30 -340 M-6 -150 C-80 -190 -120 -260 -150 -300 M10 -220 C70 -260 100 -330 150 -360" stroke="#5a3418" stroke-width="14" fill="none" stroke-linecap="round"/>'
    for _ in range(26):
        px, py = r.randint(-170, 170), r.randint(-380, -150)
        o += f'<g><circle cx="{px}" cy="{py}" r="17" fill="#ffd21e" stroke="#b07a0a" stroke-width="4"/><circle cx="{px}" cy="{py}" r="6" fill="#e07a1a"/></g>'
    return o + '</g>'
def bg_tet21(n):
    r = _rd.Random(n * 13 + 2)
    o = f'<g id="s{n}_far"><defs><linearGradient id="tt{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8402c"/><stop offset="1" stop-color="#8a2418"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#tt{n})"/>'
    o += ''.join(f'<path d="M{x} 60 q40 40 80 0" stroke="#e8b83a" stroke-width="5" fill="none" opacity=".5"/>' for x in range(-20, 1100, 80))
    o += '<rect x="-300" y="40" width="1680" height="30" fill="#5a1a10" stroke="#2a0a06" stroke-width="5"/>'
    for x in (70, 1010):
        o += f'<g class="s{n}_sw" data-x="{x}"><path d="M{x} 70 V150" stroke="#2a1608" stroke-width="6"/><ellipse cx="{x}" cy="230" rx="62" ry="82" fill="#f03a2a" stroke="#6a0a08" stroke-width="7"/><rect x="{x-30}" y="150" width="60" height="16" fill="#e8b83a" stroke="#6a3a08" stroke-width="4"/><path d="M{x-24} 312 v50 M{x} 312 v60 M{x+24} 312 v50" stroke="#e8b83a" stroke-width="8"/></g>'
    for x in (250, 830):
        o += f'<rect x="{x-52}" y="300" width="104" height="420" rx="6" fill="#d8a02a" stroke="#6a3a08" stroke-width="7"/><path d="M{x-30} 350 h60 M{x-30} 430 h60 M{x-30} 510 h60 M{x-30} 590 h60" stroke="#8a2418" stroke-width="12" opacity=".7"/>'
    o += '<rect x="400" y="300" width="280" height="300" rx="10" fill="#f6e2b4" stroke="#4a2a10" stroke-width="10"/><path d="M440 380 h200 M440 450 h200 M440 520 h200" stroke="#c8402a" stroke-width="12" opacity=".6"/>'
    o += f'<circle cx="540" cy="450" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#5a2c18"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0a04"/>'
    near += ''.join(f'<path d="M-300 {1040+k*70} H1380" stroke="#2a1008" stroke-width="4" opacity=".5"/>' for k in range(16))
    near += '<rect x="90" y="1360" width="900" height="400" rx="26" fill="#d8402a" stroke="#6a0a08" stroke-width="9"/><rect x="150" y="1420" width="780" height="280" rx="16" fill="none" stroke="#e8b83a" stroke-width="8"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffd27a" opacity=".5"/>' for _ in range(14)) + '</g>'
    near += _mai(900, 1300, n, r, 1.1)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_duong21(n):
    r = _rd.Random(n * 3 + 5)
    o = f'<g id="s{n}_far"><defs><linearGradient id="dn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ab4f0"/><stop offset="1" stop-color="#d8f0fa"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#dn{n})"/><circle cx="880" cy="250" r="90" fill="#fff6a0" stroke="#f0c020" stroke-width="8"/><circle cx="880" cy="250" r="200" fill="url(#gGlow)" opacity=".5"/>'
    o += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="130" ry="44" fill="#fff" opacity=".85"/><ellipse cx="{x+70}" cy="{y-22}" rx="90" ry="40" fill="#fff" opacity=".85"/>' for x, y in ((200, 220), (640, 420)))
    cols = ['#e8a86a', '#8ac0a0', '#f0d080', '#d88a8a', '#a0b8e0']
    x = -40
    while x < 1100:
        w = r.randint(150, 230); h = r.randint(260, 420); c = r.choice(cols)
        o += f'<rect x="{x}" y="{1040-h}" width="{w}" height="{h}" fill="{c}" stroke="#4a3a2a" stroke-width="6"/><path d="M{x-14} {1040-h} L{x+w/2} {1040-h-70} L{x+w+14} {1040-h}Z" fill="#a8402a" stroke="#4a1a0a" stroke-width="6" stroke-linejoin="round"/><rect x="{x+w/2-26}" y="{1040-h+60}" width="52" height="64" fill="#7ac0f0" stroke="#4a3a2a" stroke-width="5"/>'
        x += w + 10
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#8a8a92"/><rect x="-300" y="1034" width="1680" height="26" fill="#c8c8cc" stroke="#4a4a50" stroke-width="5"/>'
    near += '<rect x="-300" y="1380" width="1680" height="520" fill="#4a4a54"/>' + ''.join(f'<rect x="{x}" y="1630" width="120" height="16" rx="6" fill="#f4f0e0"/>' for x in range(-40, 1100, 220))
    near += ''.join(f'<path d="M{k} 1060 v300" stroke="#5a5a62" stroke-width="3" opacity=".5"/>' for k in range(0, 1080, 160))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff" opacity=".4"/>' for _ in range(10)) + '</g>'
    for x, y in ((120, 1040), (980, 1040)):
        near += f'<g transform="translate({x},{y})"><path d="M0 0 V-300" stroke="#5a3a1a" stroke-width="22" stroke-linecap="round"/><circle cx="0" cy="-340" r="95" fill="#5ab04a" stroke="#1a5a1a" stroke-width="7"/><circle cx="-70" cy="-290" r="62" fill="#4a9a3a" stroke="#1a5a1a" stroke-width="6"/><circle cx="68" cy="-286" r="62" fill="#6ac05a" stroke="#1a5a1a" stroke-width="6"/></g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_phong21(n):
    r = _rd.Random(n * 17 + 3)
    o = f'<g id="s{n}_far"><defs><linearGradient id="pf{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4e6c0"/><stop offset="1" stop-color="#a8c690"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#pf{n})"/>'
    o += ''.join(f'<rect x="{x}" y="0" width="60" height="1040" fill="#b8d0a0" opacity=".35"/>' for x in range(-20, 1100, 120))
    # kệ sách
    o += '<rect x="40" y="360" width="400" height="22" fill="#6a4020" stroke="#2a1608" stroke-width="6"/><rect x="40" y="650" width="400" height="22" fill="#6a4020" stroke="#2a1608" stroke-width="6"/>'
    bc = ['#c8402a', '#2a6ac0', '#e8b83a', '#4a9a4a', '#8a4aa8', '#e87a2a']
    for row, y0 in ((0, 360), (1, 650)):
        x = 60
        while x < 410:
            w = r.randint(28, 46); h = r.randint(150, 250); o += f'<rect x="{x}" y="{y0-h}" width="{w}" height="{h}" fill="{r.choice(bc)}" stroke="#2a1608" stroke-width="5"/>'; x += w + 4
    # đồng hồ treo tường
    o += f'<g transform="translate(930,170) scale(.6)"><circle r="130" fill="#fff6e0" stroke="#6a3a10" stroke-width="14"/><circle r="130" fill="url(#gGlow)" opacity=".25"/><path d="M0 0 V-84" stroke="#2a1608" stroke-width="12" stroke-linecap="round"/><path d="M0 0 L58 22" stroke="#2a1608" stroke-width="10" stroke-linecap="round"/><circle r="12" fill="#c8402a"/><g class="s{n}_sw" data-x="930"><path d="M-30 150 v60" stroke="#6a3a10" stroke-width="8"/><circle cx="-30" cy="220" r="26" fill="#d8aa4a" stroke="#6a3a10" stroke-width="6"/></g></g>'
    # cửa sổ có rèm
    o += '<rect x="560" y="520" width="360" height="360" fill="#9ad0f4" stroke="#6a3a10" stroke-width="12"/><path d="M740 520 V880 M560 700 H920" stroke="#6a3a10" stroke-width="9"/><path d="M540 500 q60 160 20 400 H640 q-20 -240 40 -400Z" fill="#e87a6a" stroke="#8a2a1a" stroke-width="6"/><path d="M940 500 q-60 160 -20 400 H840 q20 -240 -40 -400Z" fill="#e87a6a" stroke="#8a2a1a" stroke-width="6"/>'
    o += f'<polygon class="s{n}_ml" points="560,880 920,880 1100,1040 420,1040" fill="#fffbe0" opacity=".16"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#b8884a"/><rect x="-300" y="1034" width="1680" height="14" fill="#3a2008"/>'
    near += ''.join(f'<path d="M-300 {1040+k*72} H1380" stroke="#5a3a18" stroke-width="4" opacity=".45"/>' for k in range(16))
    near += '<rect x="170" y="1420" width="740" height="340" rx="30" fill="#2a8a8a" stroke="#0a3a3a" stroke-width="9"/><rect x="230" y="1470" width="620" height="240" rx="18" fill="none" stroke="#f4e8c0" stroke-width="8"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#fff6c0" opacity=".5"/>' for _ in range(12)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_san21(n):
    r = _rd.Random(n * 19 + 7)
    o = f'<g id="s{n}_far"><defs><linearGradient id="sn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ad0f0"/><stop offset="1" stop-color="#f6f0d0"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#sn{n})"/><circle cx="170" cy="230" r="80" fill="#fff6a0" stroke="#f0c020" stroke-width="7"/><circle cx="170" cy="230" r="190" fill="url(#gGlow)" opacity=".5"/>'
    o += '<rect x="-300" y="640" width="1680" height="400" fill="#d89a6a" stroke="#5a2a14" stroke-width="7"/>'
    o += ''.join(f'<path d="M-300 {y} H1380" stroke="#7a3a1e" stroke-width="4" opacity=".6"/>' for y in range(690, 1040, 50))
    o += ''.join(f'<path d="M{x} {y} v50" stroke="#7a3a1e" stroke-width="4" opacity=".6"/>' for y in range(640, 1000, 100) for x in range(-100 + (50 if (y // 100) % 2 else 0), 1200, 100))
    o += '<path d="M-300 640 q200 -60 400 0 t400 0 t400 0 t400 0" fill="#e0b080" stroke="#5a2a14" stroke-width="7"/>'
    o += _mai(780, 1020, n, r, 1.25)
    o += f'<g class="s{n}_sw" data-x="200"><path d="M200 0 V140" stroke="#2a1608" stroke-width="6"/><ellipse cx="200" cy="210" rx="56" ry="74" fill="#f03a2a" stroke="#6a0a08" stroke-width="7"/><path d="M174 284 v40 M200 284 v50 M226 284 v40" stroke="#e8b83a" stroke-width="7"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#c8b890"/><rect x="-300" y="1034" width="1680" height="14" fill="#5a3a18"/>'
    near += ''.join(f'<path d="M-300 {1040+k*90} H1380" stroke="#8a7a50" stroke-width="4" opacity=".6"/>' for k in range(13))
    near += ''.join(f'<path d="M{(x+(60 if k%2 else 0))%1200-60} {1040+k*90} v90" stroke="#8a7a50" stroke-width="4" opacity=".6"/>' for k in range(13) for x in range(0, 1200, 120))
    near += ''.join(f'<circle cx="{r.randint(40,1040)}" cy="{r.randint(1090,1850)}" r="{r.randint(6,12)}" fill="#ffd21e" opacity=".8"/>' for _ in range(10))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#fff" opacity=".5"/>' for _ in range(10)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'tet21': bg_tet21, 'duong21': bg_duong21, 'phong21': bg_phong21, 'san21': bg_san21})

def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
