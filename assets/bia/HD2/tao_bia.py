# Bìa dọc 1080x1920 cho tm29 (Nhà Hồ). Nền c14: tường thành khói bốc, đúng chủ thể "mất nước".
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H=1080,1920
bg=Image.open('assets/anh_2d/HD1B_kg/c01.jpg').convert('RGB')
s=H/bg.height;bg=bg.resize((int(bg.width*s),H),Image.LANCZOS);x=(bg.width-W)//2;bg=bg.crop((x,0,x+W,H))
a=np.array(bg).astype(np.float32)
g=np.linspace(0,1,H)[:,None,None]
top=np.clip(1-g/0.5,0,1)**1.3*0.72   # tối phần trên cho chữ
bot=np.clip((g-0.82)/0.18,0,1)*0.55
a=a*(1-top)*(1-bot)
im=Image.fromarray(a.astype(np.uint8)).convert('RGBA')
FD='assets/bia/fonts/Oswald.ttf'
def F(sz):
    f=ImageFont.truetype(FD,sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
d=ImageDraw.Draw(im)
def line(txt,y,sz,fill,stroke=10):
    f=F(sz);w=d.textlength(txt,font=f);x=(W-w)/2
    lay=Image.new('RGBA',(W,H),(0,0,0,0));ld=ImageDraw.Draw(lay)
    ld.text((x,y),txt,font=f,fill=(0,0,0,255),stroke_width=stroke,stroke_fill=(0,0,0,255))
    lay=lay.filter(ImageFilter.GaussianBlur(1.2));im.alpha_composite(lay)
    ImageDraw.Draw(im).text((x,y),txt,font=f,fill=fill)
line('BÁC HỒ DẶN',260,100,(255,200,90,255),8)
line('ĐỀN GIẾNG 1954',400,128,(255,255,255,255))
line('CÂU NÓI',590,150,(255,205,70,255))
line('NÀY RA SAO?',790,150,(255,205,70,255))
lg=Image.open('assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130),Image.LANCZOS)
al=lg.getchannel('A').point(lambda v:int(v*.8));lg.putalpha(al)
im.alpha_composite(lg,(W-44-130,34))
im.convert('RGB').save('assets/bia/HD2/bia_hd2.jpg',quality=93)
