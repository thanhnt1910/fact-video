import json,re,difflib
S=["Hạng Vũ bị vây ở Cai Hạ.","Đêm ấy Ngu Cơ múa kiếm rồi tự vẫn, để ông khỏi vướng bận mà phá vây.","Cảnh này ai xem phim cũng nhớ.","Nhưng có thật không?","Không có.","Sử ký chỉ chép rằng đêm ấy Hạng Vũ nghe quân Hán hát nhạc Sở bốn phía, uống rượu trong trướng rồi cất tiếng hát bi thương.","Người đẹp họ Ngu hát họa theo, ông rơi nước mắt.","Sử ký không chép bà múa kiếm, cũng không chép bà chết.","Chú giải Sử ký đời Đường của Trương Thủ Tiết có chép thêm bài họa và mộ của Ngu Cơ.","Nhưng đó là lời người đời sau chú thêm, không phải lời Tư Mã Thiên.","Cảnh tự vẫn là của sân khấu.","Năm một nghìn chín trăm hai mươi hai, Mai Lan Phương và Dương Tiểu Lâu diễn vở Bá Vương biệt Cơ.","Ở đó Ngu Cơ múa kiếm rồi tự vẫn, để Hạng Vũ không còn vương vấn mà phá vây.","Vậy cảnh tự vẫn không nằm trong sử.","Bạn thấy thêm cảnh ấy làm chuyện hay hơn, hay xa sự thật hơn?","Bình luận cho mình biết nhé."]
norm=lambda w:re.sub(r'[^\w]','',w.lower())
A=json.load(open('/home/claude/fact-video/assets/asr_tq/mhs1b.json'))
aw=[(norm(w),s,e) for s,e,w in A if norm(w)]
sw=[];sid=[]
for i,s in enumerate(S):
    for w in s.split():
        if norm(w):sw.append(norm(w));sid.append(i)
sm=difflib.SequenceMatcher(None,sw,[x[0] for x in aw],autojunk=False)
first={};last={}
for bl in sm.get_matching_blocks():
    for k in range(bl.size):
        i=sid[bl.a+k];j=bl.b+k;first.setdefault(i,aw[j][1]);last[i]=aw[j][2]
N=len(S);st=[first.get(i) for i in range(N)];en=[last.get(i) for i in range(N)]
print('matched',len(first),N)
for i in range(N):
    if st[i] is None:
        p=max([j for j in range(i) if st[j] is not None],default=None);q=min([j for j in range(i+1,N) if st[j] is not None],default=None)
        a=en[p] if p is not None else 0;b=st[q] if q is not None else a+1
        st[i]=a+(b-a)*.05;en[i]=b-.05
LEAD=0.9
sent=[[round(st[i]+LEAD,2),round(en[i]+LEAD+.05,2),S[i]] for i in range(N)]
for i in range(N-1):  # không chồng nhau
    if sent[i][1]>sent[i+1][0]-.03:sent[i][1]=round(sent[i+1][0]-.03,2)
T=sent[-1][1]+3.0
bounds=[(0,'hsOpera',3),(3,'hsAsk',4),(4,'hsCamp',6),(6,'hsPair',8),(8,'hsGloss',10),(10,'hsStage1',12),(12,'hsDeath',13),(13,'hsClose',14),(14,'hsScale',None)]
scenes=[]
for k,(i0,nm,i1) in enumerate(bounds):
    a=0 if k==0 else sent[i0][0]-.25
    b=T if i1 is None else sent[i1][0]-.25
    scenes.append({'a':round(a,2),'b':round(b,2),'scene':nm,'p':{'nt':1},'label':'','dark':0})
# mốc: dấu ✗ một lần ngay sau câu hỏi
t0=sent[4][0]
for sc in scenes:
    if sc['a']<t0+2.8 and sc['b']>t0:sc['p']['mkw']=[round(t0,2),0]
    if sc['a']<=t0<sc['b']:sc['p']['sfx']=[['buzz',round(t0-sc['a'],2)]]
def addsfx(nm,off,sf):
    for sc in scenes:
        if sc['scene']==nm:sc['p'].setdefault('sfx',[]).append([sf,off])
addsfx('hsAsk',0.1,'scratch');addsfx('hsDeath',round(.55*(scenes[6]['b']-scenes[6]['a'])+.1,2),'bonk');addsfx('hsClose',.1,'whoosh')
paras=[{'s':sent[0][0],'e':sent[3][1]},{'s':sent[4][0],'e':sent[7][1]},{'s':sent[8][0],'e':sent[9][1]},{'s':sent[10][0],'e':sent[12][1]},{'s':sent[13][0],'e':sent[15][1]}]
json.dump({'scenes':scenes,'sent':sent,'total':round(T,2),'paras':paras,'lead':LEAD},open('tl_hs1.json','w'),ensure_ascii=False)
print(round(T,2),[(s['scene'],s['a'],s['b']) for s in scenes],t0)
