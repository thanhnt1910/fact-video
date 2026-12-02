# Bìa tập 3 (1920x1080): python assets/bia/BI3/tao_bia.py
import glob,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'
W,H=1920,1080
src=sorted(glob.glob(R+'assets/tu_lieu/bi3/ung_vien/Map_of_Virginia__Theodorus*'))[0]
im=Image.open(src).convert('RGB');w,h=im.size
bg=Image.new('RGB',(W,H),(14,13,12))
s=max(1100/im.size[0],1200/im.size[1]);im=im.resize((int(im.size[0]*s),int(im.size[1]*s)),Image.LANCZOS)
im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(.5)).enhance(1.15)
bg.paste(im,(W-im.size[0]+120,-60))
ov=Image.new('L',(W,H),0);d=ImageDraw.Draw(ov)
for x in range(W): d.line([(x,0),(x,H)],fill=int(255*max(0,min(1,(1380-x)/760))))
ov=ov.filter(ImageFilter.GaussianBlur(6));bg=Image.composite(Image.new('RGB',(W,H),(12,11,10)),bg,ov)
bg=Image.eval(bg,lambda v:int(v*.92));d=ImageDraw.Draw(bg)
F=lambda p,s,v=None:(lambda f:(f.set_variation_by_axes([v]) if v else None,f)[1])(ImageFont.truetype(R+'assets/bia/fonts/'+p,s))
def txt(xy,t,f,fill): d.text(xy,t,font=f,fill=(0,0,0),stroke_width=4);d.text(xy,t,font=f,fill=fill)
txt((90,120),'HỒ SƠ SỐ 03',F('Oswald.ttf',56,500),(236,190,90))
f=F('Oswald.ttf',150,700)
txt((84,250),'HƠN 100 NGƯỜI',f,(238,232,218));txt((84,430),'CHỈ ĐỂ LẠI',f,(238,232,218))
txt((84,610),'MỘT CHỮ',f,(212,44,40))
txt((90,975),'HỒ SƠ BÍ ẨN THẾ GIỚI',F('Oswald.ttf',40,400),(190,176,148))
lg=Image.open(R+'assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130));a=lg.split()[3].point(lambda v:int(v*.8));lg.putalpha(a);bg.paste(lg,(W-44-130,34),lg)
bg.save(R+'assets/bia/BI3/bia_bi3.jpg',quality=93);print('ok')
