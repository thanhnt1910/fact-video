OL='#4a3226'
def defs():
    d='<defs>'
    for k,(a,b) in {'sk':('#fbebd9','#f1d2b4'),'ong':('#8a6040','#6a4228'),'ba':('#946444','#744a30'),'bo':('#4a7a9a','#365e7c'),'be':('#f08a78','#d86e5e'),'ao':('#d9a85a','#c0883c'),'hair':('#3a2f2a','#1c1512'),'white':('#fbf8f2','#ddd6c8'),'floor':('#c89c62','#a87c46'),'wall':('#f0e0c0','#e2cca0')}.items():
        d+=f'<linearGradient id="g_{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    d+='<radialGradient id="g_face" cx="45%" cy="38%" r="70%"><stop offset="0" stop-color="#fff3e4"/><stop offset="1" stop-color="#f0cfae"/></radialGradient></defs>'
    return d
def eye(x,y,mood,flip=1):
    if mood=='happy_closed':
        return f'<path d="M{x-17} {y+3} Q{x} {y-14} {x+17} {y+3}" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    r=1.0 if mood!='wide' else 1.3
    o=f'<ellipse cx="{x}" cy="{y}" rx="{15*r}" ry="{18*r}" fill="#fff" stroke="{OL}" stroke-width="3.5"/>'
    o+=f'<ellipse cx="{x+2*flip}" cy="{y+2}" rx="{10*r}" ry="{13*r}" fill="#3a2418"/><ellipse cx="{x+2*flip}" cy="{y+3}" rx="{6*r}" ry="{8*r}" fill="#120a06"/>'
    o+=f'<circle cx="{x-3}" cy="{y-5}" r="4.5" fill="#fff"/><circle cx="{x+6}" cy="{y+7}" r="2.2" fill="#fff" opacity=".9"/>'
    if mood=='tired': o+=f'<path d="M{x-17} {y-6} Q{x} {y-12} {x+17} {y-6} L{x+17} {y-18} L{x-17} {y-18}Z" fill="url(#g_face)" stroke="{OL}" stroke-width="3"/>'
    return o
def face(x,y,kind):
    o=''
    if kind=='worry':
        o+=eye(x-36,y,'tired')+eye(x+36,y,'tired')
        o+=f'<path d="M{x-58} {y-26} Q{x-38} {y-40} {x-14} {y-34} M{x+58} {y-26} Q{x+38} {y-40} {x+14} {y-34}" stroke="#bdb8ae" stroke-width="8" fill="none" stroke-linecap="round" transform="rotate(0)"/>'
        o+=f'<path d="M{x-14} {y+46} Q{x} {y+38} {x+14} {y+46}" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        o+=f'<path d="M{x-60} {y+8} q8 6 16 4 M{x+60} {y+8} q-8 6 -16 4" stroke="#c9a888" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if kind=='smile':
        o+=eye(x-36,y,'happy_closed')+eye(x+36,y,'happy_closed')
        o+=f'<path d="M{x-56} {y-24} Q{x-38} {y-36} {x-16} {y-28} M{x+56} {y-24} Q{x+38} {y-36} {x+16} {y-28}" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        o+=f'<path d="M{x-22} {y+30} Q{x} {y+62} {x+22} {y+30}Z" fill="#d4584e" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/><path d="M{x-12} {y+42} Q{x} {y+52} {x+12} {y+42}" fill="#f08a80"/>'
    if kind=='surprise':
        o+=eye(x-36,y-2,'wide')+eye(x+36,y-2,'wide')
        o+=f'<path d="M{x-56} {y-40} Q{x-38} {y-56} {x-16} {y-44} M{x+56} {y-40} Q{x+38} {y-56} {x+16} {y-44}" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        o+=f'<ellipse cx="{x}" cy="{y+44}" rx="11" ry="15" fill="#8a2a22" stroke="{OL}" stroke-width="4"/><ellipse cx="{x}" cy="{y+50}" rx="6" ry="6" fill="#d4584e"/>'
    if kind=='happy':
        o+=eye(x-34,y,'n')+eye(x+34,y,'n')
        o+=f'<path d="M{x-52} {y-26} Q{x-36} {y-36} {x-16} {y-28} M{x+52} {y-26} Q{x+36} {y-36} {x+16} {y-28}" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        o+=f'<path d="M{x-16} {y+34} Q{x} {y+54} {x+16} {y+34}Z" fill="#d4584e" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
    o+=f'<path d="M{x-4} {y+16} Q{x} {y+22} {x+4} {y+16}" stroke="#c99a7a" stroke-width="3" fill="none" stroke-linecap="round"/>'
    o+=f'<ellipse cx="{x-62}" cy="{y+28}" rx="20" ry="12" fill="#f58f84" opacity=".5"/><ellipse cx="{x+62}" cy="{y+28}" rx="20" ry="12" fill="#f58f84" opacity=".5"/>'
    return o
def head(cx,hy,hair_back,hair_front,kind,beard=''):
    o=hair_back
    for s in (-1,1): o+=f'<ellipse cx="{cx+s*100}" cy="{hy+10}" rx="14" ry="20" fill="url(#g_face)" stroke="{OL}" stroke-width="4"/><path d="M{cx+s*100} {hy+2} q{s*4} 8 0 16" stroke="#d9a888" stroke-width="3" fill="none"/>'
    o+=f'<ellipse cx="{cx}" cy="{hy}" rx="104" ry="96" fill="url(#g_face)" stroke="{OL}" stroke-width="4.5"/>'
    o+=beard+hair_front+face(cx,hy+10,kind)
    return o
def limbs(cx,base,cloth,pants,sleeve_w=34,sandal='#3a2a22'):
    o=f'<ellipse cx="{cx}" cy="{base+4}" rx="96" ry="14" fill="#3a2410" opacity=".22"/>'
    for dx in (-30,30):
        o+=f'<rect x="{cx+dx-17}" y="{base-110}" width="34" height="96" rx="12" fill="{pants}" stroke="{OL}" stroke-width="4"/>'
        o+=f'<path d="M{cx+dx-24} {base-12} Q{cx+dx} {base-30} {cx+dx+26} {base-12} L{cx+dx+28} {base+2} L{cx+dx-26} {base+2}Z" fill="{sandal}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
    return o
def arms(cx,base,cloth,cuff):
    o=''
    for s in (-1,1):
        o+=f'<path d="M{cx+s*60} {base-248} Q{cx+s*96} {base-200} {cx+s*90} {base-128} L{cx+s*58} {base-128} Q{cx+s*62} {base-200} {cx+s*50} {base-236}Z" fill="{cloth}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
        o+=f'<rect x="{cx+s*74-17}" y="{base-136}" width="34" height="14" rx="6" fill="{cuff}" stroke="{OL}" stroke-width="3.5"/>'
        o+=f'<ellipse cx="{cx+s*74}" cy="{base-108}" rx="17" ry="19" fill="url(#g_face)" stroke="{OL}" stroke-width="4"/><path d="M{cx+s*74-6} {base-104} q-2 8 4 12" stroke="#d9a888" stroke-width="2.5" fill="none"/>'
    return o
def body(cx,base,fill,accent=''):
    o=f'<rect x="{cx-18}" y="{base-282}" width="36" height="34" fill="#f1d2b4" stroke="{OL}" stroke-width="4"/>'
    o+=f'<path d="M{cx-66} {base-250} Q{cx-80} {base-150} {cx-66} {base-84} Q{cx} {base-68} {cx+66} {base-84} Q{cx+80} {base-150} {cx+66} {base-250} Q{cx} {base-272} {cx-66} {base-250}Z" fill="{fill}" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
    o+=accent
    return o
def P(cx,base,kind,fill,cuff,pants,hb,hf,accent='',beard='',sc=1.0,sandal='#3a2a22'):
    hy=base-376
    return (f'<g transform="translate({cx},{base}) scale({sc}) translate({-cx},{-base})">'+limbs(cx,base,fill,pants,sandal=sandal)+body(cx,base,fill,accent)+arms(cx,base,fill,cuff)+head(cx,hy,hb(cx,hy),hf(cx,hy),kind,beard)+'</g>')
def H(*a): return ''.join(a)
# ông: tóc bạc, râu, khăn xếp đen
def ong_b(x,y): return ''
def ong_f(x,y):
    return (f'<path d="M{x-96} {y-30} Q{x-98} {y-112} {x} {y-116} Q{x+98} {y-112} {x+96} {y-30} Q{x+80} {y-62} {x} {y-66} Q{x-80} {y-62} {x-96} {y-30}Z" fill="#2a2420" stroke="{OL}" stroke-width="4.5"/>'
            f'<path d="M{x-80} {y-76} Q{x} {y-100} {x+80} {y-76} M{x-70} {y-92} Q{x} {y-112} {x+70} {y-92}" stroke="#4a403a" stroke-width="3.5" fill="none"/>'
            f'<path d="M{x-96} {y-30} Q{x-104} {y+10} {x-92} {y+26} M{x+96} {y-30} Q{x+104} {y+10} {x+92} {y+26}" stroke="#e8e2d8" stroke-width="12" fill="none" stroke-linecap="round"/>')
ong_beard=lambda x,y:(f'<path d="M{x-54} {y+56} Q{x-30} {y+70} {x} {y+66} Q{x+30} {y+70} {x+54} {y+56} Q{x+40} {y+130} {x} {y+150} Q{x-40} {y+130} {x-54} {y+56}Z" fill="url(#g_white)" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                      f'<path d="M{x-16} {y+84} Q{x} {y+96} {x+16} {y+84} M{x-8} {y+108} Q{x} {y+116} {x+8} {y+108}" stroke="#c8c0b0" stroke-width="3" fill="none"/>')
# bà: khăn mỏ quạ
def ba_b(x,y): return f'<ellipse cx="{x}" cy="{y-8}" rx="108" ry="102" fill="url(#g_hair)" stroke="{OL}" stroke-width="4.5"/>'
def ba_f(x,y):
    return (f'<path d="M{x-100} {y-20} Q{x-104} {y-104} {x} {y-110} Q{x+104} {y-104} {x+100} {y-20} Q{x+84} {y-62} {x} {y-68} Q{x-84} {y-62} {x-100} {y-20}Z" fill="url(#g_hair)" stroke="{OL}" stroke-width="4.5"/>'
            f'<path d="M{x-116} {y-48} Q{x-60} {y-128} {x+112} {y-62} L{x+176} {y-36} L{x+120} {y-14} Q{x+90} {y-70} {x} {y-72} Q{x-80} {y-66} {x-100} {y-20}Z" fill="#4a2a1e" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M{x+112} {y-62} L{x+176} {y-36} L{x+120} {y-14}" fill="#5a3426" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>')
# bố: tóc đen
def bo_b(x,y): return ''
def bo_f(x,y):
    return (f'<path d="M{x-100} {y-8} Q{x-112} {y-116} {x} {y-114} Q{x+112} {y-116} {x+100} {y-8} Q{x+90} {y-64} {x+30} {y-76} Q{x-34} {y-70} {x-100} {y-8}Z" fill="url(#g_hair)" stroke="{OL}" stroke-width="4.5"/>'
            f'<path d="M{x-60} {y-90} Q{x-10} {y-108} {x+40} {y-92}" stroke="#6a5a50" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>')
# bé: hai búi tóc trái đào
def be_b(x,y):
    return ''.join(f'<circle cx="{x+s*84}" cy="{y-92}" r="34" fill="url(#g_hair)" stroke="{OL}" stroke-width="4.5"/><circle cx="{x+s*84}" cy="{y-92}" r="11" fill="#e0453a" stroke="{OL}" stroke-width="3"/><path d="M{x+s*70} {y-110} q{s*8} -8 {s*18} 0" stroke="#6a5a50" stroke-width="4" fill="none" stroke-linecap="round"/>' for s in (-1,1))
def be_f(x,y):
    return (f'<path d="M{x-100} {y-6} Q{x-108} {y-112} {x} {y-110} Q{x+108} {y-112} {x+100} {y-6} Q{x+80} {y-56} {x+4} {y-62} Q{x-80} {y-56} {x-100} {y-6}Z" fill="url(#g_hair)" stroke="{OL}" stroke-width="4.5"/>'
            f'<path d="M{x-64} {y-88} Q{x-10} {y-104} {x+44} {y-90}" stroke="#6a5a50" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>')
B=700
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="840" viewBox="0 0 1400 840">{defs()}<rect width="1400" height="840" fill="url(#g_wall)"/><rect y="{B-40}" width="1400" height="200" fill="url(#g_floor)"/><rect y="{B-44}" width="1400" height="10" fill="#8a6030" opacity=".5"/>'
# ông áo dài the nâu: cài nút lệch
svg+=P(190,B,'worry','url(#g_ong)','#e8dcc0','#e8e2d6',ong_b,ong_f,f'<path d="M{190-30} {B-262} Q{190+10} {B-200} {190+46} {B-90}" stroke="{OL}" stroke-width="3.5" fill="none"/>'+''.join(f'<circle cx="{190+(i*14)-26+i*0}" cy="{B-238+i*34}" r="5" fill="#e8c860" stroke="{OL}" stroke-width="2.5"/>' for i in range(4)),ong_beard(190,B-376))
# bà áo bà ba nâu + yếm đỏ
svg+=P(520,B,'smile','url(#g_ba)','#a8794e','#2a2420',ba_b,ba_f,f'<path d="M{520-44} {B-262} Q{520} {B-214} {520+44} {B-262} L{520+34} {B-120} Q{520} {B-98} {520-34} {B-120}Z" fill="#c8503a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/><path d="M{520-26} {B-176} h52" stroke="#f2c864" stroke-width="4"/>',sandal='#2a2420')
# bố áo bà ba xanh
svg+=P(850,B,'surprise','url(#g_bo)','#a0c0d8','#2a2a38',bo_b,bo_f,f'<path d="M{850} {B-262} L{850} {B-90}" stroke="#264a64" stroke-width="3.5"/>'+''.join(f'<circle cx="{850+9}" cy="{B-232+i*38}" r="5" fill="#f0e8d0" stroke="{OL}" stroke-width="2.5"/>' for i in range(4)))
# bé gái
svg+=P(1180,B,'happy','url(#g_be)','#fbe0d6','#6a5a60',be_b,be_f,f'<path d="M{1180-40} {B-246} Q{1180} {B-216} {1180+40} {B-246}" stroke="#fbe0d6" stroke-width="10" fill="none" stroke-linecap="round"/>',sc=.78)
svg+='</svg>'
open('sheet2.svg','w').write(svg)
