src=open('art.py').read().split("av=f'''")[0]
exec(src)
def tag(x,y,txt,q=True,rot=-3):
    w=len(txt)*27+60
    return f'''<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2}" y="-36" width="{w}" height="64" rx="6" fill="#fbf1d6" stroke="#6a3a22" stroke-width="3" stroke-dasharray="9 5"/><text x="0" y="10" text-anchor="middle" font-family="Noto Serif" font-weight="700" font-size="40" fill="#3a1a10">{txt}</text>{f'<g transform="translate({w/2+4},-30)"><circle r="26" fill="#d8301f"/><text x="0" y="14" text-anchor="middle" font-size="40" font-weight="900" fill="#fff" font-family="Noto Sans">?</text></g>' if q else ''}</g>'''
def border(y,h):
    s=''
    for i in range(0,1080,60):
        s+=f'<path d="M{i} {y+h} v-{h*.5} h{h*.5} v{h*.3} h-{h*.3} v-{h*.15}" fill="none" stroke="#f2b84a" stroke-width="5"/>'
    return s
def couplet(x,y,h):
    r=f'<rect x="{x-28}" y="{y}" width="56" height="{h}" fill="#b82a1e" stroke="#e8c050" stroke-width="4"/>'
    for i in range(int((h-40)//46)): r+=f'<rect x="{x-12}" y="{y+24+i*46}" width="24" height="6" fill="#e8c050"/><rect x="{x-3}" y="{y+20+i*46}" width="6" height="30" fill="#e8c050"/>'
    return r

import math
CHI=['TÝ','SỬU','DẦN','MÃO','THÌN','TỴ','NGỌ','MÙI','THÂN','DẬU','TUẤT','HỢI']
def wheel(cx,cy,r,hi):
    o=''
    for i in range(12):
        a0=(i-.5)*math.pi/6-math.pi/2;a1=(i+.5)*math.pi/6-math.pi/2
        x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0);x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
        col='#f4c430' if i==hi else ('#d8683c' if i%2 else '#e89a4a')
        o+=f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="{col}" stroke="#4a2410" stroke-width="{9 if i==hi else 5}"/>'
        am=i*math.pi/6-math.pi/2
        o+=f'<text x="{cx+r*.76*math.cos(am):.1f}" y="{cy+r*.76*math.sin(am)+13:.1f}" text-anchor="middle" font-family="Noto Sans" font-weight="900" font-size="38" fill="#3a1208">{CHI[i]}</text>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r*.2}" fill="#fff6dc" stroke="#4a2410" stroke-width="6"/>'
    return o
def cat(x,y,s):
    return f'''<g transform="translate({x},{y}) scale({s})">
<path d="M-34 -34 Q-70 -40 -58 -86" fill="none" stroke="#e8a030" stroke-width="11" stroke-linecap="round"/>
<rect x="-26" y="-16" width="9" height="16" fill="#e8a030"/><rect x="-10" y="-16" width="9" height="16" fill="#e8a030"/><rect x="12" y="-16" width="9" height="16" fill="#e8a030"/><rect x="27" y="-16" width="9" height="16" fill="#e8a030"/>
<ellipse cx="0" cy="-36" rx="40" ry="23" fill="#e8a030"/><circle cx="40" cy="-60" r="21" fill="#e8a030"/>
<path d="M24 -74 L26 -102 L42 -80 Z M44 -80 L58 -102 L60 -70 Z" fill="#e8a030"/>
<g fill="#b86a18"><rect x="-18" y="-58" width="5" height="17"/><rect x="-4" y="-58" width="5" height="17"/><rect x="10" y="-58" width="5" height="17"/></g>
<circle cx="35" cy="-62" r="7" fill="#fff"/><circle cx="50" cy="-62" r="7" fill="#fff"/><circle cx="37" cy="-62" r="3.6" fill="#2a1a10"/><circle cx="52" cy="-62" r="3.6" fill="#2a1a10"/>
<circle cx="60" cy="-54" r="3.4" fill="#e8607a"/><g stroke="#3a2410" stroke-width="2"><line x1="56" y1="-52" x2="80" y2="-57"/><line x1="56" y1="-49" x2="80" y2="-45"/></g></g>'''
def elephant(x,y,s):
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="-50" y="-44" width="22" height="44" fill="#8a8f9a"/><rect x="-22" y="-44" width="22" height="44" fill="#8a8f9a"/><rect x="14" y="-44" width="22" height="44" fill="#8a8f9a"/><rect x="42" y="-44" width="22" height="44" fill="#8a8f9a"/>
<ellipse cx="0" cy="-84" rx="76" ry="48" fill="#8a8f9a"/><circle cx="82" cy="-96" r="34" fill="#8a8f9a"/><ellipse cx="64" cy="-90" rx="20" ry="34" fill="#9a9fa8"/>
<path d="M100 -84 Q122 -40 100 -20 L88 -26 Q102 -44 90 -80 Z" fill="#8a8f9a"/><path d="M96 -74 Q126 -70 128 -90" stroke="#f4ecd8" stroke-width="7" fill="none"/><circle cx="88" cy="-104" r="4" fill="#fff"/><circle cx="89" cy="-104" r="2" fill="#2a1a10"/></g>'''
def fish(x,y,s):
    return f'''<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-50" rx="54" ry="32" fill="#4a8ad0"/><path d="M48 -50 L80 -78 L80 -22 Z" fill="#4a8ad0"/><circle cx="-28" cy="-58" r="8" fill="#fff"/><circle cx="-30" cy="-58" r="4" fill="#102040"/><path d="M-40 -44 A10 10 0 0 0 -30 -36" stroke="#2a5a98" stroke-width="4" fill="none"/></g>'''
def rabbit(x,y,s):
    return f'''<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-30" rx="32" ry="22" fill="#f6f2ee" stroke="#cfc6bc" stroke-width="3"/><circle cx="-32" cy="-32" r="10" fill="#f6f2ee" stroke="#cfc6bc" stroke-width="3"/><circle cx="30" cy="-50" r="16" fill="#f6f2ee" stroke="#cfc6bc" stroke-width="3"/>
<ellipse cx="22" cy="-82" rx="6" ry="22" fill="#f6f2ee" stroke="#cfc6bc" stroke-width="3"/><ellipse cx="22" cy="-82" rx="3" ry="15" fill="#f0a8b4"/><ellipse cx="36" cy="-82" rx="6" ry="22" fill="#f6f2ee" stroke="#cfc6bc" stroke-width="3"/><ellipse cx="36" cy="-82" rx="3" ry="15" fill="#f0a8b4"/>
<circle cx="36" cy="-53" r="3" fill="#2a1a10"/><circle cx="45" cy="-47" r="3" fill="#e8607a"/></g>'''

def gate(x,y,s):
    return f"""<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-150" width="26" height="150" fill="#e8b830" stroke="#8a5a10" stroke-width="5"/><rect x="64" y="-150" width="26" height="150" fill="#e8b830" stroke="#8a5a10" stroke-width="5"/><path d="M-120 -150 L0 -210 L120 -150 Z" fill="#e8b830" stroke="#8a5a10" stroke-width="6"/><text x="0" y="-100" text-anchor="middle" font-family="Noto Serif" font-weight="900" font-size="21" fill="#b82a1e">CỬA TRỜI</text></g>"""
def cloud(x,y,s):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#fff"><circle cx="0" cy="0" r="40"/><circle cx="45" cy="-14" r="48"/><circle cx="95" cy="0" r="40"/><rect x="-10" y="0" width="115" height="40" rx="20"/></g>'
def hearth(x,y):
    fl=''.join(f'<path d="M{x+dx} {y+4} q-26 -44 0 -78 q26 34 0 78z" fill="{c}"/>' for dx,c in [(-90,'#f08a2a'),(0,'#f4a63a'),(90,'#f08a2a')])
    return f"""<rect x="{x-250}" y="{y-120}" width="500" height="150" rx="10" fill="#3a2a22" stroke="#1c120e" stroke-width="6"/>{fl}<ellipse cx="{x}" cy="{y-140}" rx="170" ry="30" fill="#2c2c34"/><rect x="{x-170}" y="{y-140}" width="340" height="60" fill="#3a3a44"/><ellipse cx="{x}" cy="{y-80}" rx="170" ry="30" fill="#4a4a54"/>"""

import math
EL5=[('MỘC','#4aa24e','#1e5a26','#fff'),('HỎA','#e0482c','#7a1a10','#fff'),('THỔ','#c8943c','#6a4414','#fff'),('KIM','#f2e6b8','#a08a3a','#5a4608'),('THỦY','#3a82d0','#173f78','#fff')]
def ring5(cx,cy,R,rr):
    pts=[(cx+R*math.sin(i*math.pi*2/5),cy-R*math.cos(i*math.pi*2/5)) for i in range(5)]
    o=''
    for i in range(5):
        x1,y1=pts[i];x2,y2=pts[(i+1)%5];dx,dy=x2-x1,y2-y1;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
        sx,sy=x1+ux*(rr+10),y1+uy*(rr+10);ex,ey=x2-ux*(rr+14),y2-uy*(rr+14)
        o+=f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#d89a1e" stroke-width="12" stroke-linecap="round"/>'
        o+=f'<path d="M{ex+ux*22:.1f} {ey+uy*22:.1f} L{ex-uy*17-ux*6:.1f} {ey+ux*17-uy*6:.1f} L{ex+uy*17-ux*6:.1f} {ey-ux*17-uy*6:.1f} Z" fill="#d89a1e"/>'
    for (x,y),(t,c1,c2,tc) in zip(pts,EL5):
        o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr}" fill="{c1}" stroke="{c2}" stroke-width="9"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{rr-14}" fill="none" stroke="{c2}" stroke-width="3"/><text x="{x:.1f}" y="{y+17:.1f}" text-anchor="middle" font-family="Noto Sans" font-weight="900" font-size="46" fill="{tc}" stroke="{c2 if tc=="#fff" else "none"}" stroke-width="2" paint-order="stroke">{t}</text>'
    return o
def card(x,y,top,big,w=210,col='#7a1a10'):
    return f'<g transform="translate({x},{y})"><rect x="{-w/2+8}" y="-92" width="{w}" height="214" rx="16" fill="#00000030"/><rect x="{-w/2}" y="-100" width="{w}" height="214" rx="16" fill="#fff6dc" stroke="#7a3a14" stroke-width="7"/><path d="M{-w/2} -62 v-22 a16 16 0 0 1 16 -16 h{w-32} a16 16 0 0 1 16 16 v22 z" fill="#c0382a"/><rect x="{-w/2}" y="-100" width="{w}" height="62" rx="16" fill="#c0382a"/><text x="0" y="-56" text-anchor="middle" font-family="Noto Sans" font-weight="900" font-size="38" fill="#fff">{top}</text><text x="0" y="62" text-anchor="middle" font-family="Noto Sans" font-weight="900" font-size="82" fill="{col}">{big}</text></g>'
html=f"""<html><body style="margin:0"><div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#3d0f0b">
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
<defs><radialGradient id="r" cx="50%" cy="30%" r="80%"><stop offset="0" stop-color="#9a2d20"/><stop offset="1" stop-color="#4a120d"/></radialGradient><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e9c4"/><stop offset="1" stop-color="#ecd49a"/></linearGradient></defs>
<rect width="1080" height="1920" fill="url(#r)"/>
<g opacity=".13" fill="#f2b84a">{''.join(f'<circle cx="{x}" cy="{y}" r="9"/>' for y in range(40,470,60) for x in range(30+((y//60)%2)*30,1080,60))}</g>
{border(20,60)}
{lantern(110,200,1.8)}{lantern(970,200,1.8)}
<rect x="40" y="440" width="1000" height="1140" rx="14" fill="#f6e8c8" stroke="#f2b84a" stroke-width="10"/>
<rect x="60" y="460" width="960" height="1100" fill="url(#sk)"/>
<g opacity=".16" stroke="#7a3a14" stroke-width="3" fill="none">{''.join(f'<line x1="60" y1="{y}" x2="1020" y2="{y}"/>' for y in range(500,1560,52))}</g>
{ring5(540,830,255,92)}
<text x="540" y="860" text-anchor="middle" font-family="Noto Serif" font-weight="900" font-size="230" fill="#d8301f" stroke="#3a1208" stroke-width="12" paint-order="stroke">?</text>
<rect x="60" y="1230" width="960" height="330" fill="#8a5a34"/><g opacity=".5" stroke="#5a3410" stroke-width="3">{''.join(f'<line x1="60" y1="{y}" x2="1020" y2="{y}"/>' for y in range(1262,1560,48))}</g>
{card(250,1360,"NĂM 1984","KIM",230,"#8a6a10")}
{card(830,1360,"NĂM 1981","MỘC",230,"#2e7a30")}

<g fill="#ffe890">{''.join(f'<path d="M{x} {y-14} l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4 z"/>' for x,y in [(150,580),(930,600),(120,1150),(950,1150),(980,980)])}</g>
</svg>
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
{tag(540,1192,"mệnh tính sao?",True,-3)}
<g transform="translate(540,345)"><rect x="-150" y="-34" width="300" height="68" rx="34" fill="#f2b84a" stroke="#2a0c08" stroke-width="5"/><text x="0" y="14" text-anchor="middle" font-family="Noto Serif" font-weight="900" font-size="34" fill="#4a120d">PHONG TỤC · 07</text></g>
</svg>
<svg width="1080" height="60" style="position:absolute;left:0;top:1872px">{border(0,50)}</svg><div style="position:absolute;left:60px;right:60px;top:1590px;height:206px;border-radius:22px;background:#b82a1e;border:8px solid #f2b84a;box-shadow:0 0 0 6px #4a120d inset;display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;text-align:center;font:900 80px/1.08 'Noto Serif',serif;color:#fff3d6;text-shadow:0 5px 0 #2a0c08"><div>Ngũ hành và mệnh</div><div style="color:#ffd84a">TÍNH RA SAO?</div></div>
<div style="position:absolute;right:70px;top:1768px;width:88px;height:88px;border-radius:50%;background:#f2b84a;border:6px solid #4a120d;display:flex;align-items:center;justify-content:center;font:900 40px 'Noto Serif',serif;color:#4a120d">NX</div>
<div style="position:absolute;left:70px;top:1818px;font:700 34px 'Noto Serif',serif;color:#f2b84a;letter-spacing:6px">NẾP XƯA</div>
</div></body></html>"""
open('bia20.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920});pg.goto('file:///tmp/nx/bia20.html');pg.wait_for_timeout(400);pg.screenshot(path='bia20.png')
from PIL import Image
Image.open('bia20.png').convert('RGB').save('bia20.jpg',quality=92);Image.open('bia20.png').resize((540,960)).save('bia20s.png')
