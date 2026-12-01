# Bìa tập 4 (1920x1080): python assets/bia/BI4/tao_bia.py
import glob,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'
W,H=1920,1080
src=sorted(glob.glob(R+'assets/tu_lieu/bi4/ung_vien/Trajan_s_Column_-_NMR_-_panel_016*'))[0]
im=Image.open(src).convert('RGB');w,h=im.size
im=im.crop((int(w*.04),int(h*.08),int(w*.97),int(h*.80)))          # chỉ phần phù điêu
bg=Image.new('RGB',(W,H),(14,13,12))
s=1160/im.size[1]*1.0;im=im.resize((int(im.size[0]*s),1160),Image.LANCZOS)
im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(.45)).enhance(1.15)
x0=W-im.size[0]+260;bg.paste(im,(x0,-40))
ov=Image.new('L',(W,H),0);d=ImageDraw.Draw(ov)
for x in range(W):                                   # tối dần sang trái cho chữ đọc rõ
    a=int(255*max(0,min(1,(1560-x)/820)))
    d.line([(x,0),(x,H)],fill=a)
ov=ov.filter(ImageFilter.GaussianBlur(6))
bg=Image.composite(Image.new('RGB',(W,H),(12,11,10)),bg,ov)
bg=Image.eval(bg,lambda v:int(v*.92))
d=ImageDraw.Draw(bg)
F=lambda p,s,v=None:(lambda f:(f.set_variation_by_axes([v]) if v else None,f)[1])(ImageFont.truetype(R+'assets/bia/fonts/'+p,s))
def txt(xy,t,f,fill,st=0):
    if st: d.text(xy,t,font=f,fill=(0,0,0),stroke_width=st+4)
    d.text(xy,t,font=f,fill=fill,stroke_width=0)
txt((90,150),'HỒ SƠ SỐ 04',F('Oswald.ttf',56,500),(236,190,90))
f=F('Oswald.ttf',158,700)
txt((84,300),'QUÂN ĐOÀN IX',f,(238,232,218),0)
txt((84,520),'BIẾN MẤT',f,(238,232,218),0)
w1=d.textlength('BIẾN MẤT ',font=f)
txt((84+w1,520),'Ở ĐÂU?',f,(212,44,40),0)
txt((90,975),'HỒ SƠ BÍ ẨN THẾ GIỚI',F('Oswald.ttf',40,400),(190,176,148))
lg=Image.open(R+'assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130));a=lg.split()[3].point(lambda v:int(v*.8));lg.putalpha(a)
bg.paste(lg,(W-44-130,34),lg)
bg.save(R+'assets/bia/BI4/bia_bi4.jpg',quality=93);print('ok')
