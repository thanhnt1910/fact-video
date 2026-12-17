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

<g transform="translate(540,0)"><rect x="-170" y="520" width="340" height="640" rx="10" fill="#8a5a2a" stroke="#4a2a10" stroke-width="8"/><rect x="-148" y="542" width="296" height="596" fill="#c4e2f0"/><path d="M-148 542 L-40 542 L-148 740 Z" fill="rgba(255,255,255,.45)"/><ellipse cx="0" cy="760" rx="62" ry="78" fill="#10162e"/><path d="M-110 1138 L-96 880 Q0 820 96 880 L110 1138 Z" fill="#10162e"/><circle cx="-24" cy="752" r="12" fill="#fff"/><circle cx="26" cy="752" r="12" fill="#fff"/><circle cx="-24" cy="754" r="5" fill="#10162e"/><circle cx="26" cy="754" r="5" fill="#10162e"/><rect x="-120" y="1160" width="26" height="40" fill="#5a3a1a"/><rect x="94" y="1160" width="26" height="40" fill="#5a3a1a"/></g>

{couplet(110,530,300)}{couplet(970,530,300)}
<g transform="translate(900,1170) scale(1.05)"><rect x="-110" y="-20" width="220" height="20" fill="#5a2418"/><rect x="-104" y="-130" width="208" height="112" fill="#8a2a1c"/><rect x="-104" y="-130" width="208" height="8" fill="#e8b84a"/><rect x="-22" y="-250" width="44" height="64" fill="#fff"/><rect x="-24" y="-252" width="48" height="68" fill="none" stroke="#e8b84a" stroke-width="5"/><rect x="-80" y="-170" width="12" height="40" fill="#e8e0d0"/><ellipse cx="-74" cy="-182" rx="7" ry="12" fill="#ffd060"/><rect x="68" y="-170" width="12" height="40" fill="#e8e0d0"/><ellipse cx="74" cy="-182" rx="7" ry="12" fill="#ffd060"/><ellipse cx="0" cy="-140" rx="30" ry="10" fill="#c8a050"/><circle cx="-12" cy="-158" r="11" fill="#e8a020"/><circle cx="10" cy="-160" r="11" fill="#e8a020"/><circle cx="-1" cy="-170" r="10" fill="#4a9a3a"/><circle cx="22" cy="-150" r="9" fill="#d84a3a"/></g>

<g fill="#ffe890">{''.join(f'<path d="M{x} {y-14} l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4 z"/>' for x,y in [(250,1010),(700,900),(930,1000),(180,1100),(620,1020)])}</g>
<g transform="translate(540,830)"><circle r="250" fill="none" stroke="#e02a1a" stroke-width="12"/></g>
</svg>
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
{tag(250,1000,"gương",True,-4)}{tag(820,1450,"giường",True,3)}{tag(830,760,"bếp lửa",True,-2)}
<g transform="translate(540,345)"><rect x="-190" y="-34" width="380" height="68" rx="34" fill="#f2b84a" stroke="#2a0c08" stroke-width="5"/><text x="0" y="14" text-anchor="middle" font-family="Noto Serif" font-weight="900" font-size="34" fill="#4a120d">PHONG THỦY · 02</text></g>
</svg>
<svg width="1080" height="60" style="position:absolute;left:0;top:1872px">{border(0,50)}</svg><div style="position:absolute;left:60px;right:60px;top:1590px;height:206px;border-radius:22px;background:#b82a1e;border:8px solid #f2b84a;box-shadow:0 0 0 6px #4a120d inset;display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;text-align:center;font:900 80px/1.08 'Noto Serif',serif;color:#fff3d6;text-shadow:0 5px 0 #2a0c08"><div>Gương trong nhà</div><div style="color:#ffd84a">SÁU CHỖ KIÊNG</div></div>
<div style="position:absolute;right:70px;top:1768px;width:88px;height:88px;border-radius:50%;background:#f2b84a;border:6px solid #4a120d;display:flex;align-items:center;justify-content:center;font:900 40px 'Noto Serif',serif;color:#4a120d">NX</div>
<div style="position:absolute;left:70px;top:1818px;font:700 34px 'Noto Serif',serif;color:#f2b84a;letter-spacing:6px">NẾP XƯA</div>
</div></body></html>'''
open('bia13.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920});pg.goto('file:///tmp/nx/bia13.html');pg.wait_for_timeout(400);pg.screenshot(path='bia13.png')
from PIL import Image
Image.open('bia13.png').convert('RGB').save('bia13.jpg',quality=92);Image.open('bia13.png').resize((540,960)).save('bia13s.png')
