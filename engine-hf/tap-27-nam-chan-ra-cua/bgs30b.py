# ----- nền mới cho tập 27 (đa dạng bối cảnh) -----
def bg_dem29(n):
    r = _rd.Random(n * 11 + 1)
    o = _grad(n, 'dm', '#2c2c6a', '#0e0e34') + f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="1340" fill="url(#dm{n})"/>'
    o += ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(20,1060)}" cy="{r.randint(40,760)}" r="{r.choice([2,3,4])}" fill="#fff6c8"/>' for _ in range(26))
    o += f'<circle cx="840" cy="250" r="140" fill="url(#gGlow)" opacity=".5"/><circle cx="840" cy="250" r="86" fill="#fff3b8"/><circle cx="870" cy="232" r="86" fill="#2a2a66" opacity=".0"/></g>'
    return o + f'<g id="s{n}_near">{_floor(n, "#241c40", "#120e28")}</g>'
def bg_pho29(n):
    r = _rd.Random(n * 13 + 2)
    o = _grad(n, 'ps', '#bfe8ff', '#fff3b8') + f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="1340" fill="url(#ps{n})"/><circle cx="880" cy="280" r="100" fill="#fff6b0" opacity=".9"/>'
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
    return defs + o + f'<g id="s{n}_near">{fl}</g>'
def bg_ky29(n):
    r = _rd.Random(n * 17 + 4)
    o, fl = _wall_floor(n, '#e8d2a8', '#bfa070', '#a88858', '#5a4428', 'ky')
    o += '<rect x="70" y="360" width="250" height="300" rx="8" fill="#e4dcc0" stroke="#7a5a34" stroke-width="12"/><path d="M195 360 V660 M70 510 H320" stroke="#7a5a34" stroke-width="7"/>'
    o += '<rect x="800" y="250" width="270" height="790" fill="#7a5a34"/><rect x="826" y="276" width="244" height="764" fill="#e8e0c0"/></g>'
    vig = f'<defs><radialGradient id="vg{n}" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#3a2410" stop-opacity="0"/><stop offset="1" stop-color="#3a2410" stop-opacity=".65"/></radialGradient></defs>'
    return vig + o + f'<g id="s{n}_near">{fl}</g><rect x="-300" y="-300" width="1680" height="2540" fill="url(#vg{n})"/>'
def bg_chieu29(n):
    r = _rd.Random(n * 19 + 6)
    o, fl = _wall_floor(n, '#fbd096', '#e8905a', '#a8703e', '#4a2a14', 'ch')
    o += '<rect x="70" y="330" width="260" height="320" rx="8" fill="url(#gSs%d)" stroke="#7a4a24" stroke-width="12"/><path d="M200 330 V650 M70 490 H330" stroke="#7a4a24" stroke-width="7"/><circle cx="200" cy="560" r="60" fill="#ffd070" opacity=".9"/>' % n
    o += f'<circle cx="200" cy="480" r="300" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/></g>'
    defs = f'<defs><linearGradient id="gSs{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a6a"/><stop offset="1" stop-color="#ffd890"/></linearGradient></defs>'
    return defs + o + f'<g id="s{n}_near">{fl}{_fireflies(n, r, 1060, 1500, 5)}</g>'
def bg_plan29(n):
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2540" fill="#efe3c6"/>' + ''.join(f'<path d="M{k*90-90} -300 V2300" stroke="#d8c8a0" stroke-width="2"/><path d="M-300 {k*90} H1400" stroke="#d8c8a0" stroke-width="2"/>' for k in range(0, 24)) + '</g>'
    return o + f'<g id="s{n}_near"></g>'
BGS_NEW.update({'dem29': bg_dem29, 'pho29': bg_pho29, 'hien29': bg_hien29, 'ky29': bg_ky29, 'chieu29': bg_chieu29, 'plan29': bg_plan29})
