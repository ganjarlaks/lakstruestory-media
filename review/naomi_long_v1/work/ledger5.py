from plan_t import *
from shots import BL,GFX
tl,T=timeline()
TEST={'A5','C1','C2','C3','C4','C5','C6','C7','C8','D3','D3b','D4','D5','D6'}
cat={}
lines=[]
def add(k,d): cat[k]=cat.get(k,0)+d
for it in tl:
    n=it['name']; k=it['kind']
    lines.append(f"{it['t0']:7.1f} {k:4} {n} d={it['d']:.1f}"+(f": {BL[n]}" if k!='card' else ''))
    if k=='card': add('cards',it['d']); continue
    if k=='clip':
        key=BL[n][0][0]; add('clip_'+('JM' if key=='JMC' else 'V10'),it['d']); continue
    for (key,j),al in pieces(n,it['d']):
        if key in ('G_PRET','G_TEST','G_VERD','G_SENT','G_EXIT'): add('graphics',al)
        elif key.startswith('PH'): add('photo stills',al)
        elif key=='IN': add('INA_testimony' if n in TEST else 'INA_other',al)
        elif key=='V10': add('V10',al)
        elif key in('CF',):add('CF',al)
        elif key in('JM','JMZ'):add('JM',al)
        elif key=='TH':add('TH',al)
        else: add(key,al)
print('\n'.join(lines)); print({k:round(v,1) for k,v in cat.items()}, round(T,2))
strict=cat['INA_other']+cat['CF']+cat['JM']+cat['TH']+cat['clip_JM']
same=strict+cat['INA_testimony']
mov=T-cat['cards']-cat['graphics']-cat.get('photo stills',0)
print('strict',round(strict,1),round(100*strict/T,1),'same-subject',round(same,1),round(100*same/T,1),'related V10 etc',round(cat['V10']+cat['clip_V10'],1),'moving',round(mov,1),round(100*mov/T,1))
