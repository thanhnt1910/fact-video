import random as _random
_FN = {f.__name__: (f, dy) for r, w, f, dy in SCENES}
SCENES = []
for r, w, nm, pl in PLAN:
    f, dy = _FN[nm]
    SCENES.append((r, w, peeled(f) if pl else f, dy))

BGS = {**BGS_NEW, 'dawn': lambda n: bg_field(n, 'dawn'), 'dawn_nofield': lambda n: '<rect x="-300" y="-300" width="1680" height="2600" fill="#93b858"/>', 'dusk': lambda n: bg_field(n, 'dusk'),
       'street': bg_street, 'yard': bg_garden, 'yard_night': lambda n: bg_yard(n, True), 'room': bg_room, 'earth': bg_earth, 'night': bg_night, 'dark': bg_dark}


# ---------- diễn xuất ----------
# tên cảnh -> {chỉ số người: [(giây tương đối so với đầu cảnh, hành động, ...)]}
D = lambda r: round(REG[r + 1] - REG[r], 2)
MOODS = {
 's1a': {0: [(.2, 'walkto', 300, 1.6), (1.9, 'talk', 2)]},
 's1b': {0: [(.3, 'pat', 3), (1.6, 'talk', 2)]},
 's2a': {0: [(.2, 'yawn'), (1.4, 'surprise')], 1: [(.5, 'smile'), (1.8, 'talk', 3)]},
 's2b': {0: [(.2, 'yawn'), (1.2, 'talk', 2)]},
 's3a': {0: [(.3, 'smile'), (1.0, 'talk', 3)]},
 's3b': {0: [(.3, 'talk', 2)], 1: [(.5, 'nod', 2)]},
 's4b': {0: [(.3, 'sad'), (1.6, 'shiver', 3)]},
 's5a': {0: [(.3, 'think'), (1.4, 'talk', 2)], 1: [(.5, 'nod', 2)]},
 's6a': {0: [(.3, 'walkto', 250, 2.4)], 1: [(.3, 'walkto', -250, 2.4)]},
 's8b': {0: [(.3, 'shiver', 4), (2.0, 'sad')]},
 's9a': {0: [(.3, 'talk', 3)], 1: [(.5, 'nod', 2)]},
 's10a': {0: [(.3, 'smile'), (1.4, 'nod', 2)]},
 's10b': {0: [(.3, 'walkto', -300, 2.0)]},
 's11a': {0: [(.5, 'surprise')]},
 's11b': {0: [(.2, 'surprise'), (1.2, 'sad')], 1: [(.3, 'surprise'), (1.4, 'sad')]},
 's12a': {0: [(.3, 'think'), (1.4, 'shiver', 2)]},
 's12b': {0: [(.3, 'shiver', 4), (2.0, 'nod', 2)]},
 's13a': {0: [(.3, 'point', 'R', 2.4), (3.0, 'smile')]},
 's13b': {0: [(.3, 'walkto', -700, 2.4)]},
 's15a': {0: [(.3, 'pull'), (1.4, 'smile')]},
 's15b': {0: [(.3, 'press'), (1.5, 'smile')]},
 's16a': {0: [(.2, 'think'), (1.4, 'talk', 2)], 1: [(.5, 'smile'), (1.8, 'nod', 2)]},
 's16b': {0: [(.3, 'talk', 3), (2.0, 'smile')]},
 's19b': {0: [(.3, 'sleepy'), (1.5, 'breathe', 3)]},
 's20a': {0: [(.3, 'pat', 3), (2.0, 'smile')]},
 's20b': {0: [(.3, 'smile'), (1.6, 'nod', 2)]},
 's21b': {0: [(.3, 'smile'), (1.6, 'nod', 2)], 1: [(.5, 'hop', 2)], 2: [(.4, 'wave', 3)]},
 's23a': {0: [(.3, 'wave')], 1: [(.5, 'smile'), (.9, 'wave')]},
}
SITS = {}
MOODS.update({
 's2a': {0: [(.2, 'yawn'), (1.3, 'talk', 3)]},
 's2b': {0: [(.2, 'talk', 3)], 1: [(.6, 'smile'), (1.8, 'nod', 2)]},
 's3a': {0: [(.3, 'smile'), (.8, 'point', 'R', 2.4)]},
 's3b': {0: [(.3, 'nod', 3)]},
 's5b': {0: [(.3, 'think'), (1.4, 'talk', 3)]},
 's9a': {0: [(.3, 'talk', 3)]},
 's11b': {0: [(.2, 'surprise'), (1.2, 'hop', 2)], 1: [(.3, 'sad')]},
 's12b': {0: [(.3, 'shiver', 4)]},
 's14b': {0: [(.3, 'pull'), (1.6, 'smile')]},
 's16a': {0: [(.2, 'think'), (1.4, 'talk', 2)]},
 's16b': {0: [(.3, 'talk', 3), (2.0, 'smile')]},
 's19b': {0: [(.3, 'sleepy'), (1.5, 'breathe', 3)]},
 's22a': {0: [(.3, 'point', 'up', 2.0), (2.4, 'smile')], 1: [(.4, 'wave', 2), (2.0, 'smile')]},
 's23a': {0: [(.3, 'wave')], 1: [(.5, 'smile'), (.9, 'wave')]},
 's13c': {0: [(.2, 'smile'), (.9, 'nod', 2)]},
 's15c': {0: [(.2, 'smile'), (1.0, 'nod', 2)]},
 's18c': {0: [(.2, 'smile'), (.9, 'nod', 2)]},
})
SPECIFIC = {'shake', 'hug', 'hugarms', 'open', 'pat', 'point', 'stop', 'press', 'pull', 'shiver', 'cup', 'whisper', 'peek', 'yawn', 'beckon', 'rock', 'sleepy', 'breathe'}
_SITTING = set()
def _leg(uid, side, ang, t, dur=.17):
    if uid in _SITTING:
        js(f"tl.to('#{uid}_sit{side}',{{rotation:{ang},svgOrigin:'{-30 if side == 'L' else 30} -64',duration:{dur},ease:'none'}},{t:.2f});"); return
    js(f"tl.to('#{uid}_l{side}',{{rotation:{ang},svgOrigin:'{-30 if side == 'L' else 30} -110',duration:{dur},ease:'none'}},{t:.2f});")
def _arm(uid, side, ang, t, dur=.5, ease='power2.inOut'):
    P = _PCACHE[_KIND[uid]]; sx, sy = P['sh'][0 if side == 'L' else 1]
    js(f"tl.to('#{uid}_a{side}',{{rotation:{ang},svgOrigin:'{sx} {sy}',duration:{dur},ease:'{ease}'}},{t:.2f});")
def _head(uid, ang, t, dur=.5, y=0):
    P = _PCACHE[_KIND[uid]]
    js(f"tl.to('#{uid}_h',{{rotation:{ang},y:{y},svgOrigin:'0 {P['neck']}',duration:{dur},ease:'power2.inOut'}},{t:.2f});")
def _mouth(uid, kind, t):
    for k in ('m', 'ms', 'mf', 'mo'): js(f"tl.set('#{uid}_{k}',{{opacity:{1 if k == kind else 0}}},{t:.2f});")
def _brow(uid, y, t, dur=.3): js(f"tl.to('#{uid}_b',{{y:{y},duration:{dur}}},{t:.2f});")
def _torso(uid, t, **kw):
    props = ','.join(f"{k}:{v}" for k, v in kw.items() if k != 'dur')
    js(f"tl.to('#{uid}_t',{{{props},svgOrigin:'0 -6',duration:{kw.get('dur', .5)},ease:'power2.inOut'}},{t:.2f});")
_KIND = {}
def act(n, a, d, name):
    mood = MOODS.get(name, {})
    for k, (uid, kind, x, y, s) in enumerate(PEOPLE):
        _KIND[uid] = kind; P = _PCACHE[kind]
        # nhịp thở, đầu lắc nhẹ, chớp mắt
        T1 = 1.5 + .17 * k; T2 = 2.0 + .23 * k
        js(f"tl.fromTo('#{uid}_t',{{scaleY:.992}},{{scaleY:1.012,svgOrigin:'0 -6',duration:{T1:.2f},yoyo:true,repeat:{int(d / T1) + 1},ease:'sine.inOut'}},{a:.2f});")
        js(f"tl.fromTo('#{uid}_h',{{rotation:-1.6}},{{rotation:1.6,svgOrigin:'0 {P['neck']}',duration:{T2:.2f},yoyo:true,repeat:{int(d / T2) + 1},ease:'sine.inOut'}},{a + .1 * k:.2f});")
        t = a + .8 + .55 * k
        while t < a + d - .2:
            js(f"tl.to('#{uid}_e',{{scaleY:.08,svgOrigin:'0 {P['eyeY']}',duration:.07,yoyo:true,repeat:1}},{t:.2f});"); t += 3.1 + .35 * (k % 3)
        _rnd = _random.Random(sum(map(ord, name)) * 7 + k)
        if k in SITS.get(name, []):
            _SITTING.add(uid)
            js(f"tl.set('#{uid}_lL,#{uid}_lR',{{opacity:0}},{a:.2f});tl.set('#{uid}_stool,#{uid}_sit',{{opacity:1}},{a:.2f});")
        _cues = []
        for c in mood.get(k, []):
            if c[1] == 'hug': _cues += [(c[0], 'walkto', c[2], c[3]), (c[0] + c[3], 'hugarms')]
            else: _cues.append(c)
        _spec = any(c[1] in SPECIFIC for c in _cues)
        _walks = any(c[1] in ('walkin', 'walkto') for c in _cues)
        _oth = [p for j, p in enumerate(PEOPLE) if j != k]
        _px = min(_oth, key=lambda p: abs(p[2] - x))[2] if _oth else (0 if x > 540 else 1080)
        sg = 1 if _px > x else -1
        def TWD(a, tow=True):
            q = sg if tow else -sg
            return ('R', -a) if q > 0 else ('L', a)
        if not _walks:
            TW = 2.6 + .4 * k
            js(f"tl.fromTo('#{uid}',{{x:'-=9'}},{{x:'+=9',duration:{TW:.2f},yoyo:true,repeat:{int(d / TW) + 1},ease:'sine.inOut'}},{a:.2f});")
        tg = a + .7 + .45 * k
        while tg < a + d - 1.0 and not _spec:
            sd, an = ('L', _rnd.choice([20, 30, 40])) if _rnd.random() < .5 else ('R', -_rnd.choice([20, 30, 40]))
            _arm(uid, sd, an, tg, .4); _arm(uid, sd, 0, tg + .6, .5)
            if _rnd.random() < .5: _head(uid, _rnd.choice([-7, 7]), tg, .4); _head(uid, 0, tg + .7, .5)
            tg += 1.5 + _rnd.random() * .7
        for cue in _cues:
            ti = a + cue[0]; kindc = cue[1]
            if ti > a + d - .15: continue
            toward_left = x > 540   # furnace ở giữa: người bên phải đưa tay trái ra
            if kindc == 'smile': _mouth(uid, 'ms', ti); _brow(uid, -3, ti)
            elif kindc == 'sad': _mouth(uid, 'mf', ti); _head(uid, 6, ti, .7, 6); _torso(uid, ti, scaleY=.985, dur=.7)
            elif kindc == 'surprise':
                _mouth(uid, 'mo', ti); _brow(uid, -7, ti, .15); _head(uid, -5, ti, .25, -4); _torso(uid, ti, y=-10, dur=.2); _torso(uid, ti + .25, y=0, dur=.4)
                _arm(uid, 'L', 26, ti, .25); _arm(uid, 'R', -26, ti, .25)
            elif kindc == 'think': _head(uid, 8, ti, .6); _brow(uid, -4, ti); _mouth(uid, 'm', ti); _arm(uid, 'R' if x < 540 else 'L', (-22 if x < 540 else 22), ti, .6)
            elif kindc == 'offer':
                side, ang = ('L', 62) if toward_left else ('R', -62)
                _arm(uid, side, ang, ti, .55); _head(uid, 0, ti, .4, 4)
                if len(cue) > 2: _arm(uid, side, 0, ti + cue[2], .6)
            elif kindc == 'bow':
                for j in range(max(1, int(cue[2]) if len(cue) > 2 else 2)):
                    tj = ti + j * 1.5
                    _head(uid, 0, tj, .5, 16); _torso(uid, tj, scaleY=.96, dur=.5); _head(uid, 0, tj + .7, .6, 0); _torso(uid, tj + .7, scaleY=1, dur=.6)
                _arm(uid, 'L', -14, ti, .5); _arm(uid, 'R', 14, ti, .5)
            elif kindc == 'no':
                for j in range(3): _head(uid, 9 if j % 2 == 0 else -9, ti + j * .45, .22)
                _head(uid, 0, ti + 1.4, .3); _arm(uid, 'L', 24, ti, .3); _arm(uid, 'R', -24, ti, .3)
            elif kindc == 'hop':
                for j in range(int(cue[2]) if len(cue) > 2 else 3): _torso(uid, ti + j * .5, y=-14, dur=.2); _torso(uid, ti + j * .5 + .2, y=0, dur=.25)
                _mouth(uid, 'ms', ti); _arm(uid, 'L', 30, ti, .3); _arm(uid, 'R', -30, ti, .3)
            elif kindc == 'nod':
                for j in range(int(cue[2]) if len(cue) > 2 else 2): _head(uid, 0, ti + j * .8, .25, 10); _head(uid, 0, ti + j * .8 + .3, .3, 0)
            elif kindc == 'wave':
                _arm(uid, 'R', -125, ti, .45); _mouth(uid, 'ms', ti)
                for j in range(int(cue[2]) if len(cue) > 2 else 3): _arm(uid, 'R', -150, ti + .5 + j * .5, .25); _arm(uid, 'R', -105, ti + .75 + j * .5, .25)
            elif kindc == 'talk':
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _mouth(uid, 'mo', ti + j * .42); _mouth(uid, 'm', ti + j * .42 + .2)
            elif kindc == 'sob':
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _torso(uid, ti + j * .5, y=4, dur=.2); _torso(uid, ti + j * .5 + .2, y=0, dur=.3)
                _mouth(uid, 'mf', ti); _head(uid, 7, ti, .6, 8)
            elif kindc in ('walkin', 'walkto'):
                dx, dur = cue[2], cue[3]
                if kindc == 'walkin':
                    js(f"tl.from('#{uid}',{{x:{dx},duration:{dur},ease:'none'}},{ti:.2f});")
                    js(f"tl.from('#{uid}_s',{{scale:{SCALES[uid] * .94:.3f},svgOrigin:'0 0',duration:{dur},ease:'none'}},{ti:.2f});")
                else: js(f"tl.to('#{uid}',{{x:'+={dx}',duration:{dur},ease:'none'}},{ti:.2f});")
                for j in range(max(1, int(dur / .34))):
                    tj = ti + j * .34
                    _torso(uid, tj, y=-9, dur=.17); _torso(uid, tj + .17, y=0, dur=.17)
                    _arm(uid, 'L', 24 if j % 2 == 0 else -24, tj, .17, 'none'); _arm(uid, 'R', -24 if j % 2 == 0 else 24, tj, .17, 'none')
                    _leg(uid, 'L', 22 if j % 2 == 0 else -22, tj); _leg(uid, 'R', -22 if j % 2 == 0 else 22, tj)
                _arm(uid, 'L', 0, ti + dur, .3); _arm(uid, 'R', 0, ti + dur, .3); _leg(uid, 'L', 0, ti + dur, .2); _leg(uid, 'R', 0, ti + dur, .2)
            elif kindc == 'shrink': _head(uid, 0, ti, .4, 14); _torso(uid, ti, scaleY=.965, dur=.4); _mouth(uid, 'mf', ti)
            elif kindc == 'nose': _head(uid, -8, ti, .3, 2); _mouth(uid, 'mf', ti); _brow(uid, 3, ti); _arm(uid, 'R', 150, ti, .35)
            elif kindc == 'hugarms':
                s1, a1 = TWD(78); s2, a2 = TWD(52, False); _arm(uid, s1, a1, ti, .5); _arm(uid, s2, -a2 if False else (a1 * .6), ti, .5)
                _head(uid, 0, ti, .5, 8); _mouth(uid, 'ms', ti)
            elif kindc == 'open':
                s1, a1 = TWD(72); _arm(uid, s1, a1, ti, .5); s2, a2 = TWD(40, False); _arm(uid, s2, -a2, ti, .5); _mouth(uid, 'ms', ti)
            elif kindc == 'pat':
                s1, a1 = TWD(60); _arm(uid, s1, a1, ti, .4)
                for j in range(int(cue[2]) if len(cue) > 2 else 4):
                    _arm(uid, s1, a1 * 1.3, ti + .4 + j * .7, .3); _arm(uid, s1, a1 * .85, ti + .7 + j * .7, .35)
                    _torso(uid, ti + .4 + j * .7, y=-3, dur=.3); _torso(uid, ti + .7 + j * .7, y=0, dur=.35)
                _arm(uid, s1, 0, ti + .5 + (int(cue[2]) if len(cue) > 2 else 4) * .7, .5); _mouth(uid, 'ms', ti)
            elif kindc == 'point':
                dr = cue[2] if len(cue) > 2 else 'up'
                if dr == 'R': s1, a1 = 'R', -98
                elif dr == 'L': s1, a1 = 'L', 98
                else: s1, a1 = ('R', -135) if x < 540 else ('L', 135)
                _arm(uid, s1, a1, ti, .4); _head(uid, 6 if a1 < 0 else -6, ti, .4); _arm(uid, s1, 0, ti + (cue[3] if len(cue) > 3 else 1.6), .5); _head(uid, 0, ti + 1.7, .4)
            elif kindc == 'stop':
                s1, a1 = TWD(105); _arm(uid, s1, a1, ti, .35)
                for j in range(3): _head(uid, 8 if j % 2 == 0 else -8, ti + .2 + j * .45, .22)
                _head(uid, 0, ti + 1.5, .3); _arm(uid, s1, 0, ti + 1.8, .5)
            elif kindc == 'press':
                for j in range(int(cue[2]) if len(cue) > 2 else 3):
                    tj = ti + j * 1.0
                    _arm(uid, 'L', 48, tj, .4); _arm(uid, 'R', -48, tj, .4); _arm(uid, 'L', 82, tj + .45, .45); _arm(uid, 'R', -82, tj + .45, .45)
                    _torso(uid, tj + .45, scaleY=.985, dur=.4); _torso(uid, tj, scaleY=1, dur=.4); _head(uid, 0, tj + .45, .4, 4); _head(uid, 0, tj, .3, 0)
                _arm(uid, 'L', 0, ti + (int(cue[2]) if len(cue) > 2 else 3) * 1.0 + .3, .5); _arm(uid, 'R', 0, ti + (int(cue[2]) if len(cue) > 2 else 3) * 1.0 + .3, .5)
            elif kindc == 'pull':
                s1, a1 = ('R', -88) if x < 540 else ('L', 88)
                _arm(uid, s1, a1, ti, .35); _head(uid, 0, ti, .3, 6)
                for j in range(int(cue[2]) if len(cue) > 2 else 3):
                    tj = ti + .45 + j * .8
                    _arm(uid, s1, a1 * .62, tj, .3); _torso(uid, tj, y=3, scaleY=.975, dur=.3); _arm(uid, s1, a1, tj + .4, .3); _torso(uid, tj + .4, y=0, scaleY=1, dur=.3)
                _arm(uid, s1, 0, ti + .5 + (int(cue[2]) if len(cue) > 2 else 3) * .8, .5)
            elif kindc == 'shiver':
                for j in range(int(cue[2]) if len(cue) > 2 else 8):
                    _torso(uid, ti + j * .13, x=(4 if j % 2 == 0 else -4), dur=.06); _head(uid, 3 if j % 2 == 0 else -3, ti + j * .13, .06)
                _torso(uid, ti + (int(cue[2]) if len(cue) > 2 else 8) * .13, x=0, dur=.1); _mouth(uid, 'mf', ti); _arm(uid, 'L', 30, ti, .3); _arm(uid, 'R', -30, ti, .3)
            elif kindc == 'cup':
                s1, a1 = ('R', 152) if x < 540 else ('L', -152)
                _arm(uid, s1, a1, ti, .4); _head(uid, 9 if x < 540 else -9, ti, .4); _brow(uid, -3, ti)
                _arm(uid, s1, 0, ti + (cue[2] if len(cue) > 2 else 2.0), .5); _head(uid, 0, ti + (cue[2] if len(cue) > 2 else 2.0), .4)
            elif kindc == 'whisper':
                s1, a1 = ('R', 150) if x < 540 else ('L', -150)
                _arm(uid, s1, a1, ti, .35); _head(uid, 8 * sg * (1 if x < 540 else -1) * -1, ti, .35)
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _mouth(uid, 'mo', ti + .3 + j * .4); _mouth(uid, 'm', ti + .5 + j * .4)
                _arm(uid, s1, 0, ti + .6 + (int(cue[2]) if len(cue) > 2 else 4) * .4, .5); _head(uid, 0, ti + .6 + (int(cue[2]) if len(cue) > 2 else 4) * .4, .4)
            elif kindc == 'peek':
                _head(uid, 10 * sg * -1, ti, .5, 3); _torso(uid, ti, x=10 * sg, dur=.5); _brow(uid, -5, ti)
                _head(uid, 0, ti + (cue[2] if len(cue) > 2 else 2.0), .5); _torso(uid, ti + (cue[2] if len(cue) > 2 else 2.0), x=0, dur=.5)
            elif kindc == 'yawn':
                s1, a1 = ('R', 150) if x < 540 else ('L', -150)
                _mouth(uid, 'mo', ti); _arm(uid, s1, a1, ti, .5); _head(uid, -6, ti, .5, -2); _torso(uid, ti, scaleY=1.03, dur=.6)
                _mouth(uid, 'm', ti + 1.3); _arm(uid, s1, 0, ti + 1.3, .5); _head(uid, 0, ti + 1.3, .5); _torso(uid, ti + 1.3, scaleY=1, dur=.5)
            elif kindc == 'beckon':
                s1, a1 = TWD(118); _arm(uid, s1, a1, ti, .4); _mouth(uid, 'ms', ti)
                for j in range(int(cue[2]) if len(cue) > 2 else 3): _arm(uid, s1, a1 * 1.22, ti + .5 + j * .5, .22); _arm(uid, s1, a1 * .9, ti + .72 + j * .5, .22)
                _arm(uid, s1, 0, ti + .6 + (int(cue[2]) if len(cue) > 2 else 3) * .5, .5)
            elif kindc == 'rock':
                for j in range(int(cue[2]) if len(cue) > 2 else 4):
                    tj = ti + j * 1.2
                    _torso(uid, tj, x=12, dur=.6); _head(uid, 4, tj, .6); _torso(uid, tj + .6, x=-12, dur=.6); _head(uid, -4, tj + .6, .6)
                _torso(uid, ti + (int(cue[2]) if len(cue) > 2 else 4) * 1.2, x=0, dur=.4)
                s1, a1 = TWD(58); _arm(uid, s1, a1, ti, .4)
                for j in range(int((cue[2] if len(cue) > 2 else 4) * 1.2 / .6)): _arm(uid, s1, a1 * (1.25 if j % 2 == 0 else .85), ti + .4 + j * .6, .3)
                for j in range(int(cue[2]) if len(cue) > 2 else 4): _mouth(uid, 'mo', ti + j * 1.2 + .2); _mouth(uid, 'ms', ti + j * 1.2 + .8)
            elif kindc == 'sleepy':
                _head(uid, 16 * (1 if x < 540 else -1), ti, .9, 10); _torso(uid, ti, scaleY=.97, dur=.9); _mouth(uid, 'ms', ti)
                js(f"tl.to('#{uid}_e',{{scaleY:.08,svgOrigin:'0 {P['eyeY']}',duration:.3}},{ti + .3:.2f});")
            elif kindc == 'breathe':
                for j in range(int(cue[2]) if len(cue) > 2 else 2):
                    tj = ti + j * 2.0
                    _arm(uid, 'L', 22, tj, .9); _arm(uid, 'R', -22, tj, .9); _torso(uid, tj, scaleY=1.04, dur=.9); _head(uid, 0, tj, .9, -3)
                    _arm(uid, 'L', 4, tj + 1.0, .9); _arm(uid, 'R', -4, tj + 1.0, .9); _torso(uid, tj + 1.0, scaleY=.99, dur=.9); _head(uid, 0, tj + 1.0, .9, 2)
            elif kindc == 'shake':
                tj = ti; j = 0
                while tj < min(ti + cue[2], a + d - .1):
                    _leg(uid, 'L', 22 if j % 2 == 0 else -4, tj, .1); _leg(uid, 'R', -4 if j % 2 == 0 else 22, tj, .1); _torso(uid, tj, y=(-6 if j % 2 == 0 else 0), dur=.1)
                    tj += .2; j += 1
                _leg(uid, 'L', 0, tj, .15); _leg(uid, 'R', 0, tj, .15); _torso(uid, tj, y=0, dur=.15)
            elif kindc == 'lie': pass
    if PEOPLE and not mood and os.environ.get('NX_LIST'): print('NOMOOD', name, [(p[1], p[2]) for p in PEOPLE])
    elif PEOPLE and os.environ.get('NX_LIST'): print('MOOD', name, [(p[1], p[2]) for p in PEOPLE])

# ---------- ghép ----------
EXEMPT = set(globals().get('EXEMPT_EXTRA', set())) | {'s0_','s13c','s15c','s18c','s2a','s2b','s3a','s3b','s5b','s6a','s9a','s12b','s14b','s16a','s16b','s17a','s17b','s19b'}
from popw import POPW
def popwords(n, a, d, name, ex):
    o = ''
    for i, (t0, text, col, rot, py) in enumerate(POPW.get(name.removesuffix('_p'), [])):
        t0 = min(t0, max(.3, d - .5)); y = py if py else (640 if ex else 330); sz = 120 if len(text) < 11 else 100
        rays = ''.join(f'<path d="M540 {y-40} L{540+int(560*__import__("math").cos(k*.5236))} {y-40+int(300*__import__("math").sin(k*.5236))}" stroke="#fff" stroke-width="10" opacity=".28" stroke-linecap="round"/>' for k in range(12))
        o += f'<g transform="rotate({rot} 540 {y})"><g id="s{n}_pw{i}">{rays}{txt(540, y, text, sz, col)}</g></g>'
        js(f"gsap.set('#s{n}_pw{i}',{{opacity:0}});tl.fromTo('#s{n}_pw{i}',{{scale:.2,opacity:0,svgOrigin:'540 {y}'}},{{scale:1,opacity:1,duration:.34,ease:'back.out(3)'}},{a+t0:.2f});tl.to('#s{n}_pw{i}',{{scale:1.07,svgOrigin:'540 {y}',duration:.3,yoyo:true,repeat:{max(1,int((d-t0)/.3))},ease:'sine.inOut'}},{a+t0+.4:.2f});")
    return o
def build():
    SCENES.sort(key=lambda t_: t_[0])
    # chia cảnh
    byrow = {}
    for r, w, f, dy in SCENES: byrow.setdefault(r, []).append((w, f, dy))
    plan = []
    for r in range(N):
        shots = byrow.get(r, [])
        if not shots: raise SystemExit(f'thiếu cảnh cho câu {r+1}')
        a0, b0 = REG[r], REG[r + 1]
        tw = sum(x[0] for x in shots); t = a0
        for w, f, dy in shots:
            dd = (b0 - a0) * w / tw
            plan.append((r, round(t, 2), round(dd, 2), f, dy)); t += dd
    htmls = []
    for k, (r, a, d, f, dy) in enumerate(plan):
        n = k + 1
        _ex = getattr(f, '__name__', '') in EXEMPT
        globals()['ZOOM_ON'] = not _ex
        PEOPLE.clear(); content, bgk = f(n, a, d)
        content += popwords(n, a, d, getattr(f, '__name__', ''), _ex)
        act(n, a, d, getattr(f, '__name__', '').removesuffix('_p'))
        content += ''.join(f'<circle class="s{n}_mt" cx="{rnd.randint(60,1020)}" cy="{rnd.randint(520,1000)}" r="{rnd.choice([2,3,4,5])}" fill="#ffe9a8" opacity=".{rnd.randint(2,5)}"/>' for _ in range(14))
        js(f"tl.to('.s{n}_mt',{{y:-300,x:'+=26',duration:{d+.4:.2f},ease:'none',stagger:.05}},{max(0,a-.2):.2f});")
        js(f"if(document.getElementById('s{n}_far'))tl.fromTo('#s{n}_far',{{x:14}},{{x:-24,duration:{d+.3:.2f},ease:'none'}},{max(0,a-.1):.2f});if(document.getElementById('s{n}_near'))tl.fromTo('#s{n}_near',{{x:-8}},{{x:10,duration:{d+.3:.2f},ease:'none'}},{max(0,a-.1):.2f});")
        if f'id="s{n}_gh"' in content: js(f"tl.to('#s{n}_gh',{{y:-14,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});")
        bgsvg = BGS[bgk if bgk != 'dawn_nofield' else 'dawn_nofield'](n)
        if bgk == 'yard': garden_anim(n, a, d)
        if bgk in ('hien', 'dong_n', 'dong_d', 'dong_m'): night_anim(n, a, d, bgk)
        if bgk in ('ph29', 'cua29', 'bep29', 'goc29', 'dem29', 'pho29', 'hien29', 'ky29', 'chieu29', 'plan29'): bg_anim20(n, a, d, bgk); amb29(n, a, d, bgk)
        if bgk == 'dawn_nofield': bgsvg = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDawn)"/>{cloud(300,200,1.2,.5)}</g><g id="s{n}_near">' + field_rows(300, 8, 6, 1.0) + '</g>'
        ZT_ = 'translate(0,0)' if _ex else f'translate({540*(1-ZS):.1f},{1500-1040*ZS:.1f}) scale({ZS})'
        sA = max(0, a - .14); sD = round(d + (.48 if a > 0 else .34), 2)
        if a + d >= TOTAL - .05: sD = round(TOTAL - sA, 2)
        htmls.append(f'''  <div id="s{n}" class="scene clip" data-start="{sA:.2f}" data-duration="{sD:.2f}" data-track-index="{n % 2}">
    <svg viewBox="0 0 1080 1920"><g transform="{ZT_}"><g id="s{n}_cam">{bgsvg}<g transform="translate(0,{dy})">{fix(content)}</g></g></g></svg>
  </div>''')
        newrow = (k == 0) or plan[k-1][0] != r
        js(f"tl.set('#s{n}',{{opacity:{1 if a==0 else 0}}},0);")
        if a > 0:
            st = a - .14
            if newrow:
                js(f"tl.fromTo('#s{n}',{{opacity:0,scale:1.3,filter:'blur(9px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.34,ease:'power2.out'}},{st:.2f});")
            else:
                js(f"tl.fromTo('#s{n}',{{opacity:0,scale:1.07,filter:'blur(3px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.26,ease:'power2.out'}},{st:.2f});")
        if a + d < TOTAL - .05:
            js(f"tl.to('#s{n}',{{scale:1.1,duration:.3,ease:'power1.in'}},{a+d-.16:.2f});tl.set('#s{n}',{{opacity:0}},{a+d+.2:.2f});")
    return htmls, plan

BRK = set('là thì nên bị khỏi ra và cho để còn nhưng vì với khi rồi chứ mà sang từ trong ở'.split())
def chunks(words):
    out = []; cur = []
    clen = lambda c: sum(len(x[0]) for x in c) + len(c) - 1
    for w in words:
        if cur and clen(cur + [w]) > 16: out.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.,?!]$', w[0]): out.append(cur); cur = []
    if cur: out.append(cur)
    m = []
    for c in out:
        if m and len(c) == 1 and clen(m[-1] + c) <= 18: m[-1] += c
        else: m.append(c)
    if len(m) > 1 and len(m[0]) == 1 and clen(m[0] + m[1]) <= 18: m[1] = m[0] + m[1]; m = m[1:]
    return m

js("gsap.set('#wipe',{skewX:-12,x:-1400});")
htmls, plan = build()
CH = chunks(WORDS)
cap_html = ''.join('<div class="chunk" id="ck%d">%s</div>' % (ci, ''.join('<span class="w" id="w%d_%d">%s</span>' % (ci, wi, w[0]) for wi, w in enumerate(ch))) for ci, ch in enumerate(CH))
cap_js = []
for ci, ch in enumerate(CH):
    a0 = ch[0][1]; b0 = max(ch[-1][2] + .15, a0 + .55)
    if ci + 1 < len(CH): b0 = min(b0, CH[ci + 1][0][1] - .03)
    cap_js.append(f"tl.set('#ck{ci}',{{opacity:1}},{a0:.2f});tl.fromTo('#ck{ci}',{{y:26}},{{y:0,duration:.16,ease:'power3.out'}},{a0:.2f});tl.set('#ck{ci}',{{opacity:0}},{b0:.2f});")
    for wi, w in enumerate(ch):
        cap_js.append(f"tl.to('#w{ci}_{wi}',{{color:'#ffd24a',scale:1.1,duration:.09,ease:'power2.out'}},{w[1]:.2f});tl.to('#w{ci}_{wi}',{{color:'#fff8e6',scale:1,duration:.16}},{max(w[2]-.02,w[1]+.1):.2f});")

doc = f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="gsap.min.js"></script>
<style>
  :root{{--ground:#2a0c08;--ink:#fff8e6;--gold:#ffd24a}}
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--ground)}}
  #root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Noto Sans",sans-serif}}
  .scene{{position:absolute;inset:0;overflow:hidden}}
  #wipe{{position:absolute;top:-100px;left:0;width:420px;height:2120px;z-index:30;opacity:0;pointer-events:none;background:linear-gradient(90deg,rgba(255,236,190,0),rgba(255,226,150,.85) 45%,rgba(255,255,255,.95) 55%,rgba(255,226,150,0))}}
  .scene svg{{position:absolute;inset:0;width:1080px;height:1920px}}
  #vig{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 42%,rgba(30,8,4,0) 48%,rgba(30,8,4,.5) 100%)}}
  #grain{{position:absolute;inset:0;pointer-events:none;opacity:.08;mix-blend-mode:overlay;background-size:220px;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='4'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}}
  #title{{position:absolute;left:40px;right:40px;top:36px;text-align:center;font-family:"Noto Sans",sans-serif;font-weight:900;color:#fff3d6;text-shadow:-5px -5px 0 #2a0c08,5px -5px 0 #2a0c08,-5px 5px 0 #2a0c08,5px 5px 0 #2a0c08,0 10px 24px rgba(0,0,0,.6)}}
  #title .t1{{font-size:54px;line-height:1.2;white-space:nowrap}}#title .t2{{font-size:54px;line-height:1.15;color:#ffd24a;white-space:nowrap}}
  #warm{{position:absolute;inset:0;pointer-events:none;background:rgba(255,170,70,.05)}}
  #caps{{position:absolute;left:120px;right:300px;top:1100px;height:200px}}
  .chunk{{position:absolute;left:0;right:0;top:0;text-align:center;opacity:0;font-weight:800;font-size:64px;line-height:1.24;color:var(--ink)}}
  .w{{display:inline-block;margin:0 .16em;color:#d9ceb4;text-shadow:-4px -4px 0 #140604,4px -4px 0 #140604,-4px 4px 0 #140604,4px 4px 0 #140604,0 6px 14px rgba(0,0,0,.75)}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>
  <audio id="voice" src="assets/voice.mp3" data-start="{LEAD}" data-duration="{TOTAL - LEAD:.2f}" data-track-index="9" data-volume="1"></audio>
  <audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
{chr(10).join(htmls)}
  <div id="wipe"></div>
  <div id="warm"></div><div id="vig"></div><div id="grain"></div>
  <div id="title" class="clip" data-start="0" data-duration="2.6" data-track-index="6"><div class="t1">Nằm chân ra cửa</div><div class="t2">Vì sao ông bà dặn không nên?</div></div>
  <div id="caps" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="5">{cap_html}</div>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(JS)}
{chr(10).join(cap_js)}
tl.fromTo('#title',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:'power3.out'}},.05);tl.to('#title',{{opacity:0,y:-20,duration:.5}},2.1);
window.__timelines=window.__timelines||{{}};window.__timelines['main']=tl;tl.seek(0);
</script>
</body>
</html>
'''
open(os.path.join(HERE, 'index.html'), 'w').write(doc)
json.dump({'total': TOTAL, 'lead': LEAD, 'plan': [(r, a, d, f.__name__) for r, a, d, f, dy in plan], 'rows': list(zip(RS, RE))}, open(os.path.join(HERE, 'timing.json'), 'w'), ensure_ascii=False)
print('ok', len(plan), 'cảnh', TOTAL, 's', file=sys.stderr)
