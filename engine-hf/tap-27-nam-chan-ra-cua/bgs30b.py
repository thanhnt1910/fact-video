# ----- nền mới cho tập 27 (đa dạng bối cảnh) -----
def bg_dem29(n):
    r = _rd.Random(n * 11 + 1)
    o = _grad(n, 'dm', '#2c2c6a', '#0e0e34') + f'<g id="s{n}_far"><rect x="-300" y="-800" width="1680" height="1840" fill="url(#dm{n})"/>'
    o += ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(20,1060)}" cy="{r.randint(40,760)}" r="{r.choice([2,3,4])}" fill="#fff6c8"/>' for _ in range(26))
    o += f'<circle cx="840" cy="250" r="140" fill="url(#gGlow)" opacity=".5"/><circle cx="840" cy="250" r="86" fill="#fff3b8"/><circle cx="870" cy="232" r="86" fill="#2a2a66" opacity=".0"/></g>'
    return o + f'<g id="s{n}_near">{_floor(n, "#241c40", "#120e28")}</g>'
def bg_pho29(n):
    r = _rd.Random(n * 13 + 2)
    o = _grad(n, 'ps', '#bfe8ff', '#fff3b8') + f'<g id="s{n}_far"><rect x="-300" y="-800" width="1680" height="1840" fill="url(#ps{n})"/><circle cx="880" cy="280" r="100" fill="#fff6b0" opacity=".9"/>'
    o += f'<g class="s{n}_cl"><ellipse cx="260" cy="260" rx="110" ry="36" fill="#fff" opacity=".9"/><ellipse cx="330" cy="236" rx="70" ry="32" fill="#fff" opacity=".9"/></g>'
    o += '<path d="M-100 820 q200 -190 420 -40 q220 -170 440 -20 q200 -110 420 40 V1040 H-100Z" fill="#8cc468" opacity=".9"/>'
    o += ''.join(f'<g transform="translate({x},960)"><rect x="-10" y="-120" width="20" height="120" fill="#7a4a24"/><circle cx="0" cy="-150" r="64" fill="#5a9a44" stroke="#2a5a22" stroke-width="5"/></g>' for x in (370, 700))
    o += '</g>'
    return o + f'<g id="s{n}_near">{_floor(n, "#d8b684", "#a07a48")}</g>'
def bg_hien29(n):
    o, fl = _wall_floor(n, '#f3dcb0', '#dcb888', '#b8864e', '#5a3a1e', 'hn')
    o += '<rect x="170" y="330" width="740" height="710" fill="#6a3c1c"/><rect x="200" y="360" width="680" height="680" fill="url(#gHn%d)"/>' % n
    o += '<circle cx="700" cy="520" r="90" fill="#fff6b0" opacity=".9"/><path d="M200 880 q100 -150 220 -50 q80 -120 190 -30 q120 -80 270 20 V1040 H200Z" fill="#7ab45a" opacity=".85"/>'
    o += f'<g class="s{n}_cl"><ellipse cx="380" cy="470" rx="90" ry="28" fill="#fff" opacity=".85"/></g>'
    o += '<rect x="60" y="250" width="120" height="800" fill="#7a4a24" stroke="#4a2a10" stroke-width="6"/><rect x="900" y="250" width="120" height="800" fill="#7a4a24" stroke="#4a2a10" stroke-width="6"/><rect x="40" y="230" width="1000" height="60" rx="10" fill="#6a3c1c" stroke="#3a1c08" stroke-width="6"/></g>'
    defs = f'<defs><linearGradient id="gHn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#fff3b8"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{fl}{_decor(n, None)}</g>'
def bg_ky29(n):
    r = _rd.Random(n * 17 + 4)
    o, fl = _wall_floor(n, '#e8d2a8', '#bfa070', '#a88858', '#5a4428', 'ky')
    o += '<rect x="70" y="360" width="250" height="300" rx="8" fill="#e4dcc0" stroke="#7a5a34" stroke-width="12"/><path d="M195 360 V660 M70 510 H320" stroke="#7a5a34" stroke-width="7"/>'
    o += '<rect x="800" y="250" width="270" height="790" fill="#7a5a34"/><rect x="826" y="276" width="244" height="764" fill="#e8e0c0"/>' + _walldecor(n) + '</g>'
    vig = f'<defs><radialGradient id="vg{n}" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#3a2410" stop-opacity="0"/><stop offset="1" stop-color="#3a2410" stop-opacity=".65"/></radialGradient></defs>'
    return vig + o + f'<g id="s{n}_near">{fl}</g><rect x="-300" y="-300" width="1680" height="2540" fill="url(#vg{n})"/>'
def bg_chieu29(n):
    r = _rd.Random(n * 19 + 6)
    o, fl = _wall_floor(n, '#fbd096', '#e8905a', '#a8703e', '#4a2a14', 'ch')
    o += '<rect x="70" y="330" width="260" height="320" rx="8" fill="url(#gSs%d)" stroke="#7a4a24" stroke-width="12"/><path d="M200 330 V650 M70 490 H330" stroke="#7a4a24" stroke-width="7"/><circle cx="200" cy="560" r="60" fill="#ffd070" opacity=".9"/>' % n
    o += f'<circle cx="200" cy="480" r="300" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/>{_walldecor(n)}</g>'
    defs = f'<defs><linearGradient id="gSs{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a6a"/><stop offset="1" stop-color="#ffd890"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{fl}{_decor(n, r)}{_fireflies(n, r, 1060, 1500, 5)}</g>'
def bg_plan29(n):
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2540" fill="#efe3c6"/>' + ''.join(f'<path d="M{k*90-90} -300 V2300" stroke="#d8c8a0" stroke-width="2"/><path d="M-300 {k*90} H1400" stroke="#d8c8a0" stroke-width="2"/>' for k in range(0, 24)) + '</g>'
    return o + f'<g id="s{n}_near"></g>'
BGS_NEW.update({'dem29': bg_dem29, 'pho29': bg_pho29, 'hien29': bg_hien29, 'ky29': bg_ky29, 'chieu29': bg_chieu29, 'plan29': bg_plan29})

_CHK = '<g><ellipse cx="0" cy="-34" rx="34" ry="26" fill="#c8602a" stroke="#5a2a10" stroke-width="5"/><circle cx="-30" cy="-64" r="17" fill="#c8602a" stroke="#5a2a10" stroke-width="5"/><path d="M-46 -64 l-16 6 l16 6Z" fill="#f0b020"/><path d="M-32 -82 q4 -12 10 0" stroke="#d02a1a" stroke-width="6" fill="none"/><circle cx="-34" cy="-66" r="3" fill="#2a1408"/><path d="M-6 -40 q-10 20 -30 14" fill="#a8481a" stroke="#5a2a10" stroke-width="3"/><path d="M-10 -6 v10 M10 -6 v10" stroke="#e0a020" stroke-width="5"/></g>'
def _decor(n, r):
    rug = '<ellipse cx="560" cy="1210" rx="330" ry="46" fill="#a8382a" stroke="#5a1a10" stroke-width="6"/><ellipse cx="560" cy="1210" rx="250" ry="30" fill="none" stroke="#f2c864" stroke-width="5" stroke-dasharray="18 14"/>'
    shoes = '<g transform="translate(120,1170)"><ellipse cx="0" cy="0" rx="36" ry="14" fill="#6a4a2a" stroke="#2a1408" stroke-width="4"/><ellipse cx="70" cy="6" rx="36" ry="14" fill="#6a4a2a" stroke="#2a1408" stroke-width="4"/></g>'
    bas = '<g transform="translate(930,1170)"><path d="M-60 -60 Q0 -110 60 -60 L48 0 H-48Z" fill="#c8963a" stroke="#6a4a14" stroke-width="5"/><path d="M-50 -34 H50 M-44 -16 H44" stroke="#8a6a24" stroke-width="4"/></g>'
    chk = f'<g class="s{n}_chk" transform="translate(-120,1130) scale(-.9,.9)">{_CHK}</g>'
    chicks = ''.join(f'<g class="s{n}_chc" transform="translate({-260-k*95},{1150+k*6}) scale(-.4,.4)"><g class="s{n}_chh">{_CHK}</g></g>' for k in range(3))
    cat = (f'<g transform="translate(760,1225)"><ellipse cx="0" cy="-26" rx="42" ry="24" fill="#e8a24a" stroke="#5a3410" stroke-width="5"/><circle cx="-40" cy="-50" r="20" fill="#e8a24a" stroke="#5a3410" stroke-width="5"/>'
           '<path d="M-54 -66 l4 -20 l12 14Z M-34 -68 l8 -18 l8 18Z" fill="#e8a24a" stroke="#5a3410" stroke-width="4"/><circle cx="-46" cy="-52" r="3" fill="#2a1408"/><circle cx="-33" cy="-52" r="3" fill="#2a1408"/>'
           f'<path class="s{n}_tail" d="M40 -30 Q80 -50 70 -86" stroke="#e8a24a" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
    return rug + shoes + bas + chk + chicks + cat
def decor_anim(n, a, d):
    js(f"if(document.querySelector('.s{n}_chc'))tl.to('.s{n}_chc',{{x:1300,duration:{max(d,3)+1:.2f},ease:'none'}},{a+.15:.2f});if(document.querySelector('.s{n}_chc'))tl.to('.s{n}_chh',{{y:-20,duration:.18,yoyo:true,repeat:{int(max(d,3)/.18)},ease:'sine.inOut',stagger:.05}},{a:.2f});if(document.querySelector('.s{n}_tail'))tl.to('.s{n}_tail',{{rotation:22,svgOrigin:'800 1195',duration:.7,yoyo:true,repeat:{int(max(d,3)/.7)},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_chk'))tl.to('.s{n}_chk',{{x:1300,duration:{max(d,3)+1:.2f},ease:'none'}},{a:.2f});")

def _walldecor(n):
    o = '<rect x="-300" y="-340" width="1680" height="86" fill="#7a4a24" stroke="#4a2a10" stroke-width="6"/><path d="M-300 -296 H1380" stroke="#5a3418" stroke-width="5"/>'
    o += ''.join(f'<path d="M{x} -254 L{x+60} -200" stroke="#6a3c1c" stroke-width="10"/><path d="M{x} -254 L{x-60} -200" stroke="#6a3c1c" stroke-width="10"/>' for x in (180, 540, 900))
    for x in (330, 760):
        o += f'<g class="s{n}_lan" data-x="{x}"><path d="M{x} -254 V-150" stroke="#3a1c08" stroke-width="5"/><ellipse cx="{x}" cy="-104" rx="42" ry="54" fill="#d8382a" stroke="#7a1a10" stroke-width="6"/><path d="M{x-30} -104 H{x+30}" stroke="#f2c864" stroke-width="4"/><rect x="{x-14}" y="-160" width="28" height="12" fill="#f2c864"/><path d="M{x} -50 v36" stroke="#f2c864" stroke-width="6"/></g>'
    for x in (110, 970):
        o += f'<g class="s{n}_lan" data-x="{x}"><path d="M{x} -254 V60" stroke="#3a1c08" stroke-width="4"/>' + ''.join(f'<path d="M{x} {-200+k*52} q-26 16 -8 44 q14 -6 8 -44Z" fill="#d8382a" stroke="#7a1a10" stroke-width="3"/><path d="M{x} {-200+k*52} q26 16 8 44 q-14 -6 -8 -44Z" fill="#e8a020" stroke="#7a4a10" stroke-width="3"/>' for k in range(5)) + '</g>'
    o += '<rect x="400" y="130" width="280" height="14" rx="4" fill="#7a4a24" stroke="#4a2a10" stroke-width="4"/><path d="M430 144 v20 M650 144 v20" stroke="#4a2a10" stroke-width="5"/>'
    o += ''.join(f'<path d="M{x-24} 130 q-8 -36 6 -52 h36 q14 16 6 52Z" fill="{c}" stroke="#4a2a10" stroke-width="4"/>' for x, c in ((460, '#b8603a'), (540, '#8a9a4a'), (620, '#c89a3a')))
    return o
