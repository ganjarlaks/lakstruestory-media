import json,os,sys
from plan_t7 import ORDER,narlen,GAP,CLIPS,SRC,PRE,POST
M=lambda k,s,d,l=None:('M',k,s,d)+((l,) if l else ()); G=lambda n,d:('G',n,d)
SPEC={
'HOOK':[M('NLIFE',90.0,6.6)],
'S01':[M('NLIFE',83.0,5.6),M('NEIND',109.0,3.0),M('NLIFE',99.0,5.0)],
'S01b':[M('NLIFE',115.0,2.0),M('NEIND',64.0,3.4),M('NLIFE',104.0,4.4)],
'S02':[M('NEIND',26,5),M('NEIND',150,5)],
'S03':[M('NEIND',54,6)],
'S03b':[G('st_boca',3.2),G('st_barca',3.2),M('NLIFE',47,3.5)],
'S04':[G('st_team87',3.4),G('st_platini',3.4),M('NLIFE',65,3)],
'S05':[M('NLIFE',100.0,4.9)],
'S06':[M('FKR',66,5),M('FKR',138,5),M('FKR',208,4)],
'S06b':[M('FKR',278,3)],
'S07':[M('FKR',420,4),M('FK82',363,4)],
'S07b':[M('FKR',523,5),M('FKR',560,5)],
'S08':[M('RTVE',150,5),M('RTVE',190,5)],
'S09':[M('FK20',14,4.6),M('FK20',60,3.7),M('FK20',70,3)],
'S11':[M('NLIFE',81.0,7.7)],
'S11a':[G('st_italy',7.0)],
'S11b':[M('NEIND',108.0,3.3),M('NLIFE',89.0,4.0)],
'S12':[M('NLIFE',92.5,6.5),M('NLIFE',98.6,4.0)],
'S12b':[M('NEIND',112.0,1.7)],
'CALL1':[M('NLIFE',92.0,5.0),M('NEIND',40.0,4.0),M('NEIND',110.0,5.0),M('NLIFE',96.5,5.5),M('NEIND',42.0,5.7)],
'S13':[M('NEIND',111.5,3.5),M('NLIFE',96.0,4.5)],
'S13b':[G('s13b',8.7)],
'S14':[G('m4',10.1)],
'S14b':[M('NEIND',114.0,1.5)],
'S15':[M('NLIFE',102.0,5.1)],
'S15b':[M('NLIFE',107.1,9.9),M('NEIND',69.0,1.4)],
'G2LIVE':[M('NLIFE',246.0,12.0)],
'S16':[G('st_goal2b',5.1)],
'S16c':[M('NLIFE',109.3,7.7)],
'S17':[G('st_pat',4.8),M('NLIFE',86.0,4.9)],
'S17b':[M('NLIFE',130.0,3.5),M('NEIND',106.0,3.6)],
'TROPHY':[M('NLIFE',262.0,6.9),M('NLIFE',133.6,2.5)],
'S17c':[G('st_rum',6.0)],
'S17d':[G('st_cupc1',5.0)],
'S16b':[G('s16b7',7)],
'S18':[M('BBEND',104,6)],
'S19':[M('M2000',240,7)],
'S19b':[M('BADIA',580,7)],
'S20n':[M('BBEND',2,3.6)],
'S20bn':[G('m57',7)],
'S21':[M('BBEND',56,8.4)],
'S22':[M('NEIND',98,5.5)],
'S23':[M('NEIND',92.0,5.1)],
'S22b':[M('NEIND',108,3.9),M('BBEND',72,4.4),M('NEIND',134,4.4)],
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
json.dump(plan,open('sh_plan_v7.json','w'),indent=0)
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
