def tra_ban(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-170" width="520" height="26" rx="10" fill="#9a6a3a" stroke="#4a2c10" stroke-width="7"/><rect x="-230" y="-144" width="26" height="144" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="204" y="-144" width="26" height="144" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/>'
            '<path d="M-60 -170 q0 -50 40 -50 h30 q40 0 40 50Z" fill="#f2f2f2" stroke="#6a6a7a" stroke-width="5"/><path d="M60 -200 q30 -10 30 20" fill="none" stroke="#6a6a7a" stroke-width="6"/>'
            '<ellipse cx="-150" cy="-176" rx="26" ry="10" fill="#f2f2f2" stroke="#6a6a7a" stroke-width="4"/><ellipse cx="160" cy="-176" rx="26" ry="10" fill="#f2f2f2" stroke="#6a6a7a" stroke-width="4"/></g>')
def giay_tuoi(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-160" width="240" height="320" rx="8" fill="#fff6dc" stroke="#8a5a24" stroke-width="7"/>'
            '<rect x="-140" y="-176" width="30" height="352" rx="10" fill="#c8301a" stroke="#6a1008" stroke-width="5"/><rect x="110" y="-176" width="30" height="352" rx="10" fill="#c8301a" stroke="#6a1008" stroke-width="5"/>'
            '<text x="0" y="-90" text-anchor="middle" font-size="46" font-weight="900" fill="#c8301a" font-family="Be Vietnam Pro, sans-serif">TUỔI</text>'
            '<path d="M-70 -50 H70 M-70 0 H70 M-70 50 H70 M-70 100 H30" stroke="#8a5a24" stroke-width="7" stroke-linecap="round" opacity=".7"/></g>')
def vong_giap(x, y, s=1.0):
    names = ['Tý','Sửu','Dần','Mão','Thìn','Tỵ','Ngọ','Mùi','Thân','Dậu','Tuất','Hợi']
    import math
    o = f'<g transform="translate({x},{y}) scale({s})"><circle r="250" fill="#fff6dc" stroke="#8a5a24" stroke-width="10"/><circle r="130" fill="#f2d890" stroke="#8a5a24" stroke-width="7"/>'
    for i, nm in enumerate(names):
        a = math.radians(i * 30 - 90)
        o += f'<text x="{192*math.cos(a):.0f}" y="{192*math.sin(a)+12:.0f}" text-anchor="middle" font-size="34" font-weight="900" fill="#8a2a1a" font-family="Be Vietnam Pro, sans-serif">{nm}</text>'
        o += f'<path d="M{135*math.cos(a+.26):.0f} {135*math.sin(a+.26):.0f} L{250*math.cos(a+.26):.0f} {250*math.sin(a+.26):.0f}" stroke="#8a5a24" stroke-width="4" opacity=".6"/>'
    return o + '<circle r="26" fill="#c8301a"/></g>'
def lich_to(x, y, s=1.0, hl=(2, 3)):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-220" width="400" height="440" rx="14" fill="#fffaf0" stroke="#8a5a24" stroke-width="8"/><rect x="-200" y="-220" width="400" height="70" rx="14" fill="#c8301a" stroke="#6a1008" stroke-width="6"/>'
    for r_ in range(4):
        for c_ in range(5):
            cx, cy = -140 + c_ * 70, -90 + r_ * 80
            on = (r_, c_) == tuple(hl)
            o += f'<circle cx="{cx}" cy="{cy}" r="28" fill="{"#ffd24a" if on else "none"}" stroke="{"#c8301a" if on else "#bba070"}" stroke-width="{7 if on else 3}"/><text x="{cx}" y="{cy+11}" text-anchor="middle" font-size="30" font-weight="800" fill="#6a4a2a" font-family="Be Vietnam Pro, sans-serif">{r_*5+c_+1}</text>'
    return o + '</g>'
def bong_noi(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-50" width="180" height="100" rx="40" fill="#fff6dc" stroke="#6a4a2a" stroke-width="7"/><path d="M-30 50 l-20 40 l60 -40Z" fill="#fff6dc" stroke="#6a4a2a" stroke-width="7" stroke-linejoin="round"/><circle cx="-40" cy="0" r="9" fill="#6a4a2a"/><circle cx="0" cy="0" r="9" fill="#6a4a2a"/><circle cx="40" cy="0" r="9" fill="#6a4a2a"/></g>'
