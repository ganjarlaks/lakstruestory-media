import json
from plan_t8 import *
tl,T=timeline()
RATE={
'HOOK':('partial','Maradona on Argentine TV 1987 under the Argentine radio call of the first goal (captions translated); no picture of the goal'),
'S01':('partial','One wide shot of the Azteca pitch (NOS 2020 edit) then Maradona interview footage (Argentine TV 1987, RTVE 1982): none shows the radio call itself'),
'S01b':('partial','Falklands film for the war; Maradona on Argentine TV 1987 for the rest; no picture of the two goals or of the confession'),
'S02':('partial','NOS 2020 report: Villa Fiorito street about 4.5 s, then Maradona as a boy and a young man'),
'S03':('match','NOS 2020 archive: young Maradona'),
'S03b':('match','Photos: Boca 1981, Barcelona v Real Madrid 1983 (Chprintzer); NOS 2020 archive footage'),
'S04':('match','NOS 2020 archive: Napoli mural, crowds and training'),
'S05':('partial','Falklands film under "more than football"; no match picture'),
'S06':('match','Falklands archive'),'S06b':('match','Falklands archive'),'S07':('match','Falklands archive'),
'S07b':('match','Falklands archive'),'S07c':('partial','Falklands film (British troops); no picture of the junta, of Alfonsin or of the election'),
'S08':('partial','RTVE 1982 interview with Maradona; no picture of the 1982 match'),'S09':('partial','British/Argentine street and political archive, period-correct'),
'S11':('partial','Photo of Maradona at the Azteca and one wide shot of the pitch (NOS 2020 edit); no picture of the kick-off or the sun'),
'S11a':('partial','Photo of Maradona in Argentina v Italy, 1986 group stage (El Gráfico, Commons PD); no picture of England v Poland'),
'S11b':('partial','Maradona in blue (NOS 2020 edit) and Maradona on Argentine TV 1987; no picture of the height comparison'),
'S12':('card','Card: the first goal, 51st minute (no cleared footage; the contact itself is not shown)'),
'S12b':('partial','Maradona and a linesman with a flag (NOS 2020 edit)'),
'S13':('partial','A linesman with a flag (NOS 2020 edit) and Maradona on Argentine TV 1987; the two officials are not named in the picture'),
'S13b':('card','Card: the referee\'s words years later (no cleared footage of him)'),
'S14':('card','Card: Maradona\'s words after the match (no cleared footage of the press conference)'),
'S14b':('partial','Maradona arms out (NOS 2020 edit)'),
'S15':('match','Maradona starts the run near the centre circle (NOS 2020 edit)'),
'S15b':('partial','The first half of the run (NOS 2020 edit), then Maradona on Argentine TV 1987'),
'S16':('partial','FIFA Player of the Century gala 2000, Maradona on stage; no picture of the 2002 vote'),
'S16c':('partial','Maradona on BBC Archive interview under the radio-call sentence; no picture of the radio booth'),
'S17':('partial','BBC Archive: Lineker and Maradona interview; no picture of the header'),
'S17b':('match','Photo of Maradona with the Cup and the Cup-kiss shot (NOS 2020 edit)'),
'S17c':('partial','Photo: Maradona and Rummenigge before the final; Maradona gala footage; no picture of the Burruchaga goal'),
'S17d':('partial','FIFA gala 2000 footage of Maradona; no picture of the Golden Ball'),
'S16b':('card','Card: video assistant referees, 2018 (no cleared footage)'),
'S18':('match','Bobby Robson, BBC studio programme'),'S19':('partial','FIFA gala 2000'),'S19b':('partial','Argentine TV 1987'),
'S20n':('partial','BBC studio retrospective archive of fans in 1986; no picture of Shilton'),
'S20bn':('card','Card: after the match, in dates (no cleared footage of the 2015 visit)'),
'S21':('partial','Post-match pitch (BBC studio retrospective) and Maradona on Argentine TV 1987; no picture of the shirt'),
'S22':('partial','NOS 2020: archive of Maradona; no picture of the death or the news'),
'S23':('match','NOS 2020: Maradona at Napoli'),'S22b':('partial','Post-match pitch (BBC retrospective) and Maradona on Argentine TV 1987; not a picture of the officials or of the handball'),
'CALL1':('partial','Maradona interview footage (BBC Archive, Argentine TV 1987, RTVE 1982, FIFA gala 2000) under the radio call, captions translated; no picture of the match'),
'G2LIVE':('partial','Maradona at the FIFA gala 2000 under BBC commentary audio about the second goal (5.4 s); no goal picture'),
'TROPHY':('match','Photo of Maradona with the Cup under BBC commentary audio (5.2 s) about receiving the Cup'),
}
plan=json.load(open('sh_plan_v8.json'))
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
open('ledger_v8.txt','w').write('SHOT LEDGER v8 (gen_plan_v8.py -> sh_plan_v8.json; 0.2 s cross-fades). Columns: kind, item, start s, length s | picture | visual-match note | rating\n'+'\n'.join(rows)+'\n')
json.dump({'T':T,**tot},open('nums_v8.json','w'))

rt={'match':0,'partial':0,'card':0}
for it in tl:
    n=it['name']
    if it['kind']=='card': continue
    r=RATE.get(n,('match',''))[0] if n in RATE else 'match'
    rt[r]=rt.get(r,0)+it['d']
print('RATING',{k:round(v,1) for k,v in rt.items()},{k:round(100*v/T,1) for k,v in rt.items()})
tot2=sum(rt.values())+sum(it['d'] for it in tl if it['kind']=='card')
print('check',round(tot2,1),round(T,1))
json.dump({'T':T,**tot,'rating':rt},open('nums_v8.json','w'))

# exposure of the 1986 England-match / final world feed (NOS NLIFE/NEIND windows)
WF={'NLIFE':[(81,117.5),(130,136.5),(246,259),(262,269),(86,92)],'NEIND':[(64,70.5),(106,115.5)]}
wf=0;items=[]
for it in tl:
    n=it['name']
    if n in plan:
        L=it['d']+(F if it['t0']>0 else 0)
        for a,al in pieces(n,L):
            if a[0]=='M' and a[1] in WF and any(a[2]<e and a[2]+al>s0 for s0,e in WF[a[1]]): wf+=al; items.append((n,a[1],round(a[2],1),round(al,1)))
print('WORLDFEED_1986',round(wf,1),'s',round(100*wf/T,1),'%',items)
json.dump({'worldfeed_s':round(wf,1)},open('wf_v8.json','w'))
