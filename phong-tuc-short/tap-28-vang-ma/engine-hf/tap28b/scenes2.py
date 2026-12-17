
# ===== cảnh mới cho hướng B (xe hơi giấy) và ghép lại =====
_OLD = {f.__name__: (f, dy) for r, w, f, dy in SCENES}

def car_big(n, x=540, y=1040, s=2.6): return G(n, 'car', U('carP', x, y, s))

@shot(0, 1.0)
def s_car_shop(n, a, d):
    c = '<rect x="-60" y="540" width="1200" height="40" fill="#8a4a2a" stroke="#3a1a0c" stroke-width="6"/><rect x="-60" y="580" width="1200" height="40" fill="#c0392b"/>'
    c += ''.join(U('paperM', 90 + k * 150, 540, .5) for k in range(7)) if False else ''
    c += '<g opacity=".9">' + U('mansion', 130, 520, .45) + U('mansion', 960, 520, .45) + '</g>'
    c += car_big(n, 540, 1030, 2.7) + f'<circle cx="760" cy="860" r="14" fill="#fff6b0"/><circle cx="760" cy="860" r="70" fill="url(#gGlow)" id="s{n}_hl"/>'
    js(f"tl.from('#s{n}_car',{{opacity:0,y:60,duration:.7,ease:'power2.out'}},{a+.1:.2f});tl.fromTo('#s{n}_hl',{{opacity:.3}},{{opacity:1,duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+.6:.2f});")
    cam(n, a, d, 'in', '540 900'); return c, 'dusk'
@shot(1, 1.0)
def s_match(n, a, d):
    c = car_big(n, 760, 1040, 2.4)
    c += G(n, 'mt', '<g transform="translate(230,760) rotate(25)"><rect x="-8" y="-6" width="260" height="12" rx="6" fill="#e0b070" stroke="#3a1a0c" stroke-width="3"/><ellipse cx="270" cy="0" rx="22" ry="38" fill="#ffb347" class="s%d_fl"/><ellipse cx="270" cy="0" rx="10" ry="20" fill="#fff0b0" class="s%d_fl"/><circle cx="262" cy="0" r="14" fill="#c0392b"/></g>' % (n, n))
    c += '<ellipse cx="170" cy="1010" rx="120" ry="90" fill="#e0b88c" stroke="#3a1a0c" stroke-width="5"/>'
    js(f"tl.fromTo('#s{n}_mt',{{x:-300,y:100}},{{x:0,y:0,duration:{d*.8:.2f},ease:'power2.out'}},{a:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '700 900'); return c, 'dusk'
@shot(2, 1.0)
def s_q_car(n, a, d):
    c = car_big(n, 540, 1040, 2.7) + txt(540, 620, '?', 360, '#ffd24a', f' id="s{n}_q"')
    c += f'<g transform="translate(700,860) rotate(25)"><ellipse cx="0" cy="0" rx="18" ry="32" fill="#ffb347" class="s{n}_fl"/></g>'
    js(f"tl.from('#s{n}_q',{{opacity:0,y:40,scale:.6,svgOrigin:'540 520',duration:.5,ease:'back.out(2)'}},{a+.3:.2f});")
    flames(n, a, d); cam(n, a, d, 'out', '540 900'); return c, 'dusk'
@shot(25, 1.0)
def s_bottom(n, a, d):
    c = '<polygon points="260,0 820,0 1000,1100 80,1100" fill="url(#gBeam)" opacity=".6"/>'
    its = [('barG', 330, 1040, 1.6), ('barG', 330, 988, 1.6), ('coinG', 540, 1020, 1.8), ('drumB', 760, 1040, 1.5), ('bellB', 650, 1040, 1.4), ('vase', 440, 1040, 1.2), ('coinG', 590, 1000, 1.5), ('barG', 760, 960, 1.2)]
    c += '<circle cx="540" cy="900" r="420" fill="url(#gGlow)" opacity=".7"/>'
    for k, (i, x, y, s) in enumerate(its):
        c += G(n, f'i{k}', U(i, x, y, s)); pop(n, f'i{k}', a + .15 + k * d * .08, .4, 50)
    cam(n, a, d, 'out', '540 900'); return c, 'dark'

def peeled(fn):
    def w(n, a, d):
        c, bg = fn(n, a, d)
        skin = ('<rect x="-400" y="-400" width="1880" height="2800" fill="url(#gGold)"/><rect x="-400" y="-400" width="1880" height="2800" fill="#c0392b" opacity=".35"/>'
                + ''.join(f'<path d="M-400 {k * 160 - 200} h1880" stroke="#8a3a1a" stroke-width="6" opacity=".5"/>' for k in range(16)))
        c += G(n, 'skin', skin)
        js(f"tl.fromTo('#s{n}_skin',{{y:0,rotation:0}},{{y:-2500,rotation:-6,svgOrigin:'0 2000',duration:.75,ease:'power2.in'}},{a+.05:.2f});")
        return c, bg
    w.__name__ = fn.__name__ + '_p'
    return w
def mk(name, peel=False):
    f, dy = _OLD[name]; return (peeled(f) if peel else f), dy

PLAN = [
 (0, 1.0, 's_car_shop', 0), (1, 1.0, 's_match', 0), (2, 1.0, 's_q_car', 0), (3, 1.0, 's_stall', 0),
 (4, 1.2, 's_coffin', 0), (4, 1.0, 's_burn_paper', 0), (5, 1.0, 's_alive', 0), (6, 1.0, 's_tale_vs_history', 0),
 (7, 1.0, 's_old_book_read', 1), (8, 1.0, 's_tet_burn', 0), (9, 1.0, 's_days_row', 0), (10, 1.0, 's_moon_market', 0),
 (11, .6, 's_two_burns', 0), (11, .8, 's_ma_bieu', 0), (11, 1.2, 's_ma_dang', 0),
 (12, 1.2, 's_items_a', 0), (12, 1.0, 's_items_b', 0), (12, 1.0, 's_items_c', 0),
 (13, 1.0, 's_silver', 0), (13, 1.0, 's_old_big', 0),
 (14, .8, 's_sci_book', 1), (14, 1.0, 's_quan_stand', 0), (15, 1.0, 's_quan_burn', 0),
 (16, 1.0, 's_historian', 0), (16, 1.0, 's_scroll_lines', 0), (17, 1.0, 's_poem_fire', 0), (18, 1.0, 's_not_inventor', 0),
 (19, 1.0, 's_long_ago', 1), (20, 1.0, 's_two_worlds', 0), (21, 1.0, 's_pit', 0),
 (22, 1.0, 's_subs', 0), (22, 1.0, 's_cost', 0), (23, 1.0, 's_paper_fall', 0), (24, 1.0, 's_paper_traits', 0),
 (25, 1.0, 's_bottom', 0), (26, 1.0, 's_less', 0), (27, 1.0, 's_grow', 0), (28, 1.0, 's_heart', 0), (29, 1.0, 's_smoke_cost', 0),
 (30, 1.0, 's_slider', 0), (31, 1.0, 's_ask_day', 0), (32, 1.0, 's_ask_slider', 0), (33, 1.0, 's_end_comment', 0),
]
_FN = {f.__name__: (f, dy) for r, w, f, dy in SCENES}
SCENES = []
for r, w, nm, pl in PLAN:
    f, dy = _FN[nm]
    SCENES.append((r, w, peeled(f) if pl else f, dy))
