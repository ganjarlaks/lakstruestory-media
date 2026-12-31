import json,math,subprocess,os
from shots import BL
PRE=0.4; POST=0.4; F=0.2; GAP=0.45
PREX={'HOOK':0.05}
def pre(n): return PREX.get(n,PRE)
CLIPS={'HOOK':25.0,'OATH':19.0,'ARSEN':25.6,'REGRET':14.6,'WAR':29.8}
ORDER=[('card','open',5.0),('clip','HOOK'),('nar','H1'),('nar','H2'),('nar','H3'),
('card','ch1',5.0),('nar','A1'),('nar','A2'),('nar','A3'),('clip','OATH'),('nar','A3b'),('nar','A4'),('nar','A5'),('nar','A6'),('clip','ARSEN'),('nar','A7'),
('card','ch2',5.0),('nar','B1'),('nar','B2'),('nar','B3'),('nar','B4'),('nar','B5'),('nar','B6'),('nar','B7'),('nar','B8'),
('card','ch3',5.0),('nar','C1'),('nar','C2'),('nar','C3'),('clip','REGRET'),('nar','C4'),('nar','C5'),('nar','C6'),('nar','C7'),('clip','WAR'),('nar','C8'),
('card','ch4',5.0),('nar','D1'),('nar','D2'),('nar','D3'),('nar','D4'),('nar','D5'),('nar','D6'),('nar','D7'),('nar','D8'),('nar','D9'),('card','close1',5.0),('card','refs',5.0)]
def narlen(n):
    if not os.path.exists(f'tts/out/{n}.wav'): return 10.0
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'tts/out/{n}.wav']))
def timeline():
    t=0;out=[]
    for it in ORDER:
        k=it[0]
        if k=='card': d=it[2]
        elif k=='nar': d=narlen(it[1])+GAP
        else: d=CLIPS[it[1]]+pre(it[1])+POST
        d=round(d*30)/30
        out.append(dict(kind=k,name=it[1],t0=t,d=d)); t+=d
    return out,t
def pieces(nm,L):
    sh=BL[nm]; tw=sum(w for _,_,w in sh)
    out=[((k,i),L*w/tw) for i,(k,s,w) in enumerate(sh)]
    return out
