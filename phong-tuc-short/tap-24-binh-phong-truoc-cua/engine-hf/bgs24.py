# ---------- nền tập 24 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_nha24(n):
    r = _rd.Random(n * 7 + 3)
    o = f'<g id="s{n}_far">' + _grad(n, 'hg', '#f3e8cc', '#dcc79c') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#hg{n})"/>'
    o += '<rect x="-300" y="720" width="1680" height="320" fill="#a8764a" opacity=".5"/><path d="M-300 720 H1380" stroke="#5a3a1c" stroke-width="8"/>'
    o += '<rect x="700" y="260" width="330" height="780" fill="#bfe0f0" stroke="#5a3a1c" stroke-width="16"/><path d="M700 700 Q860 560 1030 700 V1040 H700Z" fill="#7ab85a" opacity=".85"/><circle cx="930" cy="380" r="50" fill="#fff0b0"/>'
    o += '<rect x="660" y="230" width="30" height="810" fill="#6a3c1c"/><rect x="1030" y="230" width="30" height="810" fill="#6a3c1c"/><rect x="660" y="200" width="400" height="40" fill="#6a3c1c"/>'
    o += '<rect x="60" y="300" width="300" height="220" fill="#fff6dc" stroke="#6a3c1c" stroke-width="12"/><path d="M90 480 L170 380 L230 440 L290 360 L340 480Z" fill="#6aa86a" stroke="#3a6a3a" stroke-width="5"/>'
    o += '<rect x="400" y="320" width="200" height="320" rx="8" fill="#f4ead0" stroke="#7a5a30" stroke-width="8"/><path d="M430 380 h140 M430 430 h140 M430 480 h90" stroke="#b89a6a" stroke-width="8"/>'
    o += f'<circle cx="540" cy="120" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = _floor(n, '#8a4a30', '#3a1c10')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#3a1c10" stroke-width="3" opacity=".35"/>' for x in range(-150, 1300, 160))
    near += '<ellipse cx="540" cy="1620" rx="420" ry="160" fill="#d8c8a0" stroke="#7a5a2a" stroke-width="8"/><ellipse cx="540" cy="1620" rx="330" ry="110" fill="none" stroke="#a8884a" stroke-width="5" opacity=".6"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_hien24(n):
    r = _rd.Random(n * 13 + 5)
    o = f'<g id="s{n}_far">' + _grad(n, 'sg', '#a8d8f0', '#e8f0d0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#sg{n})"/>'
    o += '<circle cx="860" cy="260" r="90" fill="#fff0b0" opacity=".9"/><ellipse cx="260" cy="200" rx="150" ry="40" fill="#ffffff" opacity=".8"/><ellipse cx="420" cy="170" rx="100" ry="30" fill="#ffffff" opacity=".7"/>'
    o += '<rect x="120" y="360" width="840" height="680" fill="#f2e6c8" stroke="#6a4a2a" stroke-width="12"/><path d="M60 360 L540 200 L1020 360Z" fill="#b85a3a" stroke="#4a1e10" stroke-width="10" stroke-linejoin="round"/>' + ''.join(f'<path d="M{x} 360 L{x+8} 230" stroke="#8a3a22" stroke-width="5" opacity=".7"/>' for x in range(140, 960, 70))
    o += '<rect x="440" y="520" width="200" height="520" rx="10" fill="#6a3c1c" stroke="#2a1408" stroke-width="10"/><path d="M540 520 V1040" stroke="#2a1408" stroke-width="8"/><circle cx="510" cy="800" r="10" fill="#ffd24a"/><circle cx="570" cy="800" r="10" fill="#ffd24a"/>'
    o += '<rect x="170" y="520" width="200" height="180" fill="#9ad0f0" stroke="#6a4a2a" stroke-width="10"/><rect x="710" y="520" width="200" height="180" fill="#9ad0f0" stroke="#6a4a2a" stroke-width="10"/>'
    o += '<rect x="-40" y="600" width="110" height="440" fill="#c88a5a" stroke="#5a3a1c" stroke-width="8"/><rect x="1010" y="600" width="110" height="440" fill="#c88a5a" stroke="#5a3a1c" stroke-width="8"/>'
    o += f'<g class="s{n}_sw" data-x="80">' + '<path d="M80 100 q-10 -200 90 -240" stroke="#5a3a1c" stroke-width="12" fill="none"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#b89a6a"/><rect x="-300" y="1034" width="1680" height="14" fill="#5a4220"/>'
    near += ''.join(f'<path d="M{x} 1040 L{x-80+k*30} 2100" stroke="#8a6a3a" stroke-width="3" opacity=".4"/>' for k, x in enumerate(range(-100, 1300, 160)))
    near += '<path d="M440 1040 L260 2100 H820 L640 1040Z" fill="#a8a89a" stroke="#6a6a5a" stroke-width="6"/>' + ''.join(f'<path d="M{450-k*8} {1100+k*110} H{630+k*8}" stroke="#6a6a5a" stroke-width="4"/>' for k in range(9))
    near += ''.join(f'<path d="M{x} 1100 q-12 -50 0 -90 M{x+14} 1100 q4 -40 -6 -70" stroke="#4a8a3a" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (120, 200, 880, 960))
    near += _fireflies(n, r, 1060, 1500, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_ngo24(n):
    r = _rd.Random(n * 17 + 1)
    o = f'<g id="s{n}_far">' + _grad(n, 'og', '#ffd8a8', '#f4e8c8') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#og{n})"/>'
    o += '<rect x="-60" y="300" width="420" height="740" fill="#f0e6d0" stroke="#6a5a3a" stroke-width="10"/><path d="M-80 300 L150 190 L380 300Z" fill="#a84a30" stroke="#4a1e10" stroke-width="8" stroke-linejoin="round"/>'
    o += '<rect x="720" y="300" width="420" height="740" fill="#e8dcc0" stroke="#6a5a3a" stroke-width="10"/><path d="M700 300 L930 190 L1160 300Z" fill="#a84a30" stroke="#4a1e10" stroke-width="8" stroke-linejoin="round"/>'
    o += '<rect x="360" y="560" width="360" height="480" fill="#d8c8a0" stroke="#6a5a3a" stroke-width="8"/><path d="M360 560 Q540 440 720 560" fill="#b89a6a" stroke="#6a5a3a" stroke-width="8"/>'
    o += '<rect x="160" y="520" width="110" height="130" fill="#9ad0f0" stroke="#6a4a2a" stroke-width="8"/><rect x="800" y="520" width="110" height="130" fill="#9ad0f0" stroke="#6a4a2a" stroke-width="8"/>'
    o += f'<path d="M540 -300 V120" stroke="#5a3a1c" stroke-width="5"/><circle cx="540" cy="190" r="200" fill="url(#gGlow)" class="s{n}_fl" opacity=".4"/><ellipse cx="540" cy="170" rx="46" ry="56" fill="#ffd24a" stroke="#6a3a0a" stroke-width="7"/>'
    o += '</g>'
    near = _floor(n, '#9a8a6a', '#4a3a22')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a3a22" stroke-width="3" opacity=".4"/>' for x in range(-100, 1300, 140))
    near += _fireflies(n, r, 1060, 1500, 5) + f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(8)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_phong24(n):
    r = _rd.Random(n * 19 + 7)
    o = f'<g id="s{n}_far">' + _grad(n, 'pg', '#eef0f4', '#d2d8e0') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#pg{n})"/>'
    o += '<rect x="60" y="260" width="400" height="720" fill="#8a5a3a" stroke="#3a2010" stroke-width="12"/><rect x="90" y="290" width="340" height="660" fill="#b8825a"/><circle cx="410" cy="640" r="14" fill="#ffd24a"/>'
    o += '<rect x="600" y="280" width="420" height="320" fill="#a8d8f0" stroke="#5a6a7a" stroke-width="12"/><path d="M600 440 H1020 M810 280 V600" stroke="#5a6a7a" stroke-width="8"/><path d="M620 600 V520 h50 V470 h40 V600 M790 600 V500 h60 V540 h40 V600" fill="#8aa0b8" stroke="#5a6a7a" stroke-width="4"/>'
    o += '<rect x="560" y="640" width="500" height="30" rx="6" fill="#9a6a3a" stroke="#4a2c10" stroke-width="6"/><rect x="590" y="670" width="440" height="370" fill="#c8a070" stroke="#4a2c10" stroke-width="7"/><path d="M810 670 V1040 M590 860 H1030" stroke="#4a2c10" stroke-width="5"/>'
    o += f'<circle cx="540" cy="100" r="240" fill="url(#gGlow)" class="s{n}_fl" opacity=".3"/></g>'
    near = _floor(n, '#c8a878', '#6a4a22')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#6a4a22" stroke-width="3" opacity=".35"/>' for x in range(-100, 1300, 180))
    near += '<ellipse cx="540" cy="1640" rx="400" ry="150" fill="#6a8aa0" stroke="#2a3a4a" stroke-width="8"/><ellipse cx="540" cy="1640" rx="310" ry="104" fill="none" stroke="#cfe0ee" stroke-width="5" opacity=".6"/>'
    near += _fireflies(n, r, 1060, 1500, 5) + f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(8)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'nha24': bg_nha24, 'hien24': bg_hien24, 'ngo24': bg_ngo24, 'phong24': bg_phong24})

def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
