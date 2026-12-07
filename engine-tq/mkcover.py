import sys,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
vid,ss,l1,l2,out=sys.argv[1:6]
F='/home/claude/fact-video/assets/bia/fonts/Oswald.ttf'
subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',ss,'-i',vid,'-frames:v','1','/tmp/c.jpg'],check=True)
im=Image.open('/tmp/c.jpg').convert('RGB').resize((1080,1920));im=ImageEnhance.Brightness(im).enhance(.85)
ov=Image.new('RGBA',(1080,1920),(0,0,0,0));dd=ImageDraw.Draw(ov);dd.rectangle((0,120,1080,620),fill=(0,0,0,150));dd.rectangle((0,1330,1080,1920),fill=(0,0,0,235))
im=Image.alpha_composite(im.convert('RGBA'),ov);d=ImageDraw.Draw(im)
f1=ImageFont.truetype(F,150);f2=ImageFont.truetype(F,120);f3=ImageFont.truetype(F,56)
d.text((540,200),l1,font=f1,fill=(255,255,255),anchor='mt',stroke_width=4,stroke_fill=(0,0,0))
d.text((540,400),l2,font=f2,fill=(255,200,40),anchor='mt',stroke_width=4,stroke_fill=(0,0,0))
d.text((540,1780),'TAM QUỐC · TRUYỆN HAY SỬ?',font=f3,fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
im.convert('RGB').save(out,quality=92)
