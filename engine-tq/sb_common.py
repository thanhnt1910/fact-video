import json
def S(bg,pre=None,f=None,post=None,vg=None,use=None):
    d={'bg':bg}
    if pre:d['pre']=pre
    if f:d['f']=f
    if post:d['post']=post
    if vg is not None:d['vg']=vg
    if use:d['use']=use
    return d
def P(c,x,y=1200,s=3.8,e='neutral',**o):return [c,x,y,s,e,o]
def C(c,e='neutral',**o):return [c,360,1340,6.2,e,o]   # cận mặt
def T(txt,x=360,y=300,size=70,col='#fff'):return ['text',txt,x,y,size,col]
def save(k,L):json.dump(L,open(f'/home/claude/ink/specs/e{k}.json','w'),ensure_ascii=False)
