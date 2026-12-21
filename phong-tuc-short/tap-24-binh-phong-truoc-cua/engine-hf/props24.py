# ---------- đồ vật tập 24 ----------
def binh_phong(x, y, s=1.0):
    p = ''.join(f'<rect x="{-165+i*110}" y="-285" width="100" height="240" rx="6" fill="#b8301a" stroke="#2a1008" stroke-width="6"/><circle cx="{-115+i*110}" cy="-165" r="30" fill="none" stroke="#ffd24a" stroke-width="7"/><circle cx="{-115+i*110}" cy="-165" r="12" fill="#ffd24a"/><path d="M{-150+i*110} -80 h70 M{-150+i*110} -250 h70" stroke="#ffd24a" stroke-width="5"/>' for i in range(3))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-180" y="-300" width="360" height="270" rx="10" fill="#6a3c1c" stroke="#2a1008" stroke-width="8"/>{p}'
            '<rect x="-150" y="-34" width="64" height="34" rx="8" fill="#6a3c1c" stroke="#2a1008" stroke-width="6"/><rect x="86" y="-34" width="64" height="34" rx="8" fill="#6a3c1c" stroke="#2a1008" stroke-width="6"/></g>')
def windlines(n, key, x, y, w=1.0):
    return G(n, key, ''.join(f'<path class="s{n}_{key}w" d="M{x} {y+i*54} q40 -26 80 0 t80 0 t80 0 t80 0" stroke="#5a9ac8" stroke-width="10" fill="none" stroke-linecap="round" transform="scale({w},1)"/>' for i in range(4)))
def wind_anim(n, key, a, d, dx=-420, per=1.0):
    js(f"tl.fromTo('.s{n}_{key}w',{{x:0,opacity:1}},{{x:{dx},opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.14,ease:'power1.in'}},{a + .2:.2f});")
def paper(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-38" y="-48" width="76" height="96" rx="5" fill="#ffffff" stroke="#6a5a3a" stroke-width="5"/><path d="M-22 -22 h44 M-22 0 h44 M-22 22 h28" stroke="#8a7a5a" stroke-width="5"/></g>'
def papers_fly(n, key, x, y, k=5):
    return G(n, key, ''.join(f'<g class="s{n}_{key}p">{paper(x + i * 26, y - i * 14, .9, i * 17 - 30)}</g>' for i in range(k)))
def papers_anim(n, key, a, d, dx=-520, per=1.5):
    js(f"tl.fromTo('.s{n}_{key}p',{{x:0,y:0,rotation:0,opacity:1}},{{x:{dx},y:-120,rotation:260,opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.2,ease:'power1.in',svgOrigin:'300 700'}},{a + .3:.2f});")
def chau_cay(x, y, s=1.0):
    lv = ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="26" ry="60" transform="rotate({r} {dx} {dy})" fill="#3a9a4a" stroke="#1a5a2a" stroke-width="5"/>' for dx, dy, r in ((-40, -150, -30), (0, -190, 0), (40, -150, 30), (-70, -110, -55), (70, -110, 55)))
    return (f'<g transform="translate({x},{y}) scale({s})">{lv}<path d="M-60 -70 H60 L46 0 H-46Z" fill="#c8643a" stroke="#5a2410" stroke-width="7" stroke-linejoin="round"/><rect x="-66" y="-86" width="132" height="22" rx="8" fill="#d8784a" stroke="#5a2410" stroke-width="6"/></g>')
def tu_trang_tri(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-300" width="220" height="300" rx="8" fill="#8a5a3a" stroke="#3a2010" stroke-width="8"/><path d="M0 -300 V0 M-110 -150 H110" stroke="#3a2010" stroke-width="6"/><circle cx="-16" cy="-150" r="7" fill="#ffd24a"/><circle cx="16" cy="-150" r="7" fill="#ffd24a"/>'
            '<path d="M-24 -300 q-10 -50 24 -60 q34 10 24 60Z" fill="#4a7ab0" stroke="#1a2a4a" stroke-width="6"/><path d="M0 -360 q-30 -60 -10 -100 M0 -360 q30 -50 20 -90" stroke="#3a7a3a" stroke-width="7" fill="none"/><circle cx="-10" cy="-460" r="16" fill="#ff7a9a"/><circle cx="20" cy="-450" r="16" fill="#ffd24a"/></g>')
def tuong_thap(x, y, s=1.0, w=360):
    bricks = ''.join(f'<path d="M{-w/2} {-110+j*36} H{w/2}" stroke="#7a3a22" stroke-width="3"/>' for j in range(1, 3)) + ''.join(f'<path d="M{-w/2+k*60+(30 if j % 2 else 0)} {-110+j*36} v36" stroke="#7a3a22" stroke-width="3"/>' for j in range(3) for k in range(1, int(w / 60)))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="-110" width="{w}" height="110" fill="#c8643a" stroke="#4a1e10" stroke-width="7"/>{bricks}<rect x="{-w/2-8}" y="-126" width="{w+16}" height="20" rx="6" fill="#8a4a2a" stroke="#4a1e10" stroke-width="6"/></g>')
def tam_che(x, y, s=1.0):
    sl = ''.join(f'<rect x="{-90+i*38}" y="-340" width="26" height="340" rx="5" fill="#b8825a" stroke="#4a2c10" stroke-width="4"/>' for i in range(5))
    return f'<g transform="translate({x},{y}) scale({s})">{sl}<rect x="-100" y="-350" width="200" height="16" rx="6" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="-100" y="-12" width="200" height="16" rx="6" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/></g>'
def eye_ic(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q0 -70 70 0 Q0 70 -70 0Z" fill="#ffffff" stroke="#2a1008" stroke-width="7"/><circle r="26" fill="#3a2a22"/><circle cx="-8" cy="-8" r="8" fill="#ffffff"/></g>'
def stairs(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-160 0 V-60 H-100 V-120 H-40 V-180 H20 V-240 H80 V-300 H160 V0Z" fill="#b88a5a" stroke="#4a2c10" stroke-width="7" stroke-linejoin="round"/><path d="M-160 -60 L160 -320" stroke="#6a3c1c" stroke-width="9"/></g>'
def khi_arrow(x, y, length=360, col='#e03a2a', sw=22):
    return f'<path d="M{x} {y} H{x+length-30}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" fill="none"/><path d="M{x+length-50} {y-36} L{x+length} {y} L{x+length-50} {y+36}Z" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
def khi_curve(x, y, col='#3a9ad8'):
    return f'<path d="M{x} {y} q110 -130 230 -10 t160 40" stroke="{col}" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M{x+356} {y+4} l-44 -26 M{x+356} {y+4} l-48 28" stroke="{col}" stroke-width="18" stroke-linecap="round"/>'
def desk(x, y, s=1.0, papers=True):
    p = paper(-80, -112, .8, -6) + paper(-30, -116, .8, 4) + paper(30, -112, .8, -3) if papers else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-190" y="-84" width="380" height="26" rx="8" fill="#9a6a3a" stroke="#4a2c10" stroke-width="7"/><rect x="-170" y="-58" width="30" height="58" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="140" y="-58" width="30" height="58" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/>'
            f'<rect x="-120" y="-58" width="150" height="46" rx="6" fill="#b8825a" stroke="#4a2c10" stroke-width="5"/>{p}<path d="M120 -84 V-160 L90 -190" stroke="#3a3a4a" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M70 -200 h50 l22 40 h-60Z" fill="#ffd24a" stroke="#6a4a0a" stroke-width="6"/></g>')
def dust(n, key, x, y, k=8):
    return G(n, key, ''.join(f'<circle class="s{n}_{key}b" cx="{x + (i * 37) % 220}" cy="{y + (i * 53) % 120}" r="{4 + i % 3}" fill="#b89a6a" opacity=".8"/>' for i in range(k)))
def dust_anim(n, key, a, d, per=1.4):
    js(f"tl.fromTo('.s{n}_{key}b',{{y:0,x:0,opacity:.9}},{{y:90,x:-60,opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.15,ease:'power1.in'}},{a + .2:.2f});")
def door_ic(x, y, s=1.0, col='#6a3c1c'):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-60" y="-200" width="120" height="200" rx="8" fill="{col}" stroke="#2a1408" stroke-width="8"/><circle cx="36" cy="-96" r="9" fill="#ffd24a"/><path d="M0 -200 V0" stroke="#2a1408" stroke-width="5"/></g>'
def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, txt(x, y, text, min(size, 52), '#fff3d6'))
def shaky(n, key, a, d, amp=7, per=.07):
    js(f"tl.fromTo('#s{n}_{key}',{{x:-{amp}}},{{x:{amp},duration:{per},yoyo:true,repeat:{max(1, int(d / per))},ease:'none'}},{a:.2f});")

def bua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-8" y="-10" width="16" height="130" rx="6" fill="#8a5a2a" stroke="#3a2010" stroke-width="5"/><rect x="-50" y="-44" width="100" height="44" rx="8" fill="#6a6a78" stroke="#2a2a38" stroke-width="6"/></g>'
def xe(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="-110" cy="-50" r="50" fill="#2a2a32" stroke="#0a0a10" stroke-width="6"/><circle cx="110" cy="-50" r="50" fill="#2a2a32" stroke="#0a0a10" stroke-width="6"/><circle cx="-110" cy="-50" r="20" fill="#aab"/><circle cx="110" cy="-50" r="20" fill="#aab"/>'
            '<path d="M-110 -50 L-40 -140 H60 L110 -50" fill="none" stroke="#c8301a" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/><rect x="-60" y="-160" width="110" height="26" rx="12" fill="#3a2a22"/><path d="M80 -140 L96 -200 h40" stroke="#444" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
