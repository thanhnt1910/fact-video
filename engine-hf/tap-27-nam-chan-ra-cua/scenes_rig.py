# ===== Cảnh có người di chuyển thật (nhân vật có khớp) =====
RY = 1090          # mặt sàn cho người đứng cảnh rộng
BASK = '<path d="M-24 0 L24 0 L18 32 L-18 32Z" fill="#c8a04a" stroke="#4a2a1a" stroke-width="5"/><path d="M-22 0 Q0 -34 22 0" fill="none" stroke="#4a2a1a" stroke-width="6"/><ellipse cx="0" cy="-2" rx="22" ry="9" fill="#e8e0d0" stroke="#4a2a1a" stroke-width="4"/>'
def _pot_local(s=.6): return noi_canh(0, -156 + 104 * s, s)
def _flipi(n, key, cx, cy): js(f"gsap.set('#s{n}_{key}',{{scaleX:-1,svgOrigin:'{cx} {cy}'}});")
def _bed(n, x=470): return G(n, 'ph', phan(x, Y)) + G(n, 'bn', be_nam(x, Y))
def _fade(n, key, t, to=1, dur=.2): js(f"tl.to('#s{n}_{key}',{{opacity:{to},duration:{dur}}},{t:.2f});")
def _set0(n, key): js(f"gsap.set('#s{n}_{key}',{{opacity:0}});")

@shot(1, 1.0)
def a1a(n, a, d):
    """Bà xách giỏ đi ngang, đặt giỏ xuống, đưa tay xoay Bin."""
    c = _bed(n) + G(n, 'fb', f'<g transform="translate(905 1105)">{BASK}</g>') + rig(n, 'ba', 'ba', -240, RY, 1.2, holdR=f'<g id="s{n}_bsk" transform="translate(0 56)">{BASK}</g>')
    _set0(n, 'fb'); t0 = a + .05; end = walk(n, 'ba', t0, .5 * d, 1000, carry='R')
    tm = a + .56 * d
    pose(n, 'ba', tm, .3, aL=84, fL=6, aR=100, fR=0, hd=-6)
    js(f"tl.set('#s{n}_bsk',{{opacity:0}},{tm:.2f});tl.set('#s{n}_fb',{{opacity:1}},{tm:.2f});")
    _flip(n, 'bn', a, .66 * d, 470, 912)
    loop(n, 'ba', 'fR', a + .78 * d, 0, 22, .22, 3); mouth(n, 'ba', a + .7 * d, 1)
    _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(2, 1.0)
def a2a(n, a, d):
    """Bin bật dậy, dụi mắt, giơ tay hỏi bà."""
    c = _bed(n) + rig(n, 'ba', 'ba', 770, RY, 1.2) + rig(n, 'bin', 'bin', 330, RY, 1.2) + G(n, 'q', '<text x="330" y="500" text-anchor="middle" font-size="170" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="16" paint-order="stroke">?</text>')
    _flipi(n, 'bn', 470, 912); _set0(n, 'bin'); _set0(n, 'q')
    t1 = a + .08 * d
    js(f"tl.fromTo('#s{n}_bin',{{opacity:0,y:-70}},{{opacity:1,y:0,duration:.35,ease:'bounce.out'}},{t1:.2f});tl.to('#s{n}_bn',{{opacity:0,duration:.15}},{t1:.2f});")
    eyes(n, 'bin', t1, True); mouth(n, 'bin', t1 + .1, 2)
    pose(n, 'bin', t1 + .1, .25, aL=130, fL=120, aR=-130, fR=-120)
    loop(n, 'bin', 'fL', t1 + .4, 120, 105, .18, 3); loop(n, 'bin', 'fR', t1 + .4, -120, -105, .18, 3)
    t2 = a + .42 * d
    eyes(n, 'bin', t2, False); mouth(n, 'bin', t2, 2)
    pose(n, 'bin', t2, .3, aL=6, fL=4, aR=-150, fR=-25, hd=-8)
    loop(n, 'bin', 'fR', t2 + .35, -25, -5, .2, 4)
    js(f"tl.fromTo('#s{n}_q',{{opacity:0,scale:.2,svgOrigin:'330 440'}},{{opacity:1,scale:1,svgOrigin:'330 440',duration:.35,ease:'back.out(3)'}},{t2 + .1:.2f});")
    pose(n, 'ba', a + .6 * d, .3, aR=-120, fR=-40, hd=6); mouth(n, 'ba', a + .6 * d, 1)
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(3, 1.0)
def a3a(n, a, d):
    """Bà cười, giơ ngón tay lắc, Bin gật đầu."""
    c = G(n, 'dr', '<rect x="700" y="420" width="190" height="460" rx="10" fill="#8a5a30" stroke="#3a1c08" stroke-width="10"/><circle cx="725" cy="650" r="14" fill="#e0b848"/>') + G(n, 'xm', xmark(795, 650, 140)) + rig(n, 'ba', 'ba', 620, RY, 1.25) + rig(n, 'bin', 'bin', 280, RY, 1.2)
    _p(n, 'dr', a, .2); _p(n, 'xm', a, .9)
    pose(n, 'ba', a + .15 * d, .3, aR=-120, fR=-60, hd=5); loop(n, 'ba', 'fR', a + .15 * d + .35, -60, -30, .2, 6)
    pose(n, 'ba', a + .15 * d, .3, aL=14, fL=4)
    loop(n, 'bin', 'hd', a + .4 * d, 0, 9, .35, 3); mouth(n, 'bin', a + .1, 1)
    _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(5, 1.0)
def a5b(n, a, d):
    """Bà dắt Bin ra cửa, giơ ngón tay: còn một lý do nữa."""
    c = rig(n, 'ba', 'ba', 560, RY, 1.25) + rig(n, 'bin', 'bin', 250, RY, 1.2) + G(n, 'bl', bulb(560, 470, 1.4))
    pose(n, 'ba', a + .1, .3, aR=-125, fR=-55); loop(n, 'ba', 'fR', a + .5, -55, -30, .22, 5)
    pose(n, 'bin', a + .2, .3, aR=-50, fR=140, hd=8)
    _p(n, 'bl', a, .9); _beat(n, 'bl', a + .6, d); _fin(n, a, d, 'in'); return c, 'ph29'

@shot(8, 1.0)
def a8b(n, a, d):
    """Bin cúi xuống xoa bắp chân nhức mỏi."""
    c = rig(n, 'bin', 'bin', 540, 1500, 2.0) + ''.join(f'<path class="s{n}_zg" d="M{x0} 1200 l30 -30 l-30 -30 l30 -30" stroke="#ff4a3a" stroke-width="10" fill="none" stroke-linecap="round"/>' for x0 in (260, 800))
    js(f"gsap.set('.s{n}_zg',{{opacity:0}});tl.to('.s{n}_zg',{{opacity:1,duration:.12,yoyo:true,repeat:{max(2, int(d / .3))}}},{a + .4:.2f});")
    mouth(n, 'bin', a + .05, 3)
    js(f"tl.to('#s{n}_bin_bd',{{attr:{{transform:'translate(0 0) rotate(0)'}},duration:.01}},{a:.2f});")
    pose(n, 'bin', a + .1, .35, aL=4, fL=-3, aR=-4, fR=3)
    loop(n, 'bin', 'fL', a + .5, -3, -26, .22, max(3, int(d / .22)))
    loop(n, 'bin', 'fR', a + .5, 3, 26, .22, max(3, int(d / .22)))
    loop(n, 'bin', 'hd', a + .3, -4, 5, .5, 3)
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(9, 1.2)
def a9b(n, a, d):
    """Người đi ngang phản, đường đi cắt qua chỗ chân nhô ra."""
    c = _bed(n) + G(n, 'ln', '<path d="M1010 1175 Q760 1160 560 1190 Q420 1210 140 1200" stroke="#e03a2a" stroke-width="12" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/><path d="M150 1170 l-40 30 l44 22" stroke="#e03a2a" stroke-width="12" fill="none" stroke-linecap="round"/>') + rig(n, 'ong', 'ong', 1230, 1170, 1.2, face=-1)
    _p(n, 'ln', a, .3, 0); walk(n, 'ong', a + .35, .8 * d, -1100); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(10, 1.0)
def a10a(n, a, d):
    """Ông bưng nồi canh đi ngang, mắt nhìn nồi."""
    c = _bed(n) + rig(n, 'ong', 'ong', 1250, 1130, 1.25, face=-1, extra=f'<g id="s{n}_pot">{_pot_local(.62)}</g>')
    walk(n, 'ong', a + .1, .8 * d, -1000, carry='both'); mouth(n, 'ong', a, 1)
    js(f"tl.fromTo('#s{n}_ong_hd',{{attr:{{transform:'{_tf('hd', 0)}'}}}},{{attr:{{transform:'{_tf('hd', -10)}'}},duration:.4,immediateRender:false}},{a + .2:.2f});")
    _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(11, 1.0)
def a11a(n, a, d):
    """Ông vấp phải chân bé, nồi bay, canh đổ, ông ngã."""
    x0, dx = 1250, -430
    c = (G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'bn2', be_nam(470, Y, 1.0, True))
         + G(n, 'pud', f'<ellipse cx="{x0 + dx - 330}" cy="1140" rx="210" ry="34" fill="#e8a23a" stroke="#8a5a14" stroke-width="6"/>')
         + G(n, 'ogf', rig(n, 'ong', 'ong', x0, 1130, 1.25, face=-1, extra=f'<g id="s{n}_pot">{_pot_local(.62)}</g>'))
         + G(n, 'wp', noi_canh(x0 + dx, 1130 - 156 * 1.25 + 104 * .75, .75)))
    _set0(n, 'bn2'); _set0(n, 'wp'); _set0(n, 'pud')
    tw = .34 * d; walk(n, 'ong', a + .02, tw, dx, carry='both')
    tt = a + .02 + tw + .05
    pose(n, 'ong', tt, .12, lL=-55, kL=40, aL=150, fL=10, aR=-150, fR=-10, hd=-12); mouth(n, 'ong', tt, 2)
    fx, fy = x0 + dx, 1130
    js(f"tl.to('#s{n}_ogf',{{rotation:-88,svgOrigin:'{fx} {fy}',duration:.45,ease:'power2.in'}},{tt + .1:.2f});tl.set('#s{n}_pot',{{opacity:0}},{tt:.2f});tl.set('#s{n}_wp',{{opacity:1}},{tt:.2f});"
       f"tl.to('#s{n}_wp',{{x:-170,y:-250,rotation:-200,duration:.4,ease:'power2.out'}},{tt:.2f});tl.to('#s{n}_wp',{{x:-360,y:190,rotation:-400,duration:.45,ease:'power2.in'}},{tt + .4:.2f});"
       f"tl.set('#s{n}_bn',{{opacity:0}},{tt + .8:.2f});tl.set('#s{n}_bn2',{{opacity:1}},{tt + .8:.2f});tl.fromTo('#s{n}_pud',{{opacity:0,scaleX:.2,svgOrigin:'{fx - 330} 1140'}},{{opacity:1,scaleX:1,duration:.4}},{tt + .8:.2f});")
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(13, 1.0)
def a13a(n, a, d):
    """Bà đi tới chỉ cho Bin cách nằm quay chân vào trong."""
    c = _bed(n, 530) + G(n, 'tk', tick(560, 640, 1.1)) + rig(n, 'ba', 'ba', 1250, RY, 1.25, face=-1)
    _flipi(n, 'bn', 530, 912); walk(n, 'ba', a + .05, .4 * d, -470)
    tm = a + .5 * d
    pose(n, 'ba', tm, .3, aL=95, fL=-10, aR=100, fR=0, hd=-5); loop(n, 'ba', 'aL', tm + .4, 95, 70, .3, 3); mouth(n, 'ba', tm, 1)
    _p(n, 'tk', a, .75 * d, 20); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(15, 1.0)
def a15a(n, a, d):
    """Bà kéo rèm, rồi đi tới đẩy cánh cửa khép bớt, nắng dịu hẳn."""
    c = G(n, 'rm', rem_cua(190, 700, 1.0, .35)) + G(n, 'cl', cua_la(900, 1040, 1.0, 0)) + G(n, 'dim', '<rect x="-100" y="-100" width="1300" height="2100" fill="#3a2040"/>') + rig(n, 'ba', 'ba', 330, RY, 1.25)
    js(f"gsap.set('#s{n}_dim',{{opacity:0}});gsap.set('#s{n}_cl',{{scaleX:.12,svgOrigin:'900 700'}});")
    pose(n, 'ba', a + .05 * d, .3, aL=135, fL=20, aR=6, fR=4, hd=-6); loop(n, 'ba', 'aL', a + .05 * d + .35, 135, 115, .25, 3)
    js(f"tl.to('#s{n}_rm',{{scaleX:1.5,svgOrigin:'130 700',duration:.9,ease:'power1.inOut'}},{a + .1 * d:.2f});")
    walk(n, 'ba', a + .4 * d, .3 * d, 480)
    t2 = a + .76 * d
    pose(n, 'ba', t2, .25, aL=-70, fL=-10, aR=70, fR=10)
    js(f"tl.to('#s{n}_cl',{{scaleX:1,svgOrigin:'900 700',duration:{max(.5, .2 * d):.2f},ease:'power1.inOut'}},{t2:.2f});tl.to('#s{n}_dim',{{opacity:.3,duration:.8}},{t2 + .2:.2f});")
    _fin(n, a, d, 'in'); return c, 'ph29'

@shot(16, 1.0)
def a16a(n, a, d):
    """Bin giơ tay hỏi, bà mỉm cười gật đầu."""
    c = rig(n, 'bin', 'bin', 300, RY, 1.25) + rig(n, 'ba', 'ba', 760, RY, 1.25) + G(n, 'q', '<text x="300" y="470" text-anchor="middle" font-size="170" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="16" paint-order="stroke">?</text>')
    pose(n, 'bin', a + .1, .3, aR=-150, fR=-25, hd=-8); loop(n, 'bin', 'fR', a + .5, -25, -5, .2, 5); mouth(n, 'bin', a + .2, 2)
    js(f"tl.fromTo('#s{n}_bin',{{y:0}},{{y:-30,duration:.18,yoyo:true,repeat:1,ease:'sine.out'}},{a + .1:.2f});")
    loop(n, 'ba', 'hd', a + .6 * d, 0, 7, .35, 3); mouth(n, 'ba', a, 1)
    _p(n, 'q', a, .35); _fin(n, a, d, 'in'); return c, 'ph29'

@shot(20, 1.2)
def a20a(n, a, d):
    """Bà đứng cạnh phản quạt cho bé."""
    fan = '<g transform="translate(0 40) scale(.7)"><path d="M0 0 L-60 -110 Q0 -150 60 -110Z" fill="#f0d070" stroke="#8a6a14" stroke-width="6"/><path d="M0 0 L-24 -126 M0 0 L24 -126" stroke="#8a6a14" stroke-width="4"/></g>'
    c = _bed(n, 430) + G(n, 'zz', zzz(300, 620, 1.1)) + rig(n, 'ba', 'ba', 950, RY, 1.3, face=-1, holdR=fan)
    _flipi(n, 'bn', 430, 912); mouth(n, 'ba', a, 1)
    pose(n, 'ba', a + .1, .3, aL=6, fL=4, aR=-70, fR=-70)
    loop(n, 'ba', 'fR', a + .45, -70, -30, .22, max(4, int(d / .22)))
    bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d, 'in'); return c, 'chieu29'

EXEMPT_EXTRA = {'a8b'}
_NEW = ['a1a', 'a2a', 'a3a', 'a5b', 'a8b', 'a9b', 'a10a', 'a11a', 'a13a', 'a15a', 'a16a', 'a20a']
_DROP = {'s1a', 's1b', 's2a', 's2b', 's3b', 's5b', 's8b', 's9b', 's10a', 's10b', 's11a', 's11b', 's13a', 's13b', 's13c', 's15a', 's15b', 's15c', 's16a', 's16b', 's20a'}
_wt = {f.__name__: w for r, w, f, dy in SCENES}; _rw = {f.__name__: r for r, w, f, dy in SCENES}
_all = sorted([(_rw[nm], nm) for nm in _wt if (nm[:1] == 's' and nm[1:2].isdigit() and nm not in _DROP) or nm in _NEW], key=lambda t: (t[0], 0 if t[1][:1] == 's' else 1, t[1]))
PLAN = [(r, _wt[nm], nm, 0) for r, nm in _all]
