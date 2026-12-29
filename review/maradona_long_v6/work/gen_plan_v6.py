import json,os,sys
from plan_t6 import ORDER,narlen,GAP,CLIPS,SRC,PRE,POST
M=lambda k,s,d,l=None:('M',k,s,d)+((l,) if l else ()); G=lambda n,d:('G',n,d)
SPEC={
'S01':[M('BBPRE',22,7),M('BBPRE',33,6)],
'S01b':[M('BBPRE',132,5),M('BBPRE',142,5)],
'S02':[M('NEIND',26,5),M('NEIND',150,5)],
'S03':[M('NEIND',54,6)],
'S03b':[G('st_boca',3.2),G('st_barca',3.2),M('NLIFE',47,3.5)],
'S04':[G('st_team87',3.4),G('st_platini',3.4),M('NLIFE',65,3)],
'S05':[M('BBPRE',40,4.4)],
'S06':[M('FKR',66,5),M('FKR',138,5),M('FKR',208,4)],
'S06b':[M('FKR',278,3)],
'S07':[M('FKR',420,4),M('FK82',363,4)],
'S07b':[M('FKR',523,5),M('FKR',560,5)],
'S08':[M('RTVE',150,5),M('RTVE',190,5)],
'S09':[M('FK20',14,4.6),M('FK20',60,3.7),M('FK20',70,3)],
'S11':[M('BBPRE',62,3.8),M('BBPRE',70,3.8)],
'S11b':[M('BBPRE',360,3.7),M('BBPRE',366,3.7)],
'S12':[M('BBPRE',300,5.5),M('BBPRE',370,5.5)],
'S12b':[M('BBPRE',376,1.7)],
'S13':[M('BBPRE',192,4),M('BBPRE',200,4)],
'S13b':[M('BBPRE',252,4.3),M('BBPRE',262,4.3)],
'S14':[M('HER',28,5,'Maradona, 1986 World Cup (another match)'),M('HER',40,5)],
'S14b':[M('HER',46,1.5)],
'S15':[M('HER',12,5.1,'Maradona, 1986 World Cup (another match)')],
'S15b':[M('HER',18,5.6),M('HER',94,5.6)],
'S16':[G('st_goal2b',5.1)],
'S17':[M('BBPRE',320,4.8),M('BBLIN',80,4.8)],
'S17b':[G('st_cupb1',3.5),G('st_cupc1',3.6)],
'S16b':[G('s16b',7)],
'S18':[M('BBEND',104,6)],
'S19':[M('M2000',240,7)],
'S19b':[M('BADIA',580,7)],
'S20':[M('BBEND',2,3.6)],
'S20b':[G('m5',7)],
'S21':[M('BBEND',56,8.4)],
'S22':[M('NEIND',98,5.5)],
'S23':[M('NEIND',90,2.5),M('NEIND',70,2.5)],
'S22b':[M('NEIND',108,3.9),M('BBEND',72,4.4),M('NEIND',134,4.4)],
'HOOK':[M('BBPRE',2,17.9)],
'G2LIVE':[M('HER',50,10,'Maradona, 1986 World Cup (another match)'),M('HER',66,10),M('HER',84,9.8)],
'CALL1':[M('HER',100,6,'Maradona, 1986 World Cup (another match)'),M('BBPRE',380,6),M('BBPRE',390,6),M('BBPRE',400,6.8)],
'TROPHY':[G('st_rum',6),G('st_cupc2',6),M('BBPRE',330,5),M('BBPRE',340,5.8)],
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
json.dump(plan,open('sh_plan_v6.json','w'),indent=0)
bad=0
for i,a in enumerate(used):
    for b in used[i+1:]:
        if a[0]==b[0] and a[1]<b[2] and b[1]<a[2]: print('OVERLAP',a,b); bad+=1
import subprocess
for k,s,e,n in used:
    p=SRC[k]
    if not os.path.exists(p): print('MISSING',p); continue
    du=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
    if e>du+0.05: print('BEYOND END',k,s,e,du,n)
print('overlaps',bad,'shots',len(used))
