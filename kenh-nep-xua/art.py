from playwright.sync_api import sync_playwright
BG="background:radial-gradient(ellipse at 50% 40%,#8a2a1e 0%,#5a1812 60%,#3a0e0a 100%);"
def house(cx,gy,s,col="#2a0c08"):
    return f'''<g transform="translate({cx},{gy}) scale({s})"><path d="M-260 -150 L-170 -250 L170 -250 L260 -150 Z" fill="{col}"/><path d="M-290 -150 Q-260 -150 -240 -175 L240 -175 Q260 -150 290 -150 L290 -134 L-290 -134 Z" fill="{col}"/><rect x="-230" y="-134" width="460" height="134" fill="{col}"/><g fill="#f2b84a" opacity=".92"><rect x="-190" y="-110" width="80" height="110" rx="3"/><rect x="-40" y="-110" width="80" height="110" rx="3"/><rect x="110" y="-110" width="80" height="110" rx="3"/></g></g>'''
def lantern(x,y,s):
    return f'<g transform="translate({x},{y}) scale({s})"><line x1="0" y1="-60" x2="0" y2="-34" stroke="#f2b84a" stroke-width="3"/><ellipse cx="0" cy="0" rx="30" ry="36" fill="#d8301f"/><rect x="-14" y="-38" width="28" height="7" fill="#f2b84a"/><rect x="-14" y="31" width="28" height="7" fill="#f2b84a"/><line x1="0" y1="38" x2="0" y2="64" stroke="#f2b84a" stroke-width="3"/></g>'
def mai(x,y,s):
    d=''.join(f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="#f4c430"/>' for ox,oy,r in [(0,-150,9),(-40,-120,8),(45,-175,9),(-20,-200,8),(70,-120,7),(-70,-170,8),(25,-100,7),(-55,-95,7),(90,-200,8)])
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 Q-12 -70 6 -130 M0 -70 L-46 -130 M6 -130 L46 -190 M6 -130 L-26 -205 M-4 -95 L60 -120" stroke="#2a0c08" stroke-width="8" fill="none" stroke-linecap="round"/>{d}</g>'
def person(x,gy,s,body,long=True,hat=None):
    h=''
    if hat=='nonla':h='<path d="M-30 -158 L30 -158 L0 -190 Z" fill="#f2d48a"/>'
    if hat=='khan':h='<ellipse cx="0" cy="-168" rx="17" ry="11" fill="#1a1010"/>'
    if hat=='toc':h='<circle cx="0" cy="-168" rx="1" r="16" fill="#1a1010"/>'
    leg=f'<path d="M-20 -95 L-30 0 L30 0 L20 -95Z" fill="{body}"/>' if long else f'<rect x="-14" y="-70" width="11" height="70" fill="#2a2030"/><rect x="3" y="-70" width="11" height="70" fill="#2a2030"/>'
    return f'<g transform="translate({x},{gy}) scale({s})">{leg}<path d="M-24 -140 L24 -140 L20 -60 L-20 -60Z" fill="{body}"/><circle cx="0" cy="-158" r="16" fill="#e8c09a"/>{h}</g>'
av=f'''<html><body style="margin:0"><div style="width:1080px;height:1080px;{BG}position:relative;overflow:hidden">
<svg width="1080" height="1080" viewBox="0 0 1080 1080" style="position:absolute;inset:0">
<circle cx="540" cy="540" r="470" fill="none" stroke="#f2b84a" stroke-width="6" opacity=".55"/>
{lantern(250,200,1.4)}{lantern(830,200,1.4)}
{house(540,610,1.5)}
{mai(170,640,1.3)}
{person(760,640,1.1,"#c23a2c")}
</svg>
<div style="position:absolute;left:0;right:0;top:690px;text-align:center;font:900 160px 'Noto Serif',serif;color:#fff3d6;letter-spacing:6px;text-shadow:0 6px 0 #2a0c08">NẾP XƯA</div>
</div></body></html>'''
open('avatar.html','w').write(av)
cv=f'''<html><body style="margin:0"><div style="width:1640px;height:624px;{BG}position:relative;overflow:hidden">
<svg width="1640" height="624" viewBox="0 0 1640 624" style="position:absolute;inset:0">
{house(260,624,.8)}{house(1380,624,.8)}
{mai(60,624,1.1)}{mai(1590,624,1.1)}
{lantern(520,70,1.1)}{lantern(1120,70,1.1)}
{person(560,612,.75,"#2f3a5a",True,'khan')}{person(630,612,.65,"#c23a2c",True)}{person(1010,612,.7,"#d8a030",True)}{person(1075,612,.55,"#5a7a9a",False,'toc')}
</svg>
<div style="position:absolute;left:0;right:0;top:80px;text-align:center;font:900 190px 'Noto Serif',serif;color:#fff3d6;letter-spacing:10px;text-shadow:0 8px 0 #2a0c08">NẾP XƯA</div>
<div style="position:absolute;left:0;right:0;top:320px;text-align:center;font:600 40px 'Noto Serif',serif;color:#f2b84a;letter-spacing:3px">Phong tục · Tín ngưỡng · Phong thủy · Tuổi mệnh</div>
<div style="position:absolute;left:0;right:0;top:385px;text-align:center;font:500 30px 'Noto Sans',sans-serif;color:#f0dcc0">Kể nguồn gốc nếp xưa của người Việt, có nguồn, không phán vận hạn</div>
</div></body></html>'''
open('cover.html','w').write(cv)
with sync_playwright() as p:
    b=p.chromium.launch();
    for n,w,h in [('avatar',1080,1080),('cover',1640,624)]:
        pg=b.new_page(viewport={'width':w,'height':h});pg.goto(f'file:///tmp/nx/{n}.html');pg.wait_for_timeout(400);pg.screenshot(path=f'{n}.png');pg.close()
