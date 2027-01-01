import json,math,subprocess,os
from shots import BL,CLIPDEF
CLIPS={k:round(sum(d for _,_,d in v),3) for k,v in CLIPDEF.items()}
PREX={}
def pre(n): return PREX.get(n,PRE)
PRE=0.4; POST=0.4; F=0.2; GAP=0.45
ORDER=[('card','open',5.0),('nar','H1'),('nar','H2'),('nar','H3'),('nar','H4'),
('card','ch1',5.0),('nar','A1'),('nar','A2'),('nar','A3'),('nar','A4'),('nar','A5'),
('card','ch2',5.0),('nar','B1'),('nar','B2'),('nar','B3'),('nar','B4'),('nar','B5'),('clip','CK_RUF'),('nar','B6'),('nar','B7'),('clip','CK_MCK'),('nar','B8'),('nar','B9'),
('card','ch3',5.0),('nar','C1'),('nar','C2'),('nar','C3'),('nar','C4'),('nar','C5'),('nar','C6'),('nar','C7'),('nar','C8'),
('card','ch4',5.0),('nar','D2b'),('nar','D1'),('nar','D2'),('nar','D3'),('nar','D3b'),('nar','D4'),('nar','D5'),('nar','D6'),('nar','D7'),('nar','D8'),('nar','D9'),('nar','D10'),('nar','D10b'),('nar','D11'),('clip','CK_KIM'),('clip','CK_LEAD'),('nar','D12'),('clip','CK_MOH'),
('card','close1',5.0),('card','refs',5.0)]
def narlen(n):
    if not os.path.exists(f'tts/out/{n}.wav'): return 10.0
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'tts/out/{n}.wav']))
def timeline():
    t=0;out=[]
    for it in ORDER:
        k=it[0]
        d=it[2] if k=='card' else (CLIPS[it[1]]+pre(it[1])+POST if k=='clip' else narlen(it[1])+GAP)
        d=round(d*30)/30
        out.append(dict(kind=k,name=it[1],t0=t,d=d)); t+=d
    return out,t
def pieces(nm,L):
    sh=BL[nm]; tw=sum(w for _,_,w in sh)
    return [((k,i),L*w/tw) for i,(k,s,w) in enumerate(sh)]
