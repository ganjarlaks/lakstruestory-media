import json,os,sys
from plan_t8 import ORDER,narlen,GAP,CLIPS,SRC,PRE,POST
M=lambda k,s,d,l=None:('M',k,s,d)+((l,) if l else ()); G=lambda n,d:('G',n,d)
SPEC={
'HOOK':[M('BADIA',520,5.2)],
'S01':[M('NLIFE',83.0,4.6),M('BADIA',540,4.5),M('RTVE',400,4.5)],
'S01b':[M('FKR',150,3.4),M('BADIA',620,3.2),M('BADIA',700,3.2)],
'S02':[M('NEIND',26,5),M('NEIND',150,5)],
'S03':[M('NEIND',54,6)],
'S03b':[G('st_boca',2.5),G('st_barca',2.5),M('NLIFE',47,3.5)],
'S04':[M('NLIFE',50,4.0),M('NLIFE',54,3.3),M('NLIFE',65,3.4)],
'S05':[M('FKR',300,4.9)],
'S06':[M('FKR',66,5),M('FKR',138,5),M('FKR',208,4)],
'S06b':[M('FKR',278,3)],
'S07':[M('FKR',420,4),M('FK82',363,4)],
'S07b':[M('FKR',523,5),M('FKR',560,5)],
'S07c':[M('FK82',1930,5),M('FK82',2090,5)],
'S08':[M('RTVE',150,5),M('RTVE',190,5)],
'S09':[M('FK20',14,4.6),M('FK20',60,3.7),M('FK20',70,3)],
'S11':[G('st_cupb1',2.5),M('NLIFE',81.0,5.2)],
'S11a':[G('st_italy',7.0)],
'S11b':[M('NEIND',108.0,3.3),M('BADIA',800,4.0)],
'S12':[G('s12g',10.5)],
'S12b':[M('NEIND',112.0,1.7)],
'CALL1':[M('BBCA',52,5),M('BADIA',600,5),M('RTVE',410,5),M('M2000',130,4.4)],
'S13':[M('NEIND',111.5,3.5),M('BADIA',640,4.5)],
'S13b':[G('s13b',8.7)],
'S14':[G('m4',10.1)],
'S14b':[M('NEIND',114.0,1.5)],
'S15':[M('NLIFE',102.0,5.1)],
'S15b':[M('NLIFE',107.1,4.9),M('BADIA',650,6.4)],
'G2LIVE':[M('M2000',160,6.0)],
'S16':[M('M2000',108,5.1)],
'S16c':[M('BBCA',58,7.7)],
'S17':[M('BBCA',36,9.7)],
'S17b':[G('st_cupb1',3.2),M('NLIFE',265.1,3.9)],
'TROPHY':[G('st_cupc1',6.2)],
'S17c':[G('st_rum',4.5),M('M2000',200,2.8)],
'S17d':[M('M2000',150,4.5)],
'S16b':[G('s16b7',7)],
'S18':[M('BBEND',104,6)],
'S19':[M('M2000',240,7)],
'S19b':[M('BADIA',580,7)],
'S20n':[M('BBEND',2,3.6)],
'S20bn':[G('m57',7)],
'S21':[M('BBEND',56,4.0),M('BADIA',740,4.4)],
'S22':[M('NEIND',98,5.5)],
'S23':[M('NEIND',92.0,5.1)],
'S22b':[M('BBEND',72,6.0),M('BADIA',860,6.6)],
}
plan={};used=[]
for it in ORDER:
    if it[0]=='clip' and it[1] not in SPEC:
        k,s,d=CLIPS[it[1]]; used.append((k,s,s+d,'CLIP '+it[1]))
for it in ORDER:
    if it[0] not in('nar','clip') or (it[0]=='clip' and it[1] not in SPEC): continue
    n=it[1]; L=(narlen(n)+GAP) if it[0]=='nar' else CLIPS[n][2]+PRE+POST; items=SPEC[n]
    gs=[a for a in items if a[0]=='G']; ms=[a for a in items if a[0]=='M']
    ms=[tuple(a[:4]) if len(a)<5 else tuple(a) for a in ms]
    gsum=sum(a[2] for a in gs); mw=sum(a[3] for a in ms)
    if ms: gscale=min(1.0,max(0.0,L-2.0)/gsum) if gsum else 1.0
    else: gscale=1.0
    if not ms:
        tot=sum(a[2] for a in gs); gs=[('G',a[1],a[2]*L/tot) for a in gs]; gsum=L; gscale=1.0
        for a in gs: print(n,a[1],'gfx',round(a[2],2),'L',round(L,2))
    out=[];fixed=0
    for a in gs: d=round(a[2]*gscale,3); out.append(['G',a[1],d]); fixed+=d
    rest=max(0.0,L-fixed); sc=rest/mw if mw else 1
    for a in ms:
        d=round(a[3]*sc,3); out.append(['M',a[1],a[2],d]+([a[4]] if len(a)>4 else [])); used.append((a[1],a[2],a[2]+d,n))
    plan[n]=out
json.dump(plan,open('sh_plan_v8.json','w'),indent=0)
bad=0
for i,a in enumerate(used):
    for b in used[i+1:]:
        if a[0]==b[0] and a[1]<b[2] and b[1]<a[2]: print('REUSE',a,b); bad+=1
import subprocess
for k,s,e,n in used:
    p=SRC[k]
    if not os.path.exists(p): print('MISSING',p); continue
    du=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
    if e>du+0.05: print('BEYOND END',k,s,e,du,n)
print('overlaps',bad,'shots',len(used))
