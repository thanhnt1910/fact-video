from sb_common import *
Q=lambda:S('paper',post=[T('?',360,820,520,'#b0262a'),T('CÓ THẬT KHÔNG',360,300,64,'#3a2410')])
VER=lambda:S('room',pre=[['slip',150,330,420,300,4]],f=[P('tc',280,1210,3.8,'think',talk=1,arm=.6)])
SK=lambda:S('paper',pre=[['slip',150,300,420,340,6],['redslip',150,300,420,340,9]],post=[T('SỬ KÝ',360,200,80,'#6a1818')])
CM=lambda:S('dark',use='hsComment')
# ---- tập 5 A Phòng: [2,1,1,1,3,2,1,3,1,2,1,2,2,1,1]
e5=[
 [S('dusk',pre=[['ruin',360,1060],['fire',360,1010,2.6],['smoke',360,980,12]],f=[P('hv',140,1200,3.8,'shout',arm=.9)]),
  S('night',pre=[['ruin',200,1070],['fire',200,1020,2],['fire',500,1040,2.4],['smoke',500,1000,10],['glow',360,800,380,'255,120,50',.3]],post=[T('BA THÁNG KHÔNG TẮT',360,300,66,'#f4dc8a')])],
 [S('stage',f=[P('lady',200,1190,3.8,'smile',talk=1,arm=.6),P('doc',520,1190,3.6,'smile',face=-1,arm=.7)],post=[T('BÀI PHÚ',360,330,90,'#f4dc8a')])],
 [Q()],[S('dark',post=[T('KHÔNG CÓ',360,700,110,'#e04040')],f=[P('hv',360,1210,3.8,'think')])],
 [S('paper',pre=[['slip',150,300,420,340,6],['redslip',150,300,420,340,9]],post=[T('SỬ KÝ',360,200,80,'#6a1818')]),
  S('night',pre=[['ruin',360,1060],['fire',270,1010,2],['smoke',270,980,10]],f=[P('hv',560,1200,3.6,'think',face=-1)],post=[T('CUNG THẤT NHÀ TẦN',360,300,60,'#f4dc8a')]),
  S('dark',pre=[['glow',360,700,320,'255,120,60',.3],['fire',360,1100,2.6]],post=[T('BA THÁNG',360,330,100,'#f4dc8a')])],
 [S('day',pre=[['mound',360,1100,4]],f=[P('han',160,1140,2.4,'neutral'),P('han',560,1130,2.4,'neutral',face=-1)],post=[T('CHƯA XÂY XONG',360,330,72,'#fff')]),
  S('day',pre=[['pillars'],['rect',100,880,80,220,'#8a7a62'],['rect',260,820,80,280,'#8a7a62']],post=[T('A PHÒNG',360,330,92,'#f4dc8a')])],
 [S('day',pre=[['rubble',60,1080,600]],f=[P('doc',330,1190,3.6,'think')],post=[T('KHẢO CỔ',360,320,86,'#fff')])],
 [S('day',pre=[['pit',360,1150,280],['dust',360,1100,8]],f=[P('doc',150,1200,3.6,'neutral'),P('doc',560,1200,3.6,'neutral',face=-1)],post=[T('NĂM 2002',360,300,90,'#fff')]),
  S('campday',pre=[['pit',200,1160,160],['pit',500,1160,160],['tent',360,1000,2.2,'#8a7a6a']],f=[P('doc',360,1210,4.2,'think',arm=.7)],post=[T('HƠN HAI NĂM',360,300,74,'#fff')]),
  S('day',pre=[['rubble',80,1090,560],['rect',60,1070,600,18,'#3a2a1a']],post=[T('KHÔNG CÓ LỚP THAN',360,320,64,'#fff')])],
 [S('dark',pre=[['rect',150,860,420,60,'#4a4a50'],['rect',210,800,300,60,'#5a5a60']],post=[T('KHÔNG NGÓI',360,420,90,'#e8d29a')])],
 [S('dusk',pre=[['gate',360,1030,.9,0],['ruin',360,1110]],post=[T('HÀM DƯƠNG',360,330,84,'#f4dc8a')]),
  S('night',pre=[['ruin',360,1060],['fire',360,1010,2.4],['smoke',360,980,12]],f=[P('hv',140,1200,3.8,'shout',arm=.9)])],
 [S('day',pre=[['mound',360,1090,5]],post=[T('NỀN ĐẤT ĐẮP CAO',360,330,66,'#fff')])],
 [S('room',pre=[['candle',110,860]],f=[P('tc',300,1210,4.2,'think',talk=1,arm=.7)],post=[T('ĐỖ MỤC',360,330,90,'#f4dc8a')]),
  S('hall',pre=[['desk',90,1040,540],['rect',250,1000,220,30,'#ead9a6']],f=[P('tc',360,1210,3.8,'think',arm=.7)],post=[['hsword',100,900,0,0,0]])],
 [S('paper',pre=[['slip',150,300,420,340,6]],post=[T('KHÔNG PHẢI SỬ',360,200,70,'#6a1818')]),
  S('stage',f=[P('hv',360,1190,3.8,'neutral')],post=[T('KHÔNG CÓ TRONG SỬ',360,320,60,'#f4dc8a')])],
 [S('dark',pre=[['glow',360,700,330,'255,200,120',.25]],f=[C('hx','think')])],
 [CM()],
]
save(5,e5)
# ---- tập 6 Hàn Tín: [3,1,2,1,1,3,2,2,1,2,2,2,1,2,1]
e6=[
 [S('day',pre=[['pine',150,1080,1.8]],f=[P('hx',360,1210,4.2,'neutral',arm=.7)],post=[T('HÀN TÍN',360,300,96,'#f4dc8a')]),
  S('campday',pre=[['gate',360,1030,.8,1],['banner',140,1010,1.3,'#2a5a8a'],['banner',590,1010,1.3,'#2a5a8a']],f=[P('hx',360,1210,4.4,'shout',arm=.9)],post=[T('ĐÁNH THẮNG THIÊN HẠ',360,330,60,'#fff')]),
  S('day',pre=[['dust',300,1190,8],['dust',420,1190,8]],f=[P('hx',200,1210,4.2,'neutral',bow=.9),P('guest',520,1210,4,'smile',face=-1)],post=[T('CHUI QUA HÁNG',360,300,74,'#f4dc8a')])],
 [S('dark',pre=[['glow',360,700,320,'255,200,120',.2]],f=[P('hx',360,1210,4,'think')],post=[T('DỰNG ĐỂ TÔ ĐẬM?',360,300,60,'#fff')])],
 [S('dusk',pre=[['hut',200,1100,.9],['fence',380,700,1100]],f=[P('hx',520,1210,3.8,'sad',face=-1)]),
  S('day',pre=[['hut',500,1100,.8]],f=[P('hx',200,1210,4.2,'think',arm=.6)],post=[T('NGHÈO',360,300,110,'#f4dc8a')])],
 [Q()],[VER()],
 [S('day',pre=[['hut',120,1100,.8],['fence',300,720,1100]],f=[P('guest',360,1210,4.4,'shout',talk=1,arm=.9),P('hx',560,1210,3.6,'neutral',face=-1)]),
  S('wall',pre=[['crowd',60,1190,110,6,1.8,'cn_guest',1]],f=[P('guest',360,1220,4.8,'smile',talk=1,arm=.8)],post=[T('NHÀ ĐỒ TỂ HOÀI ÂM',360,300,56,'#f4dc8a')]),
  S('day',f=[P('hx',360,1210,4.2,'neutral')],post=[['sword',420,1000,.3,80,.2,2.5],T('CAO LỚN, ĐEO KIẾM',360,300,60,'#fff')])],
 [S('wall',f=[P('guest',200,1210,4.4,'shout',talk=1,arm=.9),P('hx',520,1210,3.8,'neutral',face=-1)]),
  S('wall',pre=[['rect',200,1000,320,6,'#6a4a2a']],f=[P('guest',360,1210,5,'shout',talk=1,arm=.9)],post=[T('DÁM CHẾT THÌ ĐÂM TA',360,300,56,'#f4dc8a')])],
 [S('wall',f=[C('hx','think')]),
  S('wall',f=[P('guest',200,1210,4.2,'smile',arm=.9),P('hx',520,1210,4,'neutral',bow=.9,face=-1)])],
 [S('wall',pre=[['crowd',60,1180,70,9,1.8,'cn_guest',1]],f=[P('hx',360,1230,3.6,'sad',bow=1.1)],post=[T('HA HA HA',360,300,100,'#fff')])],
 [S('dusk',pre=[['hut',200,1100,1]],f=[P('hx',540,1210,3.9,'sad',face=-1,arm=.5)]),
  S('room',pre=[['desk',80,1040,560],['jar',360,1030,2]],f=[P('lady',200,1210,3.8,'neutral'),P('hx',540,1210,3.8,'sad',face=-1)],post=[T('ĂN NHỜ',360,330,100,'#f4dc8a')])],
 [S('day',pre=[['pine',560,1090,1.8]],f=[P('hx',300,1210,4.2,'think',arm=.6)],post=[T('CHÍ LỚN?',360,300,100,'#f4dc8a')]),
  S('dark',pre=[['glow',360,700,320,'255,200,120',.2]],f=[C('hx','think')])],
 [S('paper',pre=[['slip',150,300,420,340,6],['redslip',150,300,420,340,9]],post=[T('CHỈ CHÉP HÀNH ĐỘNG',360,200,56,'#6a1818')]),
  S('dark',pre=[['glow',360,700,320,'255,200,120',.25]],post=[T('?',360,820,520,'#b0262a')])],
 [S('dark',pre=[['glow',360,700,330,'255,200,120',.25]],f=[C('hx','neutral',bow=.8)])],
 [S('wall',f=[P('guest',200,1210,4.4,'shout',arm=.9),P('hx',520,1210,3.8,'think',face=-1)],post=[['sword',420,1010,-.4,80,.4,2.5]]),
  S('day',f=[P('hx',360,1210,4.4,'think',arm=.6)],post=[T('RÚT KIẾM HAY CÚI?',360,300,60,'#f4dc8a')])],
 [CM()],
]
save(6,e6)
