# ---------- nền mới tập 19 (gian bếp sáng, bếp chiều, bếp lửa, góc kho, đồng lúa) ----------
def _brick(x, y, w, h, col='#a8583a', edge='#4a2010'):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{edge}" stroke-width="6"/>'
    for r in range(int(h // 60) + 1):
        yy = y + r * 60
        o += f'<path d="M{x} {yy} H{x+w}" stroke="{edge}" stroke-width="3" opacity=".6"/>'
        for c in range(int(w // 90) + 1):
            xx = x + c * 90 + (45 if r % 2 else 0)
            if x < xx < x + w: o += f'<path d="M{xx} {yy} v60" stroke="{edge}" stroke-width="3" opacity=".6"/>'
    return o
def _bowl(x, y, s=1.0, col='#f4ecd8', rim='#2a6aa8'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-48 -34 H48 Q44 18 0 18 Q-44 18 -48 -34Z" fill="{col}" stroke="#4a3a2a" stroke-width="5" stroke-linejoin="round"/><path d="M-40 -22 H40" stroke="{rim}" stroke-width="6"/></g>'
def _potj(x, y, s=1.0, col='#6a4a30'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-44 -90 Q-70 -50 -50 0 H50 Q70 -50 44 -90Z" fill="{col}" stroke="#2a1608" stroke-width="6" stroke-linejoin="round"/><rect x="-52" y="-104" width="104" height="18" rx="8" fill="#8a6a4a" stroke="#2a1608" stroke-width="5"/></g>'
def _garlic(x, y):
    return f'<path d="M{x} {y} q-22 -4 -20 22 q4 20 20 20 q16 0 20 -20 q2 -26 -20 -22Z" fill="#fff6e6" stroke="#9a8a6a" stroke-width="3"/><path d="M{x} {y} l0 -14" stroke="#9a8a6a" stroke-width="4"/>'
def _chili(x, y):
    return f'<path d="M{x} {y} q-16 30 -6 64 q12 -6 14 -20 q6 -26 -8 -44Z" fill="#e0301a" stroke="#6a0a08" stroke-width="3"/><path d="M{x} {y} l4 -12" stroke="#2a6a1a" stroke-width="5"/>'
def _hang(x, kind, n):
    o = f'<path d="M{x} 130 V250" stroke="#6a4a2a" stroke-width="5"/>'
    for k in range(5):
        y = 250 + k * 56
        o += (_garlic(x, y) if kind == 'g' else _chili(x - 4, y)) if k < 5 else ''
        o += f'<path d="M{x} {y-20} V{y+4}" stroke="#6a4a2a" stroke-width="4"/>' if k else ''
    return f'<g class="s{n}_sw" data-x="{x}">' + o + '</g>'
def _cat(x, y, s=1.0, n=0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path class="s{n}_tail" d="M70 -10 q70 -10 50 -80" stroke="#c8883a" stroke-width="20" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="-30" rx="80" ry="48" fill="#e8a24a" stroke="#4a2a10" stroke-width="6"/><path d="M-60 -50 q40 30 90 0" stroke="#b87a2a" stroke-width="8" fill="none"/>'
            '<circle cx="-70" cy="-70" r="38" fill="#e8a24a" stroke="#4a2a10" stroke-width="6"/><path d="M-100 -96 l8 -34 l26 22Z M-54 -104 l24 -28 l8 36Z" fill="#e8a24a" stroke="#4a2a10" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M-84 -72 q8 -8 16 0 M-62 -72 q8 -8 16 0" stroke="#2a1608" stroke-width="5" fill="none"/><path d="M-74 -56 l6 6 l6 -6" stroke="#8a2a2a" stroke-width="4" fill="none"/></g>')
def bg_bep19(n, v='day'):
    r = _rd.Random(n * 13 + 5)
    if v == 'day': top, bot, fl, win = '#f2dcae', '#d8b27a', '#b0703e', ('#8ad0f4', '#e8f8ff')
    elif v == 'eve': top, bot, fl, win = '#d89a68', '#9a6040', '#7a4a30', ('#3a3a7a', '#f0a050')
    else: top, bot, fl, win = '#c8785a', '#7a3a2a', '#6a3626', ('#2a2a4a', '#6a4a6a')
    o = f'<g id="s{n}_far"><defs><linearGradient id="kw{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient><linearGradient id="kg{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{win[0]}"/><stop offset="1" stop-color="{win[1]}"/></linearGradient></defs>'
    o += f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#kw{n})"/>'
    o += ''.join(f'<rect x="{x}" y="-300" width="5" height="1340" fill="#5a3a1c" opacity=".22"/>' for x in range(0, 1080, 135))
    o += '<rect x="-300" y="96" width="1680" height="50" fill="#5a3a1c" stroke="#2a1608" stroke-width="6"/>'
    o += _hang(140, 'g', n) + _hang(960, 'c', n) + _hang(300, 'c', n)
    # cửa sổ
    o += f'<g><rect x="690" y="330" width="270" height="340" rx="10" fill="url(#kg{n})" stroke="#4a2a10" stroke-width="12"/><path d="M825 330 V670 M690 500 H960" stroke="#4a2a10" stroke-width="10"/></g>'
    if v == 'day': o += f'<polygon class="s{n}_ml" points="700,670 950,670 1180,1040 520,1040" fill="#fffbe0" opacity=".18"/>'
    if v == 'eve': o += '<circle cx="240" cy="440" r="60" fill="#ffd27a"/><circle cx="240" cy="440" r="240" fill="url(#gGlow)" class="s%d_fl" opacity=".55"/>' % n
    # kệ bát
    o += '<rect x="30" y="640" width="500" height="24" fill="#6a4a2a" stroke="#2a1608" stroke-width="6"/><path d="M80 664 v40 M480 664 v40" stroke="#4a2a10" stroke-width="10"/>'
    o += _bowl(110, 640, 1.0) + _bowl(240, 640, .9, '#f4e0b8', '#c0301a') + _potj(380, 640, .95) + _bowl(480, 640, .8)
    o += '<path d="M60 560 H520" stroke="#4a2a10" stroke-width="5"/>' + ''.join(f'<path d="M{x} 560 v70 q0 18 -14 18" stroke="#4a2a10" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (140, 230, 330))
    # bếp
    o += _brick(820, 800, 330, 240) + '<rect x="800" y="780" width="370" height="30" fill="#6a3a22" stroke="#2a1008" stroke-width="6"/>'
    o += '<path d="M880 780 q-8 -50 20 -82 H1040 q28 32 20 82Z" fill="#4a4a50" stroke="#16161a" stroke-width="6"/><rect x="896" y="688" width="130" height="16" rx="8" fill="#5a5a62" stroke="#16161a" stroke-width="5"/>'
    o += f'<g class="s{n}_st">' + ''.join(f'<path d="M{x} 670 q-24 -40 0 -80 t0 -80" stroke="#f4f4f4" stroke-width="12" fill="none" stroke-linecap="round" opacity=".65"/>' for x in (930, 980)) + '</g>'
    if v == 'lua':
        o += f'<g class="s{n}_fl"><circle cx="965" cy="930" r="150" fill="url(#gGlow)" opacity=".9"/><path d="M930 1000 Q910 940 950 880 Q960 920 985 900 Q1010 940 1000 1000Z" fill="#ff9a2a" stroke="#8a2a10" stroke-width="5"/><path d="M945 1000 Q940 960 965 930 Q985 960 982 1000Z" fill="#ffe27a"/></g>'
    else:
        o += '<rect x="900" y="940" width="130" height="100" rx="16" fill="#2a1008"/><path d="M930 1030 q10 -30 20 0" stroke="#8a4a22" stroke-width="8" fill="none"/>'
    o += '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{fl}"/><rect x="-300" y="1034" width="1680" height="14" fill="#3a2010"/>'
    for k in range(12):
        yy = 1040 + k * 90; near += f'<path d="M-300 {yy} H1380" stroke="#3a2010" stroke-width="4" opacity=".5"/>'
        for c in range(-1, 14): near += f'<path d="M{c*100+(50 if k%2 else 0)} {yy} v90" stroke="#3a2010" stroke-width="3" opacity=".4"/>'
    near += '<ellipse cx="640" cy="1560" rx="340" ry="86" fill="#d8b868" stroke="#6a4a1a" stroke-width="7"/><ellipse cx="640" cy="1560" rx="250" ry="58" fill="none" stroke="#a88838" stroke-width="6"/><ellipse cx="640" cy="1560" rx="150" ry="32" fill="none" stroke="#a88838" stroke-width="5"/>'
    near += '<g transform="translate(930,1400)"><path d="M-110 0 Q-130 120 -70 150 H70 Q130 120 110 0Z" fill="#c8a058" stroke="#5a3a10" stroke-width="7"/>' + ''.join(f'<path d="M{x} 6 V146" stroke="#8a6a28" stroke-width="5"/>' for x in range(-80, 90, 40)) + '<ellipse cx="0" cy="0" rx="110" ry="26" fill="#e8c878" stroke="#5a3a10" stroke-width="7"/></g>'
    near += '<g transform="translate(120,1300)"><path d="M-70 0 Q-110 90 -60 150 H60 Q110 90 70 0Z" fill="#6a8aa8" stroke="#1a2a3a" stroke-width="7"/><ellipse cx="0" cy="0" rx="70" ry="18" fill="#8aaac8" stroke="#1a2a3a" stroke-width="7"/></g>'
    near += _cat(210, 1760, 1.15, n)
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#fffbe0" opacity=".5"/>' for _ in range(14)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def _sack(x, y, s=1.0, rice=True):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90 0 Q-110 -110 -70 -190 L-50 -214 Q0 -194 50 -214 L70 -190 Q110 -110 90 0Z" fill="#d8bf8a" stroke="#4a3010" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-50 -214 Q0 -170 50 -214" stroke="#4a3010" stroke-width="6" fill="none"/><path d="M-60 -100 H60 M-64 -60 H64" stroke="#b89a5a" stroke-width="4"/><circle cx="0" cy="-128" r="30" fill="#b84a2a" opacity=".8"/></g>')
def bg_kho19(n):
    r = _rd.Random(n * 9 + 3)
    o = f'<g id="s{n}_far"><defs><linearGradient id="kk{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4a2e"/><stop offset="1" stop-color="#3a2616"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#kk{n})"/>'
    o += ''.join(f'<rect x="{x}" y="-300" width="6" height="1340" fill="#1a0e06" opacity=".35"/>' for x in range(0, 1080, 120))
    o += '<rect x="880" y="200" width="30" height="300" fill="#fff0c0" opacity=".0"/><polygon class="s%d_ml" points="60,120 140,120 520,1040 380,1040" fill="#ffe8a0" opacity=".12"/>' % n
    o += '<rect x="30" y="460" width="360" height="22" fill="#2a1608"/><rect x="690" y="460" width="360" height="22" fill="#2a1608"/>'
    o += _potj(90, 460, .8, '#8a5a34') + _potj(210, 460, .7, '#7a4a2a') + _potj(320, 460, .75, '#9a6a3a') + _potj(760, 460, .8, '#8a5a34') + _potj(880, 460, .75, '#7a4a2a') + _potj(980, 460, .7, '#9a6a3a')
    o += f'<g class="s{n}_sw" data-x="540"><path d="M540 -40 V200" stroke="#2a1608" stroke-width="6"/><path d="M505 200 H575 L590 250 Q540 290 490 250Z" fill="#c8a24a" stroke="#2a1608" stroke-width="6" stroke-linejoin="round"/><circle cx="540" cy="250" r="150" fill="url(#gGlow)" class="s{n}_fl" opacity=".7"/><path d="M540 214 q-14 -22 0 -44 q14 22 0 44" fill="#ffe27a"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#4a3624"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0e06"/>'
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} q18 -10 34 0 M{r.randint(0,1080)} {r.randint(1090,1900)} q-16 -12 -30 -2" stroke="#c8a24a" stroke-width="4" fill="none" opacity=".7"/>' for _ in range(40))
    near += f'<polygon points="380,1040 700,1040 920,2100 160,2100" fill="#6a5438" opacity=".7"/>'
    near += '<g transform="translate(110,1720) scale(1.1)"><path d="M-120 -250 Q-190 -150 -140 -40 Q-120 0 -70 0 H70 Q120 0 140 -40 Q190 -150 120 -250Z" fill="#8a4a2a" stroke="#1a0a04" stroke-width="8"/><rect x="-136" y="-282" width="272" height="40" rx="14" fill="#6a3a1e" stroke="#1a0a04" stroke-width="8"/></g><g transform="translate(960,1650) scale(.9)"><path d="M-120 -250 Q-190 -150 -140 -40 Q-120 0 -70 0 H70 Q120 0 140 -40 Q190 -150 120 -250Z" fill="#7a4222" stroke="#1a0a04" stroke-width="8"/><rect x="-136" y="-282" width="272" height="40" rx="14" fill="#5a3016" stroke="#1a0a04" stroke-width="8"/></g>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffe8a0" opacity=".5"/>' for _ in range(14)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def _stalk(x, y, h, col):
    return f'<path d="M{x} {y} q4 {-h*.6} {h*.5} {-h}" stroke="#7a9a2a" stroke-width="4" fill="none"/><path d="M{x+h*.5} {y-h} q-6 14 -2 26 M{x+h*.5} {y-h} q10 10 8 24 M{x+h*.5} {y-h} q-14 4 -14 20" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'
def bg_ruong19(n):
    r = _rd.Random(n * 3 + 8)
    o = f'<g id="s{n}_far"><defs><linearGradient id="rf{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa8ee"/><stop offset="1" stop-color="#fff0c4"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#rf{n})"/>'
    o += '<circle cx="820" cy="360" r="90" fill="#fff6c0"/><circle cx="820" cy="360" r="260" fill="url(#gGlow)" opacity=".5"/>'
    o += ''.join(f'<g class="s{n}_cl"><ellipse cx="{cx}" cy="{cy}" rx="160" ry="42" fill="#fff" opacity=".9"/><ellipse cx="{cx+90}" cy="{cy-22}" rx="90" ry="34" fill="#fff" opacity=".9"/></g>' for cx, cy in ((200, 250), (600, 160)))
    o += '<path d="M-100 800 Q150 640 420 780 T900 720 T1180 800 V1040 H-100Z" fill="#5a9a6a"/><path d="M-100 860 Q250 760 640 850 T1180 830 V1040 H-100Z" fill="#7ab45a"/>'
    o += f'<g class="s{n}_bd">' + ''.join(f'<path d="M{x} {y} q14 -16 28 0 q14 -16 28 0" stroke="#2a2a3a" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((120, 520), (200, 470), (280, 540))) + '</g>'
    o += f'<g class="s{n}_gr">'
    for band, (yy, h, col) in enumerate(((900, 120, '#e0b83a'), (960, 150, '#e8c040'), (1030, 190, '#f0c848'))):
        o += f'<rect x="-300" y="{yy-h+20}" width="1680" height="{h}" fill="{col}" opacity=".55"/>'
        o += ''.join(_stalk(x, yy, h, '#d89a1a') for x in range(-40, 1120, 60 - band * 8))
    o += '</g>'
    o += '<path d="M60 1040 Q40 700 70 520" stroke="#5a4028" stroke-width="22" fill="none" stroke-linecap="round"/>' + ''.join(f'<path d="M70 520 q{dx} {dy} {dx*2} {dy+90}" stroke="#2a8a3a" stroke-width="14" fill="none" stroke-linecap="round"/>' for dx, dy in ((-90, -30), (90, -40), (-60, -70), (60, -80)))
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#9ab24a"/><rect x="-300" y="1034" width="1680" height="14" fill="#5a7a2a"/>'
    near += '<polygon points="380,1042 700,1042 980,2100 100,2100" fill="#c8a868" opacity=".9"/>'
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} l7 -28 l7 28" stroke="#4a7a2a" stroke-width="4" fill="none"/>' for _ in range(40))
    near += ''.join(f'<ellipse cx="{r.randint(0,1080)}" cy="{r.randint(1100,1900)}" rx="{r.randint(14,40)}" ry="{r.randint(5,12)}" fill="#b89048" opacity=".5"/>' for _ in range(12))
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'bep': lambda n: bg_bep19(n, 'day'), 'bep_e': lambda n: bg_bep19(n, 'eve'), 'bep_lua': lambda n: bg_bep19(n, 'lua'), 'kho': bg_kho19, 'ruong': bg_ruong19})
def bg_anim19(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 130';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.55,scale:.96,transformOrigin:'center'}},{{opacity:1,scale:1.05,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-60,opacity:.15,duration:1.6,repeat:{max(1,int(d/1.6))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_tail'))tl.fromTo('.s{n}_tail',{{rotation:-10,svgOrigin:'70 -10'}},{{rotation:12,svgOrigin:'70 -10',duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.1}},{{opacity:.24,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_gr'))tl.fromTo('.s{n}_gr',{{x:-10}},{{x:12,duration:1.8,yoyo:true,repeat:{max(1,int(d/1.8))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_cl'))tl.fromTo('.s{n}_cl',{{x:-30}},{{x:50,duration:6,ease:'none'}},{a:.2f});if(document.querySelector('.s{n}_bd'))tl.fromTo('.s{n}_bd',{{x:-60,y:10}},{{x:900,y:-40,duration:{max(d,3):.2f},ease:'none'}},{a:.2f});")
