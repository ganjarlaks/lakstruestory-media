import json,os,sys
from plan_t11 import ORDER,narlen,GAP,CLIPS,SRC,PRE,POST
M=lambda k,s,d,l=None:('M',k,s,d)+((l,) if l else ()); G=lambda n,d:('G',n,d)
import os
VAR=os.environ.get('VAR','A')
SPEC={
'S01':[M('BBPRE',0,4.5),M('BBPRE',16,4.5),M('BBPRE',56,4.1)],
'S01b':[M('FKR',150,3.4),M('BBPRE',64,3.3),M('BADIA',620,3.1)],
'S02':[M('NLIFE',0.0,4.5),M('NEINDP',24,4.4)],
'S03':[M('NEINDP',45,3.0),M('NEIND',48,2.6)],
'S03b':[M('NEIND',9,2.4),M('NLIFE',40,2.3),M('NLIFE',56,2.3)],
'S04':[M('NLIFE',65,4.0),M('NLIFE',72.5,3.0),M('NEIND',132,2.7)],
'S05':[M('BBPRE',36,4.9)],
'S06':[M('FKR',66,5),M('FKR',138,5),M('FKR',208,4)],
'S06b':[M('FKR',278,3)],
'S07':[M('FKR',420,4),M('FK82',363,4)],
'S07b':[M('FKR',523,5),M('FKR',560,5)],
'S07c':[M('BBPRE',432,4.8),M('NEIND',111,4.9)],
'S08':[M('RTVE',150,5),M('RTVE',190,5)],
'S09':[M('FK20',14,4.6),M('FK20',60,3.7),M('FK20',70,3)],
'S11':[M('BBPRE',200,3.7),M('BBPRE',296,4.0)],
'S11a':[M('BBPRE',304,3.3),M('BBPRE',320,3.4)],
'S11b':[M('BBPRE',376,3.6),M('BBPRE',400,3.7)],
'S13':[M('NHAND',20.0,4.5),M('NLIFE',95.1,3.9)],
'S13b':[M('VHM1',13.0,4.4),M('VHM1',18.0,4.4)],
'S14':[M('BADIA',520,5.1),M('BADIA',560,5.0)],
'S14b':[M('NEIND',113.0,1.5)],
'S16b':[M('NHAND',30.0,3.4),M('NHAND',33.4,3.5)],
'S17b':[M('BBFIN',74,7.1)],
'S17c':[M('BBFIN',96,3.7),M('BBFIN',116,3.6)],
'S17d':[M('BBFIN',130,5.0)],
'S18':[M('BBEND',104,6)],
'S19':[M('M2000',240,7)],
'S19b':[M('NLIFE',222.0,6.7)],
'S20n':[M('NHAND',40.0,3.2)],
'S20bn':[M('BBG1',44.0,7.0)],
'S21':[M('BBEND',56,4.0),M('BADIA',740,4.4)],
'S22':[M('NLIFE',200.0,5.4)],
'S23':[M('NEIND',92.0,5.1)],
'S22b':[M('BBEND',16,6.0),M('BBEND',40,6.6)],
}
if VAR=='A':
    SPEC.update({
'HOOK':[M('BBG1',33.0,6.0)],
'S12':[M('NLIFE',82.0,10.9)],
'S12b':[M('NLIFE',92.9,2.2)],
'CALL1':[M('BBG1',49,4.5),M('BBG1',54,7.0),M('VHM1',0.0,4.2),M('NHAND',25,4.5)],
'S15':[M('NGOAL',0.0,5.6)],
'S15b':[M('NGOAL',8.5,2.0),M('NGOAL',11.0,4.7),M('NGOAL',16.8,4.6)],
'G2LIVE':[M('NGOAL',21.6,6.2)],
'S16':[M('M18',6,5.5)],
'S16c':[M('M18',12,8.2)],
'S17':[M('BBLIN',9.0,4.3),M('BBLIN',15.1,5.4)],
    })
else:
    SPEC.update({
'HOOK':[M('BBPRE',432,6.0)],
'S12':[M('BBPRE',309,5.4),M('BBPRE',328,5.5)],
'S12b':[M('BBPRE',336,2.2)],
'CALL1':[M('BBG1',44,4.5),M('BBG1',49,4.5),M('BBPRE',136,5.5),M('BBPRE',192,5.7)],
'S15':[M('NLIFE',76.0,5.5)],
'S15b':[G('st_goal2b',6.2),M('BBPRE',296,5.5)],
'G2LIVE':[M('BBPRE',216,6.2)],
'S16':[M('M2000',108,5.5)],
'S16c':[M('BBPRE',144,4.1),M('BBPRE',352,4.1)],
'S17':[M('BBEND',6,9.8)],
    })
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
json.dump(plan,open('sh_plan_v11%s.json'%VAR,'w'),indent=0)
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
