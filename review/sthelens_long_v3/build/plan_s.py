import json,math,subprocess,os
PRE=0.4; POST=0.4; F=0.2; GAP=0.45
PREX={'HOOK':0.05}
def pre(n): return PREX.get(n,PRE)
S='src/'
SRC={'U':S+'USFS.mp4','KM':S+'KIMA.mp4','KP':S+'KEEPER.mp4','KS':S+'KSPS.mp4','NR':S+'NARA13364.mp4','CF':S+'COLFAX.mp4'}
for k in list(SRC): SRC[k+'c']=SRC[k]
PRECROP={'KM':'crop=iw:ih*0.94:0:ih*0.02'}
MODE={k:'p' for k in SRC}
LAB={}
CLIPS={'HOOK':('KM',177.8,10.2),'JOHN':('U',268.1,45.4),'RADIO':('U',688.5,30.0),'PORCH':('KM',1327.7,23.8),'CARTER':('KM',871.8,13.1),'RANGER':('U',1129.3,10.7)}
ORDER=[('card','open',5.0),('clip','HOOK'),('nar','H1'),('nar','H2'),('nar','H3'),
('card','ch1',5.0),('nar','A1'),('nar','A2'),('nar','A3'),('nar','A4'),('nar','A5'),
('card','ch2',5.0),('nar','B1'),('nar','B2'),('clip','JOHN'),('nar','B3'),('nar','B4'),('nar','B5'),('nar','B6'),('clip','PORCH'),('nar','B7'),
('card','ch3',5.0),('nar','C1'),('nar','C2'),('nar','C3'),('clip','RADIO'),('nar','C4'),('nar','C5'),('nar','C6'),('nar','C7'),
('card','ch4',5.0),('nar','D1'),('nar','D2'),('nar','D3'),('nar','D4'),('clip','CARTER'),('nar','D5'),('nar','D6'),('clip','RANGER'),('nar','D7'),('card','close1',5.0),('card','refs',9.0)]
def narlen(n):
    if not os.path.exists(f'tts/out/{n}.wav'): return 10.0
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'tts/out/{n}.wav']))
def timeline():
    t=0;out=[]
    for it in ORDER:
        k=it[0]
        if k in('card','gfx'): d=it[2]
        elif k=='nar': d=narlen(it[1])+GAP
        else: d=CLIPS[it[1]][2]+pre(it[1])+POST
        d=round(d*30)/30
        out.append(dict(kind=k,name=it[1],t0=t,d=d)); t+=d
    return out,t
SH=json.load(open('sh_plan.json')) if os.path.exists('sh_plan.json') else {}
def pieces(nm,L):
    sh=SH[nm]
    fx=lambda a: a[0]=='G'
    ln=lambda a: a[2] if a[0]=='G' else a[3]
    fixed=sum(ln(a) for a in sh if fx(a))
    mv=[a for a in sh if not fx(a)]; mw=sum(a[3] for a in mv); rest=max(0.0,L-fixed)
    out=[]
    if not mv:
        f=L/fixed
        return [(a,a[2]*f) for a in sh]
    for a in sh:
        al=ln(a) if fx(a) else a[3]*rest/mw
        out.append((a,al))
    tot=sum(d for _,d in out)
    out[-1]=(out[-1][0],out[-1][1]+(L-tot))
    return out
class _All:
    def __contains__(self,k): return True
TOP=_All()
