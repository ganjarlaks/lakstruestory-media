import json
from plan_t7 import *
tl,T=timeline()
RATE={
'HOOK':('match','NOS 2020 edit of the England match: the jump for the ball and the England appeals, under BBC commentary audio "Maradona handled it in" (5 s)'),
'S01':('match','England v Argentina in play, 22 June 1986 (NOS 2020 edit of archive film)'),
'S01b':('partial','Goal two run and Maradona after the goals; no picture of the war or of the press conference in this shot'),
'S02':('match','NOS 2020 report: Villa Fiorito street'),
'S03':('match','NOS 2020 archive: young Maradona'),
'S03b':('match','Photos: Boca 1981, Barcelona v Real Madrid 1983 (Chprintzer); NOS 2020 archive footage'),
'S04':('match','Photos: Napoli champions 1987, Maradona-Platini 1987; NOS 2020 footage'),
'S05':('match','England v Argentina in play (NOS 2020 edit)'),
'S06':('match','Falklands archive'),'S06b':('match','Falklands archive'),'S07':('match','Falklands archive'),
'S07b':('match','Falklands archive'),
'S08':('match','RTVE 1982 footage of Maradona'),'S09':('partial','British/Argentine street and political archive, period-correct'),
'S11':('match','England v Argentina in play, wide shots of the Azteca pitch (NOS 2020 edit)'),
'S11a':('partial','Photo of Maradona in Argentina v Italy, 1986 group stage (El Gráfico, Commons PD); no picture of England v Poland'),
'S11b':('partial','Goalmouth and Maradona in blue, same match; no picture of the height comparison'),
'S12':('match','The jump for the ball and the appeals at the goalmouth (NOS 2020 edit); the contact itself is not clear in the wide shots'),
'S12b':('partial','Maradona and a linesman with a flag, same match'),
'S13':('partial','A linesman with a flag and play in the same match; the two officials are not named in the picture'),
'S13b':('card','Card: the referee\'s words years later (no cleared footage of him)'),
'S14':('card','Card: Maradona\'s words after the match (no cleared footage of the press conference)'),
'S14b':('partial','Maradona arms out, same match'),
'S15':('match','Maradona starts the run near the centre circle (NOS 2020 edit)'),
'S15b':('match','The run past the England players to the goal (NOS 2020 edit)'),
'S16':('match','Photo of the goal, 22 June 1986 (El Gráfico, Commons PD)'),
'S16c':('match','The run and the goal again (NOS 2020 edit), under the radio-call sentence'),
'S17':('partial','Photo of Maradona against England (El Gráfico, Commons PD) and play in the same match; no picture of Lineker\'s header'),
'S17b':('match','The 1986 final: pitch invasion and the Cup (NOS 2020 edit)'),
'S17c':('partial','Photo: Maradona and Rummenigge before the final; no picture of the Burruchaga goal'),
'S17d':('partial','Photo: Maradona with the Cup (El Gráfico, Fumagalli); no picture of the Golden Ball'),
'S16b':('card','Card: video assistant referees, 2018 (no cleared footage)'),
'S18':('match','Bobby Robson, BBC studio programme'),'S19':('partial','FIFA gala 2000'),'S19b':('partial','Argentine TV 1987'),
'S20n':('partial','BBC studio retrospective archive of fans in 1986; no picture of Shilton'),
'S20bn':('card','Card: after the match, in dates (no cleared footage of the 2015 visit)'),
'S21':('match','Post-match scenes on the pitch (BBC studio retrospective); no picture of the shirt itself'),
'S22':('partial','NOS 2020: archive of Maradona; no picture of the death or the news'),
'S23':('match','NOS 2020: Maradona at Napoli'),'S22b':('match','The goal-one shots (NOS 2020) and post-match pitch (BBC retrospective)'),
'CALL1':('partial','Goalmouth shots of the first goal and Argentina fans (NOS 2020 edit); radio call audio with translated captions'),
'G2LIVE':('match','The second goal run, a second NOS 2020 cut of it, under BBC commentary audio (11 s)'),
'TROPHY':('match','The Cup presented by officials and lifted (NOS 2020 edit) and the pitch after the final, under BBC commentary audio (8.6 s)'),
}
plan=json.load(open('sh_plan_v7.json'))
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
open('ledger_v7.txt','w').write('SHOT LEDGER v7 (gen_plan_v7.py -> sh_plan_v7.json; 0.2 s cross-fades). Columns: kind, item, start s, length s | picture | visual-match note | rating\n'+'\n'.join(rows)+'\n')
json.dump({'T':T,**tot},open('nums_v7.json','w'))

rt={'match':0,'partial':0,'card':0}
for it in tl:
    n=it['name']
    if it['kind']=='card': continue
    r=RATE.get(n,('match',''))[0] if n in RATE else 'match'
    rt[r]=rt.get(r,0)+it['d']
print('RATING',{k:round(v,1) for k,v in rt.items()},{k:round(100*v/T,1) for k,v in rt.items()})
tot2=sum(rt.values())+sum(it['d'] for it in tl if it['kind']=='card')
print('check',round(tot2,1),round(T,1))
json.dump({'T':T,**tot,'rating':rt},open('nums_v7.json','w'))
