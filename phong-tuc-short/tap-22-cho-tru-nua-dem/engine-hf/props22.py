def soundlines(x, y, s=1.0, col='#ffd24a'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"><path d="M-60 -40 q-26 40 0 80"/><path d="M-110 -70 q-44 70 0 140"/><path d="M60 -40 q26 40 0 80"/><path d="M110 -70 q44 70 0 140"/></g>'
def warn(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -130 L120 70 L-120 70Z" fill="#ffd24a" stroke="#3a1a0c" stroke-width="10" stroke-linejoin="round"/><path d="M0 -60 v70" stroke="#3a1a0c" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="40" r="11" fill="#3a1a0c"/></g>'
# ---------- đồ vật tập 22 ----------
import re as _re
def dogx(x, y, s=1.0, flip=False, black=False, rot=0, cls=''):
    d = dog(0, 0, 1.0)
    if black:
        for a, b in (('#c8964a', '#2a2a32'), ('#d6a45a', '#3a3a46'), ('#b8863a', '#1e1e24'), ('#8a5a2a', '#16161c')): d = d.replace(a, b)
    i1 = d.index('<path d="M70 -70'); i2 = d.index('<circle cx="-84"'); i3 = d.index('<rect x="-52"'); i4 = d.index('<rect x="34"')
    d = d[:i1] + f'<g class="{cls}_t">' + d[i1:i2] + '</g>' + f'<g class="{cls}_h">' + d[i2:i3] + '</g>' + f'<g class="{cls}_l1">' + d[i3:i4] + '</g>' + f'<g class="{cls}_l2">' + d[i4:d.rindex('</g>')] + '</g></g>'
    sx = -s if flip else s
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sx},{s})">{d}</g>'
def dgG(n, key, *args):
    return G(n, key, dogx(*args, cls=f's{n}_{key}'))
def dog_anim(n, key, a, d, mode='wag'):
    c = f's{n}_{key}'; i = f'#s{n}_{key}'; R = lambda per: max(1, int(d / per))
    js(f"tl.fromTo('.{c}_t',{{rotation:-12,transformOrigin:'0% 100%'}},{{rotation:20,transformOrigin:'0% 100%',duration:{.22 if mode in ('bark','wag','walk') else .5},yoyo:true,repeat:{R(.22)},ease:'sine.inOut'}},{a+.3:.2f});")
    if mode == 'howl':
        for k in range(R(2.2)):
            t = a + .5 + k * 2.2
            js(f"tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:24,transformOrigin:'100% 100%',duration:.7,ease:'power2.out'}},{t:.2f});tl.to('.{c}_h',{{rotation:20,transformOrigin:'100% 100%',duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'}},{t+.7:.2f});tl.to('.{c}_h',{{rotation:0,transformOrigin:'100% 100%',duration:.5,ease:'power2.in'}},{t+1.9:.2f});")
        js(f"tl.fromTo('{i}',{{scaleY:1,transformOrigin:'50% 100%'}},{{scaleY:1.03,transformOrigin:'50% 100%',duration:.6,yoyo:true,repeat:{R(.6)},ease:'sine.inOut'}},{a+.9:.2f});")
    elif mode == 'bark':
        js(f"tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:14,transformOrigin:'100% 100%',duration:.16,yoyo:true,repeat:{R(.32)},ease:'power1.out'}},{a+.4:.2f});")
        js(f"tl.fromTo('{i}',{{y:0}},{{y:-22,duration:.16,yoyo:true,repeat:{R(.32)},ease:'power1.out'}},{a+.9:.2f});")
    elif mode == 'sleep':
        js(f"tl.fromTo('{i}',{{scaleY:.99,transformOrigin:'50% 100%'}},{{scaleY:1.035,transformOrigin:'50% 100%',duration:1.4,yoyo:true,repeat:{R(1.4)},ease:'sine.inOut'}},{a+.6:.2f});tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:-6,transformOrigin:'100% 100%',duration:1.6,yoyo:true,repeat:{R(1.6)},ease:'sine.inOut'}},{a+.6:.2f});")
    elif mode == 'walk':
        js(f"tl.fromTo('.{c}_l1',{{rotation:-20,transformOrigin:'50% 0%'}},{{rotation:20,transformOrigin:'50% 0%',duration:.2,yoyo:true,repeat:{R(.2)},ease:'none'}},{a+.3:.2f});tl.fromTo('.{c}_l2',{{rotation:20,transformOrigin:'50% 0%'}},{{rotation:-20,transformOrigin:'50% 0%',duration:.2,yoyo:true,repeat:{R(.2)},ease:'none'}},{a+.3:.2f});tl.fromTo('{i}',{{y:0}},{{y:-8,duration:.2,yoyo:true,repeat:{R(.2)},ease:'sine.inOut'}},{a+.3:.2f});")
    elif mode == 'listen':
        for k in range(R(1.8)):
            t = a + .6 + k * 1.8
            js(f"tl.to('.{c}_h',{{rotation:-12,transformOrigin:'100% 100%',duration:.25,ease:'power2.out'}},{t:.2f});tl.to('.{c}_h',{{rotation:8,transformOrigin:'100% 100%',duration:.35,ease:'power2.inOut'}},{t+.5:.2f});tl.to('.{c}_h',{{rotation:0,transformOrigin:'100% 100%',duration:.3}},{t+1.1:.2f});")
def bob(n, key, a, d, amp=14, per=1.4):
    js(f"tl.fromTo('#s{n}_{key}',{{y:0}},{{y:{-amp},duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.6:.2f});")
def sway(n, key, a, d, ang=4, per=1.2, org='50% 100%'):
    js(f"tl.fromTo('#s{n}_{key}',{{rotation:{-ang},transformOrigin:'{org}'}},{{rotation:{ang},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.4:.2f});")
def den_pin(x, y, rot=0, cone=True):
    o = f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-14" y="-20" width="110" height="40" rx="10" fill="#4a4a54" stroke="#16161c" stroke-width="6"/><rect x="96" y="-30" width="30" height="60" rx="8" fill="#c8c8d0" stroke="#16161c" stroke-width="6"/>'
    if cone: o += '<polygon points="126,-26 520,-170 520,170 126,26" fill="#fff6b0" opacity=".35"/>'
    return o + '</g>'
def zzz(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" font-weight="900" fill="#cfe0ff" stroke="#16204a" stroke-width="5" paint-order="stroke"><text x="0" y="0" font-size="90">Z</text><text x="70" y="-70" font-size="70">z</text><text x="120" y="-130" font-size="52">z</text></g>'
def notes(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#ffd24a" stroke="#4a2a08" stroke-width="5"><ellipse cx="0" cy="0" rx="24" ry="18"/><path d="M22 0 V-90 q30 10 40 40" fill="none"/><ellipse cx="110" cy="-50" rx="24" ry="18"/><path d="M132 -50 V-140 q30 10 40 40" fill="none"/></g>'
def tai(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-30 80 Q-90 20 -70 -60 Q-40 -130 30 -110 Q100 -90 90 -20 Q84 30 40 40 Q10 50 20 90 Q10 130 -30 80Z" fill="#f6c8a0" stroke="#4a2a14" stroke-width="8" stroke-linejoin="round"/><path d="M-10 -40 Q10 -70 40 -50 Q50 -20 20 0" fill="none" stroke="#c8906a" stroke-width="7" stroke-linecap="round"/></g>'
def nguoila(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-80 -150 -30 -190 L30 -190 Q80 -150 70 0Z" fill="#0c0c14" stroke="#000" stroke-width="5"/><circle cx="0" cy="-240" r="50" fill="#0c0c14"/><path d="M-80 -260 H80 L60 -300 H-60Z" fill="#0c0c14"/><ellipse cx="-18" cy="-236" rx="7" ry="9" fill="#ffd24a"/><ellipse cx="18" cy="-236" rx="7" ry="9" fill="#ffd24a"/></g>'
def meo_den(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-40" rx="70" ry="40" fill="#0c0c14"/><circle cx="-60" cy="-70" r="32" fill="#0c0c14"/><path d="M-84 -94 l6 -30 l22 22Z M-48 -98 l12 -26 l12 30Z" fill="#0c0c14"/><circle cx="-70" cy="-72" r="6" fill="#ffd24a"/><circle cx="-50" cy="-72" r="6" fill="#ffd24a"/><path d="M60 -50 q50 -20 40 -80" stroke="#0c0c14" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
def then_cai(x, y, mode='shut'):
    dx = 0 if mode == 'shut' else -130
    return f'<g transform="translate({x},{y})"><rect x="{-170+dx}" y="-18" width="210" height="36" rx="12" fill="#6a6a74" stroke="#0a0a0e" stroke-width="6"/><rect x="-190" y="-34" width="40" height="68" rx="8" fill="#3a3a44" stroke="#0a0a0e" stroke-width="6"/><rect x="50" y="-34" width="40" height="68" rx="8" fill="#3a3a44" stroke="#0a0a0e" stroke-width="6"/></g>'
