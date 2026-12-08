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
abs_sfx=[(t0,'buzz')]
for sc in scenes:
    if sc['scene']=='hsAsk':abs_sfx.append((sc['a']+.1,'scratch'))
    if sc['scene']=='hsDeath':abs_sfx.append((sc['a']+.55*(sc['b']-sc['a'])+.1,'bonk'))
    if sc['scene']=='hsClose':abs_sfx.append((sc['a']+.1,'whoosh'))
# cắt nhỏ theo câu, đổi góc máy
starts=[x[0]-.25 for x in sent]
out=[];ci=0;CAMS=[('wide',1.0,1.05),('L',1.0,1.3),('R',1.0,1.3),('wide',1.08,1.0),('M',1.0,1.28)]
for sc in scenes:
    a0,b0=sc['a'],sc['b'];cuts=[a0]
    for st_ in starts:
        if a0+2.0<st_<b0-2.0 and st_-cuts[-1]>=2.6:cuts.append(st_)
    cuts.append(b0)
    j=0
    while j<len(cuts)-1:
        if cuts[j+1]-cuts[j]>4.6:
            n_=int((cuts[j+1]-cuts[j])/3.6+.5)
            if n_>=2:
                step=(cuts[j+1]-cuts[j])/n_;cuts[j+1:j+1]=[cuts[j]+step*q for q in range(1,n_)]
        j+=1
    for k in range(len(cuts)-1):
        n=dict(sc,a=round(cuts[k],2),b=round(cuts[k+1],2),p=dict(sc['p']))
        n['u0']=round((cuts[k]-a0)/(b0-a0),4);n['u1']=round((cuts[k+1]-a0)/(b0-a0),4)
        kk,z0,z1=CAMS[ci%len(CAMS)];ci+=1
        if sc['scene'] in('hsAsk','hsClose'):kk,z0,z1='wide',1.0,1.05
        if sc['scene'] in('hsScale','hsGloss') and kk in('L','R','M'):kk,z0,z1='M',1.0,1.2
        n['cam']={'k':kk,'z0':z0,'z1':z1}
        out.append(n)
scenes=out
for sc in scenes:
    if sc['a']<t0+2.8 and sc['b']>t0:sc['p']['mkw']=[round(t0,2),0];sc['cam']={'k':'wide','z0':1.0,'z1':1.0}
    for tt,nm in abs_sfx:
        if sc['a']<=tt<sc['b']:sc['p'].setdefault('sfx',[]).append([nm,round(tt-sc['a'],2)])
paras=[{'s':sent[0][0],'e':sent[3][1]},{'s':sent[4][0],'e':sent[7][1]},{'s':sent[8][0],'e':sent[9][1]},{'s':sent[10][0],'e':sent[12][1]},{'s':sent[13][0],'e':sent[15][1]}]
json.dump({'scenes':scenes,'sent':sent,'total':round(T,2),'paras':paras,'lead':LEAD},open('tl_hs1.json','w'),ensure_ascii=False)
print(round(T,2),[(s['scene'],s['a'],s['b']) for s in scenes],t0)
