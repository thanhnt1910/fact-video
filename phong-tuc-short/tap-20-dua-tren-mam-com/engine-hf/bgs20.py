# ---------- nền mới tập 20 (gian nhà tối ăn cơm, gian nhà sáng, bàn thờ, ngõ đêm) ----------
def _altar_small(x, y, n, glow=True):
    o = f'<rect x="{x-170}" y="{y}" width="340" height="24" fill="#5a3418" stroke="#1a0a04" stroke-width="6"/><path d="M{x-130} {y+24} v60 M{x+130} {y+24} v60" stroke="#3a1c0a" stroke-width="10"/>'
    o += f'<path d="M{x-60} {y} v-30 q60 -30 120 0 v30Z" fill="#c8462a" stroke="#1a0a04" stroke-width="6"/><rect x="{x-14}" y="{y-80}" width="28" height="52" rx="6" fill="#d8a83a" stroke="#1a0a04" stroke-width="5"/>'
    o += f'<path d="M{x-120} {y-2} h40 v-40 h-40Z" fill="#fff0c0" stroke="#7a5a2a" stroke-width="4"/><path d="M{x+80} {y-2} h40 v-40 h-40Z" fill="#fff0c0" stroke="#7a5a2a" stroke-width="4"/>'
    if glow: o += f'<circle cx="{x}" cy="{y-40}" r="110" fill="url(#gGlow)" class="s{n}_fl" opacity=".6"/>'
    o += f'<g class="s{n}_st"><path d="M{x} {y-84} q-22 -36 0 -72 t0 -72" stroke="#f0e8d8" stroke-width="9" fill="none" stroke-linecap="round" opacity=".6"/></g>'
    return o
def bg_nha20(n, v='t'):
    r = _rd.Random(n * 11 + 4)
    if v == 't': top, bot, fl = '#6a4228', '#3a2418', '#3a2a1e'
    else: top, bot, fl = '#f4dcae', '#d6b078', '#a8723e'
    o = f'<g id="s{n}_far"><defs><linearGradient id="nw{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#nw{n})"/>'
    o += ''.join(f'<rect x="-300" y="{y}" width="1680" height="5" fill="#1a0e06" opacity=".25"/>' for y in range(60, 1040, 110))
    o += '<rect x="-300" y="60" width="1680" height="46" fill="#4a2a12" stroke="#1a0a04" stroke-width="6"/>'
    o += _altar_small(220, 520, n, v == 't')
    if v == 't':
        o += '<rect x="700" y="330" width="250" height="300" rx="10" fill="#1a2650" stroke="#2a1608" stroke-width="12"/><path d="M825 330 V630 M700 480 H950" stroke="#2a1608" stroke-width="9"/><circle cx="880" cy="420" r="36" fill="#fff6c0"/>'
        o += f'<g class="s{n}_sw" data-x="540"><path d="M540 106 V250" stroke="#2a1608" stroke-width="6"/><path d="M500 250 H580 L598 306 Q540 346 482 306Z" fill="#d8aa4a" stroke="#2a1608" stroke-width="6" stroke-linejoin="round"/><circle cx="540" cy="296" r="190" fill="url(#gGlow)" class="s{n}_fl" opacity=".75"/><path d="M540 262 q-16 -26 0 -52 q16 26 0 52" fill="#ffe27a"/></g>'
    else:
        o += '<rect x="660" y="260" width="340" height="780" fill="#7ac0f0" stroke="#4a2a10" stroke-width="14"/><rect x="660" y="700" width="340" height="340" fill="#7ab45a"/><path d="M660 700 q85 -60 170 0 t170 0" fill="#5a9a3a"/><path d="M830 260 V1040" stroke="#4a2a10" stroke-width="10"/><circle cx="900" cy="380" r="46" fill="#fff6c0"/>'
        o += f'<polygon class="s{n}_ml" points="660,1040 1000,1040 1180,1040 760,420" fill="#fffbe0" opacity=".16"/>'
        o += f'<g class="s{n}_sw" data-x="120"><path d="M120 106 V150" stroke="#2a1608" stroke-width="6"/><path d="M90 150 h60 l-9 56 h-42Z" fill="#e8402a" stroke="#4a0a08" stroke-width="6" stroke-linejoin="round"/></g>'
    o += '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{fl}"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0a04"/>'
    near += ''.join(f'<path d="M-300 {1040+k*70} H1380" stroke="#1a0a04" stroke-width="4" opacity=".4"/>' for k in range(16))
    near += '<ellipse cx="540" cy="1560" rx="420" ry="110" fill="#c8a860" stroke="#5a3a10" stroke-width="7"/><ellipse cx="540" cy="1560" rx="320" ry="80" fill="none" stroke="#a02a1a" stroke-width="9"/><ellipse cx="540" cy="1560" rx="220" ry="52" fill="none" stroke="#2a6a3a" stroke-width="8"/><ellipse cx="540" cy="1560" rx="120" ry="26" fill="none" stroke="#a02a1a" stroke-width="7"/>'
    near += dog(180, 1330, .9) if 'dog' in globals() else ''
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffe8a0" opacity=".45"/>' for _ in range(14)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_bantho20(n):
    r = _rd.Random(n * 7 + 1)
    o = f'<g id="s{n}_far"><defs><linearGradient id="bt{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a2a1e"/><stop offset="1" stop-color="#4a1410"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#bt{n})"/>'
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#d8a83a" stroke-width="4" opacity=".45"/>' for x in range(60, 1080, 120) for y in range(150, 1000, 150))
    o += ''
    o += f'<g class="s{n}_sw" data-x="90"><path d="M90 0 V160" stroke="#2a1608" stroke-width="6"/><ellipse cx="90" cy="230" rx="56" ry="76" fill="#e03a2a" stroke="#6a0a08" stroke-width="7"/><path d="M60 306 v40 M90 306 v50 M120 306 v40" stroke="#d8a83a" stroke-width="7"/></g>'
    o += f'<g class="s{n}_sw" data-x="990"><path d="M990 0 V160" stroke="#2a1608" stroke-width="6"/><ellipse cx="990" cy="230" rx="56" ry="76" fill="#e03a2a" stroke="#6a0a08" stroke-width="7"/><path d="M960 306 v40 M990 306 v50 M1020 306 v40" stroke="#d8a83a" stroke-width="7"/></g>'
    # bàn thờ
    o += '<rect x="90" y="820" width="900" height="40" rx="8" fill="#5a2a12" stroke="#1a0a04" stroke-width="8"/><rect x="130" y="860" width="820" height="180" fill="#7a1a14" stroke="#1a0a04" stroke-width="8"/><path d="M160 880 H920 M160 1000 H920" stroke="#d8a83a" stroke-width="6"/>' + txt(540, 965, 'NHỚ ƠN TỔ TIÊN', 54, '#e8b83a')
    o += '<g transform="translate(540,820)"><path d="M-80 0 q10 -60 80 -64 q70 4 80 64Z" fill="#c8883a" stroke="#1a0a04" stroke-width="7"/><rect x="-50" y="-100" width="100" height="40" rx="12" fill="#c8883a" stroke="#1a0a04" stroke-width="6"/></g>'
    for x in (220, 860):
        o += f'<g transform="translate({x},820)"><rect x="-22" y="-110" width="44" height="110" fill="#fff0c0" stroke="#7a5a2a" stroke-width="5"/><circle cx="0" cy="-160" r="80" fill="url(#gGlow)" class="s{n}_fl" opacity=".8"/><path d="M0 -112 q-14 -24 0 -48 q14 24 0 48" fill="#ffd24a"/></g>'
    o += f'<g class="s{n}_st"><path d="M540 700 q-24 -40 0 -80 t0 -80 t0 -80" stroke="#f4ecdc" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#3a1c10"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0a04"/>'
    near += ''.join(f'<path d="M-300 {1040+k*80} H1380" stroke="#1a0a04" stroke-width="4" opacity=".5"/>' for k in range(14))
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1100,1900)} q16 -10 30 0" stroke="#d8a83a" stroke-width="3" fill="none" opacity=".5"/>' for _ in range(20))
    near += '<ellipse cx="540" cy="1500" rx="360" ry="90" fill="#8a1a14" stroke="#d8a83a" stroke-width="7"/><ellipse cx="540" cy="1500" rx="250" ry="58" fill="none" stroke="#d8a83a" stroke-width="5"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffd27a" opacity=".5"/>' for _ in range(14)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_ngo20(n):
    r = _rd.Random(n * 5 + 9)
    o = f'<g id="s{n}_far"><defs><linearGradient id="ng{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1430"/><stop offset="1" stop-color="#3a4678"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#ng{n})"/>' + _stars(n) + _moon(780, 300, 100)
    # tường hai bên
    o += '<polygon points="-100,500 300,640 300,1040 -100,1040" fill="#5a4a46" stroke="#1a1018" stroke-width="6"/><polygon points="1180,500 780,640 780,1040 1180,1040" fill="#5a4a46" stroke="#1a1018" stroke-width="6"/>'
    o += '<path d="M-100 500 L300 640 M1180 500 L780 640" stroke="#2a1a18" stroke-width="30"/><path d="M-100 470 L300 610 L300 650 L-100 540Z M1180 470 L780 610 L780 650 L1180 540Z" fill="#8a3a2a" stroke="#1a1018" stroke-width="6"/>'
    o += ''.join(f'<path d="M{x} 700 h60 M{x+30} 700 v80" stroke="#3a2a28" stroke-width="4" opacity=".6"/>' for x in (20, 120, 220, 830, 930, 1030))
    # nhà cuối ngõ có cửa sổ sáng
    o += '<rect x="350" y="680" width="380" height="360" fill="#4a3a38" stroke="#1a1018" stroke-width="6"/><path d="M330 690 L540 560 L750 690Z" fill="#7a2e22" stroke="#1a1018" stroke-width="6" stroke-linejoin="round"/>'
    o += f'<rect x="470" y="780" width="140" height="130" fill="#ffd27a" stroke="#2a1608" stroke-width="8" class="s{n}_fl"/><path d="M540 780 V910 M470 845 H610" stroke="#2a1608" stroke-width="6"/><circle cx="540" cy="850" r="200" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/>'
    o += f'<g class="s{n}_sw" data-x="250"><path d="M250 520 V600" stroke="#2a1608" stroke-width="5"/><ellipse cx="250" cy="640" rx="34" ry="46" fill="#e8402a" stroke="#4a0a08" stroke-width="6"/></g><g class="s{n}_sw" data-x="830"><path d="M830 520 V600" stroke="#2a1608" stroke-width="5"/><ellipse cx="830" cy="640" rx="34" ry="46" fill="#e8402a" stroke="#4a0a08" stroke-width="6"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#3e3a46"/><rect x="-300" y="1034" width="1680" height="14" fill="#14101a"/>'
    near += '<polygon points="440,1040 640,1040 1020,2100 60,2100" fill="#5e586a" opacity=".9"/>' + ''.join(f'<path d="M{440-k*0} {1040+k*110} H{640+k*0}" stroke="none"/>' for k in range(1))
    near += ''.join(f'<ellipse cx="{r.randint(100,980)}" cy="{r.randint(1150,1900)}" rx="{r.randint(30,70)}" ry="{r.randint(8,16)}" fill="#7a86b8" opacity=".35"/>' for _ in range(6))
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} l7 -26 l7 26" stroke="#3a5a3a" stroke-width="4" fill="none"/>' for _ in range(24))
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'nha_t': lambda n: bg_nha20(n, 't'), 'nha_n': lambda n: bg_nha20(n, 'n'), 'ban_tho': bg_bantho20, 'ngo_dem': bg_ngo20})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
