import subprocess,re,json,sys
from plan_t import *
from shots import BL,CLIPDEF
tl,T=timeline()
DOC=set()
rows=[]
def frozen(p,al):
    r=subprocess.run(['nice','-n','19','ffmpeg','-nostdin','-hide_banner','-t',f'{al:.2f}','-i',p,'-vf','freezedetect=n=-55dB:d=0.4','-an','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'freeze_start: ([\d.]+)',r)]; du=[float(x) for x in re.findall(r'freeze_duration: ([\d.]+)',r)]
    fz=sum(du)
    if len(st)>len(du): fz+=al-st[-1]
    return min(fz,al)
tot=dict(moving=0,photo=0,doc=0,gfx=0,cards=0,strict=0)
for it in tl:
    n=it['name']
    if it['kind']=='card': tot['cards']+=it['d']; rows.append((n,'card',it['d'],0,'')); continue
    L=it['d']+F; sc=it['d']/L
    for (k,j),al in pieces(n,L):
        al=al*sc
        key=BL[n][j][0]
        p=f'cuts/{n}_{j}.mp4'
        if key in('G6','G9','G11'): tot['gfx']+=al; rows.append((n,key,al,0,'gfx')); continue
        if key in('C7','CT'): tot['photo']+=al; rows.append((n,key,al,al,'court card still')); continue
        fz=frozen(p,al/sc)*sc
        if fz>0.6*al:
            c='photo' if (n,j)==('A2',1) else ('doc' if key=='AR' else 'photo')
        else: c='moving'
        tot[c]+=al-(fz if c=='moving' else 0)
        if c=='moving': tot['photo']+=fz
        else: tot[c]+=0
        if c!='moving': tot[c]+=0
        if c=='moving' and key in('HS','HH','DJ','RN','HX','HR'): tot['strict']+=al-fz
        rows.append((n,key,al,fz,c))
json.dump(dict(tot=tot,rows=rows,T=T),open('ledger.json','w'),indent=1)
print({k:round(v,1) for k,v in tot.items()},round(T,1))
