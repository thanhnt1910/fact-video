import json,sys
def P(bg,o=None,hl=None,cam=None,post=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    if post:d["post"]=post
    return d
TX=lambda t,x,y,sz,c="#ffd25a":["txt",t,x,y,sz,c]
A2=lambda k,x,y,s,f=1:["animal2",k,x,y,s,f]
H=lambda k,x,y,s=1.0,lab=None:["head",k,x,y,s,lab] if lab else ["head",k,x,y,s]
W="#ffffff";DK="#7a1a10"
sp=[]
# 0 Cuối năm nhà nào cũng tiễn ông Táo về trời
sp.append([P('bep',[["pot",250,385,1.3],TX("ÔNG TÁO",520,180,60,DK)],hl="CUỐI NĂM"),
 P('heaven',[["gate",360,330,1.7]],hl="TIỄN ÔNG TÁO VỀ TRỜI"),
 P('red',[TX("23 THÁNG CHẠP",360,215,64)])])
# 1 thả cá chép, đốt ngựa giấy, dâng mũ áo hia
sp.append([P('lake',[A2('ca',360,350,2.0)],hl="THẢ CÁ CHÉP"),
 P('sanvuon',[["horse",360,385,1.6,1]],hl="ĐỐT NGỰA GIẤY"),
 P('teal',[TX("MŨ ÁO",200,150,70),TX("VÀ ĐÔI HIA",470,290,70,W)],hl="DÂNG MŨ ÁO, HIA")])
# 2 Cùng tiễn một ông, sao mỗi nơi một kiểu
sp.append([P('paper',[H('ca',150,190,1.6),H('ngua',360,190,1.6),["q",570,190,150]],hl="SAO MỖI NƠI MỘT KIỂU?"),
 P('red',[TX("CÙNG MỘT ÔNG",360,150,76),TX("MỖI NƠI MỘT KIỂU?",360,290,56,W)])])
# 3 Trước hết, ông Táo là ai
sp.append([P('bep',[["pot",360,385,1.5],["q",560,180,120]],hl="ÔNG TÁO LÀ AI?")])
# 4 thần coi bếp núc, không xa lạ
sp.append([P('nhaviet',[["altar",360,385,1.4]],hl="THẦN COI VIỆC BẾP NÚC"),
 P('sang',[["gate",360,330,1.4],["cross",560,200,1.6]],hl="KHÔNG PHẢI THẦN XA LẠ"),
 P('bep',[["pot",230,385,1.2],TX("NGƯỜI NHÀ",520,200,54,DK)],hl="GẦN GŨI NHƯ NGƯỜI NHÀ")])
# 5 hai ông một bà
sp.append([P('paper',[TX("HAI ÔNG",360,120,90,DK),TX("MỘT BÀ",360,260,90)],hl="CHUYỆN KỂ"),
 P('red',[TX("CÓ TÌNH",200,150,70),TX("CÓ NGHĨA",500,280,70,W)],hl="SỐNG CÓ TÌNH CÓ NGHĨA"),
 P('sanvuon',[["gate",360,345,1.3],TX("THẦN BẾP",360,392,52,DK)],hl="ĐƯỢC PHONG THẦN BẾP")])
# 6 ba ông đầu rau
sp.append([P('teal',[TX("BA ÔNG",360,120,90,W),TX("ĐẦU RAU",360,260,90)],hl="BẢN KỂ KHÁC"),
 P('bep',[["pot",360,330,1.7],TX("3 HÒN ĐẤT KÊ NỒI",360,380,40,DK)],hl="BA HÒN ĐẤT KÊ NỒI")])
# 7 hai bản không giống nhau, đều là người nhà
sp.append([P('paper',[TX("HAI BẢN",360,130,84,DK),TX("KHÁC NHAU",360,280,84)],hl="KHÔNG GIỐNG NHAU"),
 P('red',[["tick",360,170,2.2],TX("ĐỀU LÀ NGƯỜI NHÀ",360,330,50,W)],hl="NGƯỜI NHÀ TRONG BẾP")])
# 8 không chỉ cúng mà còn tiễn
sp.append([P('nhaviet',[["altar",250,385,1.2],TX("CÚNG",540,190,80,DK)],hl="KHÔNG CHỈ CÚNG ÔNG"),
 P('cong',[["arrow",150,300,560,300],TX("TIỄN ÔNG",360,150,76)],hl="MÀ CÒN TIỄN ÔNG")])
# 9 Vậy ông đi đâu
sp.append([P('day',[["q",360,200,170]],hl="ÔNG ĐI ĐÂU?")])
# 10 lên trời báo cáo, giao thừa trở lại
sp.append([P('heaven',[["gate",360,330,1.7]],hl="LÊN TRỜI BÁO NGỌC HOÀNG"),
 P('paper',[["timeline",360,215,580,[[.1,"23 THÁNG CHẠP"],[.9,"GIAO THỪA"]]]],hl="BÁO CÁO CHUYỆN TRONG NHÀ"),
 P('night',[["altar",360,395,1.2],TX("TRỞ LẠI",360,90,70)],hl="ĐÊM GIAO THỪA TRỞ LẠI")])
# 11 cuối năm lau bếp dọn nhà
sp.append([P('bep',[["pot",360,385,1.4],TX("LAU BẾP",360,150,76,DK)],hl="CUỐI NĂM LAU BẾP"),
 P('khach2',[TX("DỌN NHÀ",360,372,70,DK)],hl="DỌN NHÀ"),
 P('teal',[TX("NHÌN LẠI",360,130,80),TX("MỘT NĂM",360,270,80,W)],hl="NHÌN LẠI MỘT NĂM")])
# 12 thêm lý do dừng lại sửa soạn đón Tết
sp.append([P('red',[TX("DỪNG LẠI",360,150,84),TX("SỬA SOẠN ĐÓN TẾT",360,290,48,W)],hl="THÊM LÝ DO ĐỂ DỪNG LẠI"),
 P('khach',[["mai",360,390,1.2],["banhchung",180,390,1.2]],hl="SỬA SOẠN ĐÓN TẾT")])
# 13 có lẽ đi ngày 23 kịp về trước giao thừa
sp.append([P('paper',[["lich",360,215,1.5,"23","THÁNG CHẠP"]],hl="CÓ LẼ ĐI NGÀY HAI MƯƠI BA"),
 P('night',[TX("KỊP VỀ",360,130,90),TX("TRƯỚC GIAO THỪA",360,280,54,W)],hl="KỊP VỀ TRƯỚC GIAO THỪA")])
# 14 người đi xa thì cần cách đi
sp.append([P('cong',[["arrow",120,330,600,330],TX("ĐI XA",360,130,90)],hl="NGƯỜI ĐI XA"),
 P('teal',[TX("CẦN",200,215,70,W),TX("CÁCH ĐI",500,215,80)],hl="CẦN CÁCH ĐI")])
# 15 đường lên trời quá xa, con vật có phép
sp.append([P('heaven',[["gate",360,330,1.7],["arrow",360,380,360,220]],hl="ĐƯỜNG LÊN TRỜI QUÁ XA"),
 P('day',[A2('rong',360,370,1.7),["sparkle",360,250,10]],hl="CON VẬT CÓ PHÉP")])
# 16 miền Bắc là cá chép
sp.append([P('lake',[A2('ca',360,350,2.4)],hl="MIỀN BẮC LÀ CÁ CHÉP")])
# 17 vượt Vũ Môn hóa rồng
sp.append([P('teal',[A2('ca',200,380,1.5),["arrow",270,330,450,200]],hl="CÁ CHÉP VƯỢT VŨ MÔN"),
 P('day',[["gate",360,345,1.3]],hl="VŨ MÔN"),
 P('day',[A2('rong',360,360,2.0),["sparkle",360,250,10]],hl="HÓA RỒNG THÌ BAY ĐƯỢC")])
# 18 ao hồ nào cũng có cá chép, quen thuộc, phép lạ
sp.append([P('lake',[A2('ca',170,380,1.2),A2('ca',360,330,1.2,-1),A2('ca',560,380,1.2)],hl="AO HỒ NƠI NÀO CŨNG CÓ"),
 P('red',[TX("QUEN THUỘC",360,150,76),TX("+ PHÉP LẠ",360,290,76,W)],hl="QUEN THUỘC, TRAO PHÉP LẠ"),
 P('paper',[H('ca',360,170,2.3),["sparkle",360,150,10]],hl="CÓ LẼ NGƯỜI XƯA NGHĨ VẬY")])
# 19 miền Trung ngựa giấy, miền Nam mũ áo hia
sp.append([P('sanvuon',[["horse",360,385,1.5,1],TX("MIỀN TRUNG",360,90,52,DK)],hl="NGỰA GIẤY"),
 P('teal',[TX("MIỀN NAM",360,120,70,W),TX("MŨ ÁO VÀ HIA",360,270,58)],hl="MŨ ÁO VÀ HIA GIẤY")])
# 20 mỗi nơi chọn thứ gần đời mình
sp.append([P('paper',[H('ca',150,200,1.5,"BẮC"),H('ngua',360,200,1.5,"TRUNG"),TX("NAM",570,210,56,DK)],hl="MỖI NƠI MỘT CÁCH"),
 P('red',[TX("THỨ GẦN",360,130,80),TX("ĐỜI MÌNH",360,270,80,W)],hl="CHỌN THỨ GẦN ĐỜI MÌNH")])
# 21 Tóm lại
sp.append([P('teal',[TX("TÓM LẠI",360,215,110)])])
# 22 ông Táo là người nhà trong bếp
sp.append([P('bep',[["pot",360,385,1.5],TX("NGƯỜI NHÀ",360,140,76,DK)],hl="NGƯỜI NHÀ TRONG BẾP")])
# 23 đi cuối năm báo cáo rồi về ăn Tết
sp.append([P('sang',[["gate",360,345,1.3]],hl="ĐI CUỐI NĂM ĐỂ BÁO CÁO"),
 P('khach2',[["banhchung",250,385,1.3],["mai",500,390,1.2]],hl="RỒI VỀ ĂN TẾT")])
# 24 cá chép, ngựa, hia chỉ là cách đi
sp.append([P('paper',[H('ca',150,190,1.5),H('ngua',360,190,1.5),TX("HIA",570,200,70,DK)],hl="CÁ CHÉP, NGỰA, HIA"),
 P('red',[TX("CÁCH ĐI",360,130,90),TX("MỖI NƠI MỘT KIỂU",360,280,48,W)],hl="CHỈ LÀ CÁCH ĐI"),
 P('sang',[TX("THEO ĐỜI SỐNG",360,150,60,W),A2('ca',200,380,1.0),["horse",520,390,.9,1]],hl="CHỌN THEO ĐỜI SỐNG CỦA MÌNH")])
# 25 tiễn người thân đi xa hơn là cúng thần
sp.append([P('cong',[["arrow",150,320,560,320],TX("NGƯỜI THÂN",360,140,76)],hl="TIỄN NGƯỜI THÂN ĐI XA"),
 P('nhaviet',[["altar",360,385,1.5]],hl="HƠN LÀ CÚNG MỘT VỊ THẦN"),
 P('teal',[TX("TIỄN",360,215,130)])])
# 26 nhà bạn tiễn ông Táo bằng gì
sp.append([P('paper',[H('ca',150,200,1.6,"CÁ SỐNG"),H('ngua',360,200,1.6,"NGỰA GIẤY"),H('ca',570,200,1.6,"CÁ GIẤY")],hl="NHÀ BẠN TIỄN BẰNG GÌ?"),
 P('red',[TX("BẠN CHỌN",360,130,90),["q",360,290,130]],hl="CÁ SỐNG, CÁ GIẤY, NGỰA GIẤY")])
# 27 bình luận
sp.append([P('khach2',[["zwall",200,300,1.2]],post=[["bubble",430,120,300,70,"Bình luận nhé!",30]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])
T0=[int(x) for x in open('t106_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh (câu,có,cần):',bad); sys.exit(1)
out=[p[:n] for p,n in zip(sp,T0)]
TXT=['paper','red','teal']
fl=[s for g in out for s in g]
for a,b in zip(fl,fl[1:]):
    if a['bg']==b['bg'] and b['bg'] in TXT:
        b['bg']=[x for x in TXT if x!=a['bg']][0]
json.dump(out,open('specs/e106.json','w'),ensure_ascii=False)
print('cảnh',len(fl),'liền kề cùng nền:',sum(1 for a,b in zip(fl,fl[1:]) if a['bg']==b['bg']))
