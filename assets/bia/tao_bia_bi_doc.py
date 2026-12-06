# Bìa dọc 1080x1920 cho series Hồ sơ bí ẩn thế giới (cùng bố cục bìa tập 1: số hồ sơ, ảnh nghiêng, tiêu đề).
# python assets/bia/tao_bia_bi_doc.py bi3|bi4|bi5|bi6|bi7  ->  assets/bia/BI3/bia_bi3.jpg ...
import sys,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageOps,ImageFilter
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))+'/'
W,H=1080,1920
CFG=dict(
 bi3=dict(so='HỒ SƠ SỐ 03',src='assets/tu_lieu/bi3/ung_vien/Map_of_Virginia__Theodorus*',cen=(.42,.62),
          lines=[('HƠN 100 NGƯỜI',0),('CHỈ ĐỂ LẠI',0),('MỘT CHỮ',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 3'),
 bi4=dict(so='HỒ SƠ SỐ 04',src='assets/tu_lieu/bi4/ung_vien/Trajan_s_Column_-_NMR_-_panel_016*',cen=(.62,.45),
          lines=[('QUÂN ĐOÀN IX',0),('BIẾN MẤT',0),('Ở ĐÂU?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 4'),
 bi5=dict(so='HỒ SƠ SỐ 05',src='assets/tu_lieu/bi5/ung_vien/tablet_crop.jpg',cen=(.5,.45),
          lines=[('ALEXANDER ĐẠI ĐẾ',0),('CHẾT VÌ',0),('BỆNH HAY ĐỘC?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 5'),
 bi6=dict(so='HỒ SƠ SỐ 06',src='assets/tu_lieu/bi6/ung_vien/Hubert_Robert_-_The_Fire_of_Rome*',cen=(.45,.55),
          lines=[('NERO CÓ ĐỐT',0),('ROME NĂM 64',0),('HAY KHÔNG?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 6'),
 bi7=dict(so='HỒ SƠ SỐ 07',src='assets/tu_lieu/bi7/ung_vien/Bustling_Nanjing*',cen=(.5,.5),
          lines=[('KIẾN VĂN ĐẾ',0),('ĐI ĐÂU SAU',0),('NĂM 1402?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 7'),
 bi8=dict(so='HỒ SƠ SỐ 08',src='assets/tu_lieu/bi8/ung_vien/khung_thuymac_bia.jpg',cen=(.5,.5),
          lines=[('50.000 LÍNH',0),('BIẾN MẤT',0),('GIỮA SA MẠC?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 8'),
 bi9=dict(so='HỒ SƠ SỐ 09',src='assets/tu_lieu/bi9/ung_vien/khung_thuymac_bia.jpg',cen=(.5,.5),
          lines=[('MỘ THÀNH CÁT',0),('TƯ HÃN',0),('Ở ĐÂU?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 9'),
 bi10=dict(so='HỒ SƠ SỐ 10',src='assets/tu_lieu/bi10/ung_vien/khung_thuymac_bia.jpg',cen=(.5,.5),
          lines=[('HOÀNG TỬ DMITRY',0),('CHẾT LÀ TAI NẠN',0),('HAY ÁN MẠNG?',1)],tap='HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 10'))
k=sys.argv[1];c=CFG[k]
F=lambda s,v:(lambda f:(f.set_variation_by_axes([v]),f)[1])(ImageFont.truetype(R+'assets/bia/fonts/Oswald.ttf',s,))
bg=Image.new('RGB',(W,H),(16,17,17));d=ImageDraw.Draw(bg)
def ctr(y,t,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
ctr(270,c['so'],F(80,500),(236,190,90))
im=Image.open(sorted(glob.glob(R+c['src']))[0]).convert('RGB')
im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(.6)).enhance(1.1)
pw,ph=700,640;im=ImageOps.fit(im,(pw,ph),Image.LANCZOS,centering=c['cen'])
card=Image.new('RGB',(pw+36,ph+36),(224,212,186));card.paste(im,(18,18))
card=card.convert('RGBA').rotate(2.2,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',card.size,(0,0,0,0));sh.paste((0,0,0,170),(0,0),card.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(16))
x=(W-card.size[0])//2;y=400
bg.paste(sh,(x+10,y+16),sh);bg.paste(card,(x,y),card)
f=F(124,700);yy=1150
for t,red in c['lines']:
    ctr(yy,t,f,(212,44,40) if red else (240,236,224));yy+=150
ctr(1700,c['tap'],F(44,400),(190,176,148))
lg=Image.open(R+'assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130));a=lg.split()[3].point(lambda v:int(v*.8));lg.putalpha(a);bg.paste(lg,(W-44-130,150),lg)
out=R+f'assets/bia/{k.upper()}/bia_{k}.jpg'
if os.path.exists(out) and Image.open(out).size==(1920,1080): os.replace(out,out.replace('.jpg','_ngang.jpg'))
bg.save(out,quality=93);print(out)
