# ---------- nền mới tập 15 (không dùng lại nền tập trước) ----------
def _stars(n, cnt=34, ymax=480):
    return ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%ymax}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(cnt))
def _moon(x, y, r=84):
    return f'<circle cx="{x}" cy="{y}" r="{r*2.3:.0f}" fill="#f4eed8" opacity=".09"/><circle cx="{x}" cy="{y}" r="{r}" fill="#f6f0dc"/><circle cx="{x-24}" cy="{y-18}" r="14" fill="#e2dcc4" opacity=".6"/><circle cx="{x+22}" cy="{y+20}" r="10" fill="#e2dcc4" opacity=".5"/>'
def _fireflies(n, r, y0=1060, y1=1700, k=12):
    return ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(y0,y1)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(k))

def bg_san(n):   # sân nhà lúc chiều tà
    r = _rd.Random(n * 5 + 1); edge = '#2a1408'
    o = f'<g id="s{n}_far"><defs><linearGradient id="gDk{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a7a"/><stop offset=".3" stop-color="#d0587a"/><stop offset=".62" stop-color="#f6a05a"/><stop offset="1" stop-color="#fbd08a"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDk{n})"/>'
    o += '<circle cx="250" cy="760" r="230" fill="url(#gSun)" opacity=".75"/><circle cx="250" cy="760" r="90" fill="#fff0b0"/>' + cloud(620, 300, 1.2, .55) + cloud(120, 420, .8, .45) + cloud(900, 520, .9, .4)
    o += '<path d="M-100 860 Q200 740 480 830 T1180 800 L1180 1040 L-100 1040Z" fill="#7a4a6a"/><path d="M-100 930 Q300 850 640 920 T1180 900 L1180 1040 L-100 1040Z" fill="#5a3a4a"/>'
    # nhà ngói phía sau
    o += f'<rect x="300" y="730" width="520" height="310" fill="#e0c090" stroke="{edge}" stroke-width="6"/><path d="M250 740 L350 600 L770 600 L870 740Z" fill="#8a3a22" stroke="{edge}" stroke-width="6"/>' + ''.join(f'<path d="M{330+k*60} 610 L{300+k*60} 735" stroke="#6a2a18" stroke-width="3"/>' for k in range(8))
    o += f'<rect x="500" y="800" width="130" height="240" fill="#3a1e10" stroke="{edge}" stroke-width="5"/><rect x="340" y="790" width="100" height="100" fill="#fbe6a8" stroke="{edge}" stroke-width="5"/><path d="M390 790 v100 M340 840 h100" stroke="{edge}" stroke-width="4"/>'
    # cây cau + giàn mướp
    o += f'<g id="s{n}_cau"><path d="M70 1040 Q50 700 80 380" stroke="#6a4a2a" stroke-width="30" fill="none" stroke-linecap="round"/>' + ''.join(f'<path d="M80 380 q{dx} {dy} {dx*2} {dy+60}" stroke="#2a6a2a" stroke-width="10" fill="none" stroke-linecap="round"/>' for dx, dy in ((-110, -30), (-70, -90), (110, -30), (70, -90), (0, -110))) + '</g>'
    o += f'<g id="s{n}_gian"><path d="M900 1040 V720 M1060 1040 V720 M880 720 H1100" stroke="#6a4a2a" stroke-width="14" fill="none"/>' + ''.join(f'<ellipse cx="{900+k*28}" cy="{730+(k%3)*14}" rx="30" ry="18" fill="#3f8a3a" opacity=".9"/>' for k in range(8)) + ''.join(f'<ellipse cx="{920+k*70}" cy="{800+k%2*30}" rx="10" ry="46" fill="#9ac24a" stroke="#2a4a1a" stroke-width="3"/>' for k in range(3)) + '<circle cx="960" cy="760" r="9" fill="#ffd24a"/><circle cx="1030" cy="770" r="9" fill="#ffd24a"/></g></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#c8a070"/><rect x="-300" y="1034" width="1680" height="14" fill="#8a6a44"/>'
    for k in range(9): near += f'<path d="M-300 {1090+k*95} L1380 {1090+k*95}" stroke="#a88050" stroke-width="4" opacity=".7"/>'
    for k in range(30): near += f'<rect x="{r.randint(0,1000)}" y="{r.randint(1070,1900)}" width="{r.randint(40,70)}" height="26" fill="#b88a58" stroke="#8a6a44" stroke-width="3" opacity=".7"/>'
    near += '<ellipse cx="600" cy="1280" rx="90" ry="26" fill="#9a7a50"/><ellipse cx="600" cy="1255" rx="64" ry="50" fill="#b86a3a" stroke="#3a1a0c" stroke-width="6"/>'
    near += ''.join(f'<ellipse class="s{n}_hen" cx="{x}" cy="{y}" rx="26" ry="18" fill="#e8d0a0" stroke="#5a3a1a" stroke-width="3"/><circle cx="{x-26}" cy="{y-14}" r="10" fill="#d8402a"/>' for x, y in ((180, 1500), (760, 1620)))
    return o + f'<g id="s{n}_near">{near}</g>'

def _wall(n, edge):
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="#1c120d"/>'
    o += f'<rect x="-40" y="360" width="1160" height="690" fill="#6a4630" stroke="{edge}" stroke-width="6"/>' + ''.join(f'<path d="M{-40+k*105} 360 V1050" stroke="#573828" stroke-width="3" opacity=".8"/>' for k in range(12))
    o += f'<path d="M-60 360 L1140 360 L1140 300 L-60 300Z" fill="#3a2418" stroke="{edge}" stroke-width="6"/><path d="M180 300 V360 M540 300 V360 M900 300 V360" stroke="{edge}" stroke-width="6"/>'
    return o
def bg_nha(n, v='cua'):
    r = _rd.Random(n * 3 + 9); edge = '#120a06'; o = _wall(n, edge)
    if v == 'cua':   # cửa mở ra đêm trăng + cửa sổ
        o += f'<rect x="700" y="520" width="240" height="520" fill="#1a2250" stroke="{edge}" stroke-width="8"/><circle cx="830" cy="640" r="52" fill="#f6f0dc"/>' + ''.join(f'<circle cx="{720+k*53}" cy="{560+(k*37)%120}" r="3" fill="#fff6d8"/>' for k in range(5)) + f'<path d="M700 760 Q820 700 940 760 L940 1040 L700 1040Z" fill="#14223a" opacity=".85"/><rect x="700" y="520" width="240" height="520" fill="none" stroke="#3a1e10" stroke-width="14"/>'
        o += f'<rect x="110" y="600" width="190" height="190" fill="#1a2250" stroke="{edge}" stroke-width="8"/><circle cx="205" cy="680" r="34" fill="#f6f0dc" opacity=".8"/><path d="M205 600 v190 M110 695 h190" stroke="#3a1e10" stroke-width="10"/>'
    elif v == 'tho':  # bàn thờ
        o += f'<rect x="250" y="520" width="580" height="30" fill="url(#gWood)" stroke="{edge}" stroke-width="5"/><rect x="270" y="550" width="540" height="190" fill="#a8302a" stroke="{edge}" stroke-width="5"/><path d="M270 590 H810" stroke="#e0b24a" stroke-width="6"/>'
        o += f'<rect x="480" y="300" width="120" height="170" fill="#e8d6a8" stroke="{edge}" stroke-width="6"/><circle cx="540" cy="380" r="30" fill="#6a5040"/><path d="M490 460 q50 -60 100 0Z" fill="#6a5040"/>'
        o += f'<ellipse cx="540" cy="508" rx="48" ry="16" fill="#c8a050" stroke="{edge}" stroke-width="5"/><path d="M500 508 v14 h80 v-14" fill="#a07a30"/>' + ''.join(f'<path d="M{510+k*30} 502 v-64" stroke="#a8641e" stroke-width="5"/><circle cx="{510+k*30}" cy="438" r="6" fill="#ff5a2a"/>' for k in range(3))
        o += f'<g id="s{n}_sm">' + ''.join(f'<path d="M{510+k*30} 430 q-24 -40 0 -80 t0 -80" stroke="#e8e8e8" stroke-width="6" fill="none" opacity=".55" stroke-linecap="round"/>' for k in range(3)) + '</g>'
        o += f'<path d="M330 520 v-90 q-24 -30 0 -60 q26 30 0 60" stroke="{edge}" stroke-width="4" fill="#f0a0b0"/><path d="M730 520 v-90 q-24 -30 0 -60 q26 30 0 60" stroke="{edge}" stroke-width="4" fill="#f0a0b0"/>'
        o += f'<rect x="110" y="640" width="130" height="130" fill="#1a2250" stroke="{edge}" stroke-width="7"/><path d="M175 640 v130 M110 705 h130" stroke="#3a1e10" stroke-width="8"/>'
    else:  # bếp
        o += f'<path d="M560 1040 V700 Q560 600 700 600 Q840 600 840 700 V1040Z" fill="#b8764a" stroke="{edge}" stroke-width="7"/><rect x="640" y="880" width="120" height="110" rx="40" fill="#1a0a04"/><circle id="s{n}_bf" cx="700" cy="950" r="90" fill="url(#gGlow)" opacity=".9"/><path d="M670 980 q10 -50 30 -60 q20 20 30 60Z" fill="#ff8a2a"/><path d="M684 980 q6 -30 16 -36 q10 12 16 36Z" fill="#ffe27a"/>'
        o += f'<ellipse cx="700" cy="690" rx="90" ry="26" fill="#2a2a2a" stroke="{edge}" stroke-width="6"/><path d="M610 690 Q610 790 700 800 Q790 790 790 690Z" fill="#3a3a3a" stroke="{edge}" stroke-width="6"/>'
        o += f'<g id="s{n}_sm">' + ''.join(f'<path d="M{660+k*40} 650 q-24 -40 0 -80 t0 -80" stroke="#d8d8d8" stroke-width="6" fill="none" opacity=".5" stroke-linecap="round"/>' for k in range(3)) + '</g>'
        o += f'<rect x="120" y="560" width="300" height="20" fill="url(#gWood)" stroke="{edge}" stroke-width="5"/><rect x="120" y="760" width="300" height="20" fill="url(#gWood)" stroke="{edge}" stroke-width="5"/>' + ''.join(f'<ellipse cx="{170+k*55}" cy="548" rx="24" ry="12" fill="#e8dcc0" stroke="{edge}" stroke-width="4"/>' for k in range(5)) + ''.join(f'<path d="M{150+k*60} 760 q0 -40 40 -40 q40 0 40 40Z" fill="#b8764a" stroke="{edge}" stroke-width="4"/>' for k in range(4))
        o += ''.join(f'<rect x="{480+k*8}" y="{1010-k*14}" width="70" height="12" rx="6" fill="#5a3a1a" stroke="{edge}" stroke-width="3"/>' for k in range(1))
    o += f'<path d="M540 300 V380" stroke="{edge}" stroke-width="4"/><circle id="s{n}_wl" cx="540" cy="430" r="200" fill="url(#gGlow)" opacity=".6"/><ellipse cx="540" cy="424" rx="30" ry="40" fill="#8a3a2a" stroke="{edge}" stroke-width="5" opacity=".75"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#7a4e2c"/><rect x="-300" y="1034" width="1680" height="14" fill="#a06c3c"/>'
    for k in range(10): near += f'<path d="M-300 {1090+k*92} L1380 {1090+k*92}" stroke="#5a381c" stroke-width="5" opacity=".8"/>'
    for k in range(8): near += f'<path d="M{140+k*130} {1090+(k%3)*92} v92" stroke="#5a381c" stroke-width="4" opacity=".6"/>'
    near += '<ellipse cx="540" cy="1560" rx="330" ry="120" fill="#c8a868" stroke="#5a3a1a" stroke-width="6"/><path d="M300 1560 H780 M340 1500 H740 M340 1620 H740" stroke="#a88848" stroke-width="4"/>'
    return o + f'<g id="s{n}_near">{near}</g>'

def bg_ao(n):   # bờ ao đêm trăng, cây đa, cầu ao
    r = _rd.Random(n * 11 + 2); edge = '#0a1210'
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>' + _moon(280, 300) + _stars(n)
    o += '<path d="M-100 700 Q200 620 520 680 T1180 650 L1180 800 L-100 800Z" fill="#14223a"/>' + hut(140, 740, 1.2) + hut(560, 730, 1.0) + '<rect x="124" y="706" width="16" height="14" fill="#ffd488"/><rect x="550" y="702" width="14" height="12" fill="#ffd488"/>'
    o += '<path d="M-100 780 Q300 740 640 790 T1180 770 L1180 1000 L-100 1000Z" fill="#12303e"/>'
    o += '<ellipse cx="300" cy="860" rx="120" ry="14" fill="#f6f0dc" opacity=".25"/><ellipse cx="300" cy="900" rx="80" ry="10" fill="#f6f0dc" opacity=".2"/><ellipse cx="300" cy="940" rx="50" ry="8" fill="#f6f0dc" opacity=".16"/>'
    o += ''.join(f'<g class="s{n}_lot"><ellipse cx="{x}" cy="{y}" rx="46" ry="12" fill="#2a6a3a" stroke="#0e2a1a" stroke-width="3"/><circle cx="{x+8}" cy="{y-8}" r="9" fill="#f0a0c0"/></g>' for x, y in ((520, 880), (700, 930), (150, 950)))
    o += f'<g id="s{n}_gia"><path d="M900 1040 Q880 800 930 560" stroke="#3a2a1a" stroke-width="64" fill="none" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#12342a" stroke="{edge}" stroke-width="5"/>' for x, y, rx, ry in ((930, 520, 200, 120), (800, 600, 150, 90), (1060, 590, 140, 90), (930, 430, 150, 90))) + ''.join(f'<path d="M{790+k*50} 640 q{(k%3-1)*10} 160 0 {260+(k%2)*60}" stroke="#2a1e12" stroke-width="5" fill="none"/>' for k in range(5)) + '</g>'
    o += f'<g id="s{n}_cau"><rect x="120" y="990" width="360" height="26" fill="#8a5a2a" stroke="{edge}" stroke-width="5"/><path d="M180 1016 V1060 M420 1016 V1060" stroke="#5a3a1a" stroke-width="12"/></g></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#2a3a2a"/><rect x="-300" y="1034" width="1680" height="14" fill="#3a4e3a"/><polygon points="300,1042 780,1042 1180,2100 -140,2100" fill="#4a4636" opacity=".85"/>'
    for k in range(7): near += f'<path d="M-300 {1110+k*130} L1380 {1110+k*130}" stroke="#1a2a1e" stroke-width="4" opacity=".35"/>'
    for i in range(14):
        gx, gy = r.randint(20, 1060), r.randint(1100, 1900); near += f'<path d="M{gx} {gy} q-6 -26 -14 -34 M{gx} {gy} q2 -30 4 -42 M{gx} {gy} q8 -22 18 -30" stroke="#1c3a2a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'

def bg_cong(n):   # cổng làng đêm
    r = _rd.Random(n * 13 + 6); edge = '#120a08'
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>' + _moon(860, 280) + _stars(n)
    o += '<path d="M-100 800 Q200 700 520 780 T1180 740 L1180 1040 L-100 1040Z" fill="#14223a"/>' + hut(120, 900, 1.1) + hut(960, 890, 1.0) + '<rect x="106" y="868" width="14" height="12" fill="#ffd488"/><rect x="950" y="860" width="14" height="12" fill="#ffd488"/>'
    o += f'<rect x="290" y="660" width="80" height="380" fill="#8a4a32" stroke="{edge}" stroke-width="7"/><rect x="710" y="660" width="80" height="380" fill="#8a4a32" stroke="{edge}" stroke-width="7"/>' + ''.join(f'<path d="M290 {700+k*60} h80 M710 {700+k*60} h80" stroke="#6a3a26" stroke-width="3"/>' for k in range(6))
    o += f'<path d="M240 670 Q540 560 840 670 L800 700 Q540 610 280 700Z" fill="#5a2a1e" stroke="{edge}" stroke-width="7"/><path d="M300 700 H780 V740 H300Z" fill="#7a3a28" stroke="{edge}" stroke-width="6"/>'
    o += f'<g id="s{n}_ld">' + ''.join(f'<path d="M{x} 740 V770" stroke="{edge}" stroke-width="4"/><ellipse cx="{x}" cy="810" rx="26" ry="36" fill="#d8402a" stroke="{edge}" stroke-width="5"/><circle cx="{x}" cy="810" r="90" fill="url(#gGlow)" opacity=".5"/>' for x in (410, 670)) + '</g>'
    for bx in (40, 1040):
        o += ''.join(f'<path d="M{bx+dx} 1040 Q{bx+dx+bend} 760 {bx+dx+bend*2} {540+k*40}" stroke="#0f2a24" stroke-width="20" fill="none" stroke-linecap="round"/>' for k, (dx, bend) in enumerate(((-50, -20), (0, 14), (50, 30), (-20, 40), (24, -26))))
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#26382c"/><rect x="-300" y="1034" width="1680" height="14" fill="#3a4e3a"/><polygon points="370,1042 710,1042 1180,2100 -100,2100" fill="#46473c" opacity=".9"/>'
    for k in range(7): near += f'<path d="M-300 {1110+k*130} L1380 {1110+k*130}" stroke="#12202a" stroke-width="4" opacity=".35"/>'
    for i in range(12): near += f'<ellipse cx="{r.randint(20,1060)}" cy="{r.randint(1100,1900)}" rx="{r.randint(8,18)}" ry="{r.randint(4,8)}" fill="#46473c" stroke="#12202a" stroke-width="2"/>'
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'san': bg_san, 'nha_cua': lambda n: bg_nha(n, 'cua'), 'nha_tho': lambda n: bg_nha(n, 'tho'), 'nha_bep': lambda n: bg_nha(n, 'bep'), 'ao': bg_ao, 'cong': bg_cong})
def bg_anim(n, a, d, k):
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
    for g in ('sm',):
        js(f"if(document.getElementById('s{n}_{g}'))tl.fromTo('#s{n}_{g}',{{y:6,opacity:.5}},{{y:-18,opacity:1,duration:1.4,yoyo:true,repeat:{max(1,int(d/1.4))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.getElementById('s{n}_wl'))tl.fromTo('#s{n}_wl',{{opacity:.5}},{{opacity:.8,duration:.3,yoyo:true,repeat:{max(1,int(d/.3))+1},ease:'sine.inOut'}},{a:.2f});if(document.getElementById('s{n}_bf'))tl.fromTo('#s{n}_bf',{{opacity:.7}},{{opacity:1,duration:.25,yoyo:true,repeat:{max(1,int(d/.25))+1}}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_hen',{{x:0}},{{x:40,duration:1.6,yoyo:true,repeat:{max(1,int(d/1.6))+1},ease:'sine.inOut'}},{a:.2f});tl.fromTo('.s{n}_lot',{{y:-3}},{{y:3,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.getElementById('s{n}_gia'))tl.fromTo('#s{n}_gia',{{rotation:-.8}},{{rotation:.8,svgOrigin:'900 1040',duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.getElementById('s{n}_ld'))tl.fromTo('#s{n}_ld',{{rotation:-2}},{{rotation:2,svgOrigin:'540 740',duration:1.8,yoyo:true,repeat:{max(1,int(d/1.8))+1},ease:'sine.inOut'}},{a:.2f});")
