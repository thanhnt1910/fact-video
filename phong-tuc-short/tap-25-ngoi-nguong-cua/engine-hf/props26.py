# ---------- đồ vật tập 26 ----------
def ro_trung(x, y, s=1.0):
    eggs = ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="20" ry="26" fill="#fff6e4" stroke="#8a7a5a" stroke-width="4"/>' for dx, dy in ((-50, -36), (-8, -44), (36, -36), (-28, -70), (16, -78)))
    return f'<g transform="translate({x},{y}) scale({s})">{eggs}<path d="M-90 -30 Q0 40 90 -30 L70 -60 H-70Z" fill="#c8964a" stroke="#6a4a1a" stroke-width="6"/><path d="M-80 -40 H80 M-70 -56 H70" stroke="#8a6a2a" stroke-width="4"/><path d="M-90 -30 Q0 -130 90 -30" fill="none" stroke="#8a6a2a" stroke-width="7"/></g>'
def trung_bay(n, key, x, y, k=5):
    return G(n, key, ''.join(f'<g class="s{n}_{key}e"><ellipse cx="{x + (i - 2) * 40}" cy="{y - (i % 3) * 20}" rx="20" ry="26" fill="#fff6e4" stroke="#8a7a5a" stroke-width="4"/></g>' for i in range(k)))
def trung_anim(n, key, a, d):
    js(f"tl.fromTo('.s{n}_{key}e',{{x:0,y:0,rotation:0}},{{x:(i,el)=>(i-2)*110,y:(i,el)=>140+(i%2)*60,rotation:(i)=>i*50-100,duration:.9,stagger:.05,ease:'power2.in'}},{a:.2f});")
def trung_vo(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<path d="M{dx} 0 q-20 -26 0 -40 q20 -6 34 14 q10 20 -14 28 q-12 -8 -20 -2Z" fill="#ffe9a0" stroke="#8a7a5a" stroke-width="4"/><circle cx="{dx+10}" cy="-14" r="9" fill="#ffb020"/>' for dx in (-110, -20, 70)) + '</g>'
def ghe_nho(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-64" y="-84" width="128" height="22" rx="8" fill="#b8825a" stroke="#4a2c10" stroke-width="6"/><path d="M-50 -62 L-60 0 M50 -62 L60 0 M-24 -62 V0 M24 -62 V0" stroke="#7a4a24" stroke-width="10" stroke-linecap="round"/></g>'
def chieu(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-150 0 L-110 -60 H110 L150 0Z" fill="#d8b858" stroke="#7a5a1a" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<path d="M{-120+i*40} -58 L{-140+i*47} -2" stroke="#a88a2a" stroke-width="4"/>' for i in range(6)) + '</g>'
def choi(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -240 V-60" stroke="#8a5a2a" stroke-width="12" stroke-linecap="round"/><path d="M-36 -60 L36 -60 L56 0 H-56Z" fill="#c8a040" stroke="#6a4a1a" stroke-width="6" stroke-linejoin="round"/></g>'
def nguong(x, y, s=1.0, col='#6a3c1c'):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-300" width="240" height="300" rx="10" fill="{col}" stroke="#2a1408" stroke-width="9"/><path d="M0 -300 V0" stroke="#2a1408" stroke-width="6"/><circle cx="-26" cy="-150" r="9" fill="#ffd24a"/><circle cx="26" cy="-150" r="9" fill="#ffd24a"/><rect x="-140" y="-30" width="280" height="34" rx="6" fill="#9a8a6a" stroke="#4a3a22" stroke-width="7"/></g>'
