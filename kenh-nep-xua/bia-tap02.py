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
tiles=''.join(f'<rect x="{x}" y="{y}" width="90" height="90" fill="{"#c5573b" if (x//90+y//90)%2 else "#ecd9b0"}"/><rect x="{x+30}" y="{y+30}" width="30" height="30" fill="rgba(255,255,255,.2)"/>' for y in range(1170,1560,90) for x in range(0,1080,90))
planks=''.join(f'<rect x="{x}" y="470" width="120" height="700" fill="{"#d9b27a" if (x//120)%2 else "#cfa56c"}"/><line x1="{x}" y1="470" x2="{x}" y2="1170" stroke="#9a6a3a" stroke-width="3"/>' for x in range(0,1080,120))
pile=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.2}" ry="{r}" fill="{col}"/>' for cx,cy,r,col in [(830,1330,70,'#7a6a52'),(900,1310,60,'#8a7a62'),(770,1350,50,'#6a5a44'),(860,1270,48,'#9a8a70')])
coin='<g transform="translate(850,1210)"><circle r="46" fill="#f4c430" stroke="#a87818" stroke-width="6"/><rect x="-14" y="-14" width="28" height="28" fill="none" stroke="#a87818" stroke-width="6"/></g><g fill="#ffe890"><circle cx="780" cy="1160" r="6"/><circle cx="930" cy="1180" r="5"/><circle cx="820" cy="1130" r="5"/></g>'
broom='<g transform="translate(330,1420) rotate(14)"><rect x="-6" y="-330" width="12" height="270" fill="#8a5a30"/><path d="M-50 -64 L50 -64 L80 40 L-80 40 Z" fill="#d8b050"/><g stroke="#a87818" stroke-width="3"><line x1="-30" y1="-60" x2="-50" y2="40"/><line x1="0" y1="-60" x2="0" y2="40"/><line x1="30" y1="-60" x2="50" y2="40"/></g></g>'
html=f'''<html><body style="margin:0"><div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#3d0f0b">
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
<defs><radialGradient id="r" cx="50%" cy="30%" r="80%"><stop offset="0" stop-color="#9a2d20"/><stop offset="1" stop-color="#4a120d"/></radialGradient></defs>
<rect width="1080" height="1920" fill="url(#r)"/>
<g opacity=".13" fill="#f2b84a">{''.join(f'<circle cx="{x}" cy="{y}" r="9"/>' for y in range(40,470,60) for x in range(30+((y//60)%2)*30,1080,60))}</g>
{border(20,60)}
{lantern(110,200,1.8)}{lantern(970,200,1.8)}
<rect x="40" y="440" width="1000" height="1140" rx="14" fill="#f6e8c8" stroke="#f2b84a" stroke-width="10"/>
<rect x="60" y="460" width="960" height="1100" fill="#e6c48a"/>
{planks}
<rect x="60" y="460" width="960" height="40" fill="#5a3220"/>
<rect x="400" y="560" width="280" height="300" fill="#9ac8e0" stroke="#6a3a22" stroke-width="12"/>{''.join(f'<line x1="{400+i*70}" y1="560" x2="{400+i*70}" y2="860" stroke="#6a3a22" stroke-width="8"/>' for i in range(1,4))}<line x1="400" y1="710" x2="680" y2="710" stroke="#6a3a22" stroke-width="8"/>
{tiles}
<rect x="60" y="1166" width="960" height="10" fill="#6a3a22"/>
{ptc if False else ''}
{mai(130,1290,1.5)}

{couplet(110,530,300)}{couplet(970,530,300)}<g transform="translate(790,1170)"><rect x="-150" y="-470" width="300" height="470" fill="#7a4a28" stroke="#4a2a14" stroke-width="12"/><rect x="-120" y="-440" width="240" height="440" fill="#bfe4f4"/><rect x="-120" y="-250" width="240" height="250" fill="#8ac070"/><circle cx="60" cy="-340" r="38" fill="#ffe27a"/><path d="M-150 -470 L-260 -20 L-150 -20 Z" fill="#a8683a" stroke="#4a2a14" stroke-width="8"/><circle cx="-190" cy="-230" r="10" fill="#f2c850"/></g><g transform="translate(330,1480)"><path d="M-70 -70 Q-40 -150 0 -70 Q40 -150 70 -70" fill="none" stroke="#8a5a30" stroke-width="8"/><path d="M-90 -70 H90 L70 30 H-70 Z" fill="#e8c070" stroke="#8a5a30" stroke-width="6"/><circle cx="-45" cy="-50" r="30" fill="#f08a1c"/><rect x="-48" y="-88" width="6" height="12" fill="#4a9a3a"/><circle cx="0" cy="-60" r="30" fill="#f08a1c"/><rect x="-3" y="-98" width="6" height="12" fill="#4a9a3a"/><circle cx="45" cy="-50" r="30" fill="#f08a1c"/><rect x="42" y="-88" width="6" height="12" fill="#4a9a3a"/><circle cx="-22" cy="-20" r="30" fill="#f08a1c"/><rect x="-25" y="-58" width="6" height="12" fill="#4a9a3a"/><circle cx="24" cy="-20" r="30" fill="#f08a1c"/><rect x="21" y="-58" width="6" height="12" fill="#4a9a3a"/></g><g transform="translate(560,1400) rotate(-10)"><rect x="-30" y="-48" width="60" height="96" fill="#d8301f" stroke="#f2b84a" stroke-width="4"/><rect x="-30" y="-48" width="60" height="18" fill="#f2b84a"/><circle cy="6" r="14" fill="#f2b84a"/></g><g transform="translate(640,1450) rotate(8)"><rect x="-30" y="-48" width="60" height="96" fill="#d8301f" stroke="#f2b84a" stroke-width="4"/><rect x="-30" y="-48" width="60" height="18" fill="#f2b84a"/><circle cy="6" r="14" fill="#f2b84a"/></g>

<g fill="#ffe890">{''.join(f'<path d="M{x} {y-14} l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4 z"/>' for x,y in [(250,1010),(700,900),(930,1000),(180,1100),(620,1020)])}</g>
</svg>
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
{tag(380,980,"người đến trước",False,-3)}{tag(790,1000,"xông đất?",True,3)}
<g transform="translate(540,345)"><rect x="-150" y="-34" width="300" height="68" rx="34" fill="#f2b84a" stroke="#2a0c08" stroke-width="5"/><text x="0" y="14" text-anchor="middle" font-family="Noto Serif" font-weight="900" font-size="34" fill="#4a120d">PHONG TỤC · 03</text></g>
</svg>
<svg width="1080" height="60" style="position:absolute;left:0;top:1872px">{border(0,50)}</svg><div style="position:absolute;left:60px;right:60px;top:1590px;height:206px;border-radius:22px;background:#b82a1e;border:8px solid #f2b84a;box-shadow:0 0 0 6px #4a120d inset;display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;text-align:center;font:900 90px/1.08 'Noto Serif',serif;color:#fff3d6;text-shadow:0 5px 0 #2a0c08"><div>Vì sao có tục</div><div style="color:#ffd84a">XÔNG ĐẤT?</div></div>
<div style="position:absolute;right:70px;top:1768px;width:88px;height:88px;border-radius:50%;background:#f2b84a;border:6px solid #4a120d;display:flex;align-items:center;justify-content:center;font:900 40px 'Noto Serif',serif;color:#4a120d">NX</div>
<div style="position:absolute;left:70px;top:1818px;font:700 34px 'Noto Serif',serif;color:#f2b84a;letter-spacing:6px">NẾP XƯA</div>
</div></body></html>'''
open('bia02.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920});pg.goto('file:///tmp/nx/bia02.html');pg.wait_for_timeout(400);pg.screenshot(path='bia02.png')
from PIL import Image
Image.open('bia02.png').convert('RGB').save('bia02.jpg',quality=92);Image.open('bia02.png').resize((540,960)).save('bia02s.png')
