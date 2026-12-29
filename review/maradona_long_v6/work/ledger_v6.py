import json
from plan_t6 import *
tl,T=timeline()
RATE={
'HOOK':('partial','BBC pre-match pictures (teams walking out, Azteca) under BBC live commentary audio; not the goal itself'),
'S01':('partial','Same match, pre-kick-off pictures (teams on the pitch, Azteca)'),
'S01b':('partial','Azteca crowd, same match, pre-kick-off'),
'S02':('match','NOS 2020 report: Villa Fiorito street'),
'S03':('match','NOS 2020 archive: young Maradona'),
'S03b':('match','Photos: Boca 1981, Barcelona v Real Madrid 1983 (Chprintzer); NOS 2020 archive footage'),
'S04':('match','Photos: Napoli champions 1987, Maradona-Platini 1987; NOS 2020 footage'),
'S05':('partial','Argentina team on the pitch before the match (BBC pre-match)'),
'S06':('match','Falklands archive'),'S06b':('match','Falklands archive'),'S07':('match','Falklands archive'),
'S07b':('match','Falklands archive (replaces the dates table)'),
'S08':('match','RTVE 1982 footage of Maradona'),'S09':('partial','British/Argentine street and political archive, period-correct'),
'S11':('match','Azteca stadium and teams before kick-off (BBC pre-match)'),
'S11b':('partial','Pitch and players, same match (BBC pre-match); no picture of the height comparison'),
'S12':('partial','Pitch/Maradona, same match, not the handball (no cleared picture of it exists)'),
'S12b':('partial','Same match'),'S13':('partial','Azteca crowd; no cleared picture of the officials'),
'S13b':('partial','Azteca crowd, same stadium'),
'S14':('partial','Maradona 1986 World Cup close-ups, another match, labelled on screen'),
'S14b':('partial','same'),'S15':('partial','Maradona dribbling, 1986, another match, labelled'),
'S15b':('partial','Maradona dribbling past defenders, 1986, another match (labelled in first shot)'),
'S16':('match','Photo of the goal, 22 June 1986 (El Gráfico, Commons PD)'),
'S17':('partial','Fans, and BBC match footage of the Lineker period'),
'S17b':('match','Photos: Maradona with the World Cup (El Gráfico, Fumagalli)'),
'S16b':('card','Card: video assistant referees, 2018 (no cleared footage)'),
'S18':('match','Bobby Robson, BBC'),'S19':('partial','FIFA gala 2000'),'S19b':('partial','Argentine TV 1987'),
'S20':('match','BBC studio'),'S20b':('card','Card: Tunisia visit 2015 (no cleared footage)'),'S21':('match','BBC studio'),
'S22':('match','NOS 2020'),'S23':('match','NOS 2020 Naples'),'S22b':('match','NOS/BBC'),
'CALL1':('partial','Maradona 1986 (another match, labelled) and Azteca crowd; radio call audio with translated captions'),
'G2LIVE':('partial','Maradona 1986 dribbling, other match (labelled); BBC live commentary audio'),
'TROPHY':('partial','Two stills (Maradona and Rummenigge; with the Cup) + Azteca fans; BBC final audio'),
}
plan=json.load(open('sh_plan_v6.json'))
tot={'real':0,'still':0,'gfx':0,'card':0}
rows=[]
def acc(name,d):
    for a in plan.get(name,[]) :
        pass
for it in tl:
    n=it['name'];d=it['d']
    if it['kind']=='card': tot['card']+=d; rows.append(f"CARD       {n:10s} {it['t0']:6.1f} {d:5.1f} |"); continue
    if n in plan:
        L=d+(F if it['t0']>0 else 0)
        if it['kind']=='nar': pass
        pcs=pieces(n,L); desc=[]
        for a,al in pcs:
            if a[0]=='G':
                k='still' if a[1].startswith('st_') else 'gfx'; tot[k]+=al; desc.append(f"{'STILL' if k=='still' else 'GFX'} {a[1]} {al:.1f}s")
            else:
                tot['real']+=al; desc.append(f"{a[1]} {a[2]:.1f}-{a[2]+al:.1f}")
        r=RATE.get(n,('',''))
        rows.append(f"{it['kind'].upper():10s} {n:10s} {it['t0']:6.1f} {d:5.1f} | {' ; '.join(desc)} | {r[1]} | {r[0]}")
    else:
        tot['real']+=d; rows.append(f"CLIP       {n:10s} {it['t0']:6.1f} {d:5.1f} | real clip with sound | {n} | match")
print('\n'.join(rows)); print(T,{k:round(v,1) for k,v in tot.items()})
open('ledger_v6.txt','w').write('SHOT LEDGER v6 (gen_plan_v6.py -> sh_plan_v6.json; 0.2 s cross-fades). Columns: kind, item, start s, length s | picture | visual-match note | rating\n'+'\n'.join(rows)+'\n')
json.dump({'T':T,**tot},open('nums_v6.json','w'))
