from sb_common import *
def S(bg,o=None,f=None,post=None,c=None):
    d={'pt':1,'bg':bg}
    if o:d['o']=o
    if f:d['f']=f
    if post:d['post']=post
    if c:d['c']=c
    return d
def F(c,x,y=388,s=2.1,e='neutral',**op):return [c,x,y,s,e,op]
def T(t,x=360,y=60,size=34,col='#fff'):return ['txt',t,x,y,size,col]
e=[
 [S('room',o=[['lantern',90,80,1],['lantern',630,80,1],['broom',500,330,1,-.3,0]],f=[F('lady',300,388,2.3,'neutral',talk=1)]),
  S('room',o=[['door',620,390,1.1,0],['broom',130,350,1,.25,0]],post=[['q',360,300,230]])],
 [S('room',o=[['broom',130,360,1,.3,0],['calendar',470,170,.95,'BA NGÀY TẾT']],post=[['cross',130,200,1.2]]),
  S('room',o=[['pile',560,386,1.3],['broom',140,340,.9,.3,0]],f=[F('lady',330,388,2.1,'neutral')],post=[T('KHÔNG ĐỔ RÁC',360,50,36,'#ffd060')])],
 [S('red',post=[['q',360,300,260]])],
 [S('room',f=[F('tc',240,388,2.2,'neutral',talk=1,arm=.6)],o=[['lantern',600,80,1]],post=[T('QUAN NIỆM DÂN GIAN',360,56,36,'#8a2420')])],
 [S('room',o=[['door',640,390,1.1,1],['pile',470,386,1],['coins',470,300,640,260,6,15]],f=[F('lady',190,388,2.2,'neutral')],post=[['broom',300,320,1,-.9,.5],T('QUÉT NHÀ = QUÉT TÀI LỘC',360,50,32,'#8a2420')])],
 [S('night',o=[['house',360,370,1.3],['lantern',90,120,1.1],['lantern',630,120,1.1]],post=[T('TRƯỚC GIAO THỪA',360,60,38,'#ffd060')]),
  S('room',c=['#fff0c8','#f4d890'],o=[['glow',360,230,200,'255,210,120',.5],['ingot',360,260,1.5],['coin',240,300,22],['coin',480,300,22]],f=[F('lady',120,388,2.1,'smile'),F('guest',600,388,2.1,'smile',face=-1)])],
 [S('paper',o=[['book',200,205,1.1,'SƯU|THẦN KÝ'],['book',520,205,1.1,'SỰ TÍCH|CÁI CHỔI'],['broom',620,270,.5,.3,0]],post=[T('HAI CHUYỆN KỂ',360,48,36,'#6a2a1c')])],
 [S('paper',o=[['book',360,215,1.6,'SƯU THẦN KÝ']],post=[T('TRUNG QUỐC',360,50,34,'#6a2a1c')]),
  S('lake',f=[F('guest',200,388,2.1,'smile'),F('lady',500,388,2.1,'smile',face=-1)],o=[['glow',500,240,120,'180,210,255',.3]],post=[T('NÀNG HẦU NHƯ NGUYỆT',360,50,30,'#ffe8a0')]),
  S('room',c=['#c8b8a0','#a89880'],f=[F('guest',200,388,2.1,'sad')],o=[['coins',300,250,650,230,7,15]],post=[T('NHÀ SA SÚT',360,50,38,'#f0d0a0')])],
 [S('heaven',o=[['deity',360,370,1.5]],post=[T('NGỌC HOÀNG',360,50,36,'#6a3a10')]),
  S('heaven',o=[['chain',230,300,8]],f=[F('guest',200,388,2.1,'sad'),F('maid',520,388,2.1,'sad',face=-1)],post=[T('PHẠM NHÂN',360,50,36,'#6a3a10')]),
  S('room',o=[['calendar',470,170,.95,'NGHỈ BA NGÀY TẾT'],['broom',150,350,1,.35,0],['zzz',230,200]],post=[])],
 [S('room',f=[F('doc',240,388,2.2,'neutral',talk=1,arm=.6)],o=[['lantern',610,80,1]],post=[T('NHÀ NGHIÊN CỨU VĂN HÓA',360,52,30,'#8a2420')]),
  S('red',o=[['glow',360,200,200,'255,190,110',.4],['shrine',360,330,1.7]],post=[T('THỜ THỔ THẦN',360,50,36,'#ffd060')]),
  S('night',o=[['house',360,370,1.3],['glow',360,250,160,'255,200,120',.3],['zzz',560,160]],post=[T('THẦN THÍCH YÊN TĨNH',360,50,32,'#ffd060')])],
 [S('day',o=[['house',360,360,1.4]],post=[T('KHỞI ĐẦU TRỌN VẸN',360,52,34,'#4a2a10')]),
  S('room',c=['#fff0c8','#f4d890'],o=[['glow',360,220,200,'255,210,120',.5],['ingot',360,250,1.6],['tick',360,120,1.2]])],
 [S('room',o=[['pile',620,386,1.2],['arrow',300,300,540,350,'#d8302a']],f=[F('lady',170,388,2.2,'neutral')],post=[['broom',300,330,1,-.8,.4]]),
  S('room',o=[['pile',560,386,1.3],['calendar',250,170,.9,'ĐỢI ĐẾN MÙNG BA']],f=[F('lady',620,388,2,'smile',face=-1)])],
 [S('teal',o=[['book',150,215,.75,'SƯU|THẦN KÝ'],['deity',360,320,.9],['shrine',580,330,1.1]],post=[T('NHIỀU LỚP GIẢI THÍCH',360,50,34,'#fff')]),
  S('room',o=[['house',360,370,1.0],['lantern',90,90,1]],f=[F('lady',130,388,2,'smile'),F('kid',590,388,1.8,'smile',face=-1)],post=[T('MỖI NHÀ MỘT CÁCH',360,50,34,'#8a2420')])],
 [S('room',f=[F('lady',250,388,2.3,'think')],post=[['broom',420,330,1,-.2,0],['q',560,200,170]]),
  S('room',o=[['rect',0,0,360,405,'#a83a30'],['rect',360,0,360,405,'#2f7f78'],['broom',180,330,1,.3,0],['broom',540,330,1,-.5,.5],['cross',180,120,1.3],['tick',540,120,1.3,'#ffffff']],post=[T('KIÊNG',180,370,40,'#fff'),T('VẪN QUÉT',540,370,40,'#fff')])],
 [S('red',o=[['bubble',200,110,300,66,'Nhà mình kiêng!',26],['bubble',520,200,300,66,'Mình vẫn quét',26],['bubble',250,300,330,66,'Mỗi vùng một khác',26]])],
]
save(101,e)
