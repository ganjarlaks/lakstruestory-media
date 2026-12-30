import json,math,subprocess,os
PRE=0.4; POST=0.4; F=0.2; GAP=0.45
S='src/'
SRC={'BBG1':S+'BBC_G1.mp4','BBG2':S+'BBC_G2.mp4','BBEND':S+'BBC_END.mp4','BBPRE':S+'BBC_PRE.mp4','BBLIN':S+'BBC_LIN.mp4','BBFIN':S+'BBC_FIN.mp4',
'VHM1':S+'VHM1.mp4','VHM2':S+'VHM2.mp4','NHAND':S+'NOS_HAND.mp4','NGOAL':S+'NOS_GOAL.mp4','NEIND':S+'NOS_EIND.mp4','NLIFE':S+'NOS_LIFE.mp4','NLIFEB':S+'NOS_LIFE.mp4','NBODY':S+'NOS_BODY.mp4',
'NSTAD':S+'NOS_STAD.mp4','NROMA':S+'NOS_ROMA.mp4','BBCA':S+'BBCARCH.mp4','M18':S+'M201808.mp4','M86':S+'M1986.mp4','HER':S+'HEROES.mp4',
'FKR':S+'FK_R.mp4','FK82':S+'FK_82.mp4','FK20':S+'FK_20.mp4','RTVE':S+'RTVE82.mp4','BADIA':S+'BADIA.mp4','M2000':S+'M2000.mp4'}
PN='crop=900:700:190:10'
PRECROP={'BBPRE':PN,'BBLIN':PN,'NHAND':PN,'NGOAL':PN,'NEIND':PN,'NLIFE':PN,
'NLIFEB':'crop=iw*0.7:ih*0.7:iw*0.15:ih*0.10',
'RTVE':'crop=iw*0.8:ih*0.8:iw*0.2:ih*0.2',
'M18':'crop=iw*0.83:ih*0.83:0:ih*0.17',
'HER':'crop=iw*0.62:ih*0.8:iw*0.165:0',
'BADIA':'crop=iw*0.6:ih*0.7:iw*0.16:ih*0.17',
'BBEND':'crop=900:560:190:36',
'VHM1':'crop=936:714:168:6,delogo=x=205:y=334:w=540:h=34,crop=iw*0.88:ih*0.84:iw*0.06:ih*0.16'}
SRC['NEINDP']=SRC['NEIND']
ZB='crop=iw/1.15:ih/1.15:(iw-iw/1.15)/2:ih-ih/1.15'
PRECROP['NHAND']=PN+',crop=iw:ih*0.85:0:ih*0.15'
PRECROP['BBG1']='crop=789:608:243:97'
PRECROP['BBLIN']=PN+','+ZB
PRECROP['BBFIN']='crop=iw*0.95:ih*0.95:0:ih*0.05'
PRECROP['NEINDP']=PN+',eq=saturation=0.12,colorbalance=rs=0.07:gs=0.02:bs=-0.07'
MODE={k:'p' for k in SRC}
for _k in ('M18','FK20','VHM1','VHM2','BBEND'): MODE[_k]='c'
BB='BBC, World Cup Classics, live broadcast, 22 June 1986'
NOS='NOS (Dutch TV), 1986 World Cup footage'
NOS20='NOS (Dutch TV), November 2020'
LAB={'BBG1':BB,'BBG2':BB,'BBEND':BB,'BBPRE':BB,'BBLIN':BB,'BBFIN':'BBC, World Cup Classics, final, 29 June 1986',
'VHM1':'Argentine radio call (Victor Hugo Morales), 1986, captions translated','VHM2':'Argentine radio call (Victor Hugo Morales), 1986, captions translated',
'NHAND':NOS,'NGOAL':NOS,'NEIND':NOS20,'NLIFE':'NOS (Dutch TV), 2020 (captions translated from Dutch)','NLIFEB':'NOS (Dutch TV), 2020 (captions translated from Dutch)','NBODY':NOS20+', funeral','NSTAD':NOS20+', Naples','NROMA':NOS20+', Naples',
'BBCA':'BBC Archive: Gary Lineker meets Maradona','M18':'FIFA TV, 1986 match footage','M86':'1986 World Cup archive film','HER':'laSexta, Heroes documentary clip',
'FKR':'Falklands War, 1982 archive documentary','FK82':'Falklands War (1982) documentary','FK20':'Twentieth Century Battlefields, Falklands','RTVE':'RTVE interview with Maradona, 1982',
'BADIA':'Badia y Cia, Argentine TV, 1987','M2000':'FIFA Player of the Century gala, 2000'}
CLIPS={'HOOK':('VHM1',44.8,5.2),'BOY':('NLIFEB',8.4,10.2),'CALL1':('VHM1',50.0,19.4),'G2LIVE':('BBG2',46.9,5.4),'LINEK':('BBCA',0.0,34.2),'POOR':('RTVE',218.0,14.6),
'ROBSON':('BBEND',118.0,14.8),'KEEGAN':('BBEND',222.0,9.0),'TROPHY':('BBFIN',67.5,5.2)}
ORDER=[('card','open',5.0),('clip','HOOK'),('nar','S01'),('nar','S01b'),
('card','ch1',5.0),('nar','S02'),('clip','POOR'),('nar','S03'),('clip','BOY'),('nar','S03b'),('nar','S04'),('nar','S05'),
('card','ch2',5.0),('nar','S06'),('nar','S06b'),('nar','S07'),('nar','S07b'),('nar','S07c'),('nar','S08'),('nar','S09'),
('card','ch3',5.0),('nar','S11'),('nar','S11a'),('nar','S11b'),('nar','S12'),('nar','S12b'),('clip','CALL1'),('nar','S13'),('nar','S13b'),('nar','S14'),('nar','S14b'),
('nar','S15'),('nar','S15b'),('clip','G2LIVE'),('nar','S16'),('nar','S16c'),('clip','LINEK'),('nar','S17'),('nar','S17b'),('clip','TROPHY'),('nar','S17c'),('nar','S17d'),
('card','ch4',5.0),('nar','S16b'),('nar','S18'),('clip','ROBSON'),('clip','KEEGAN'),('nar','S19'),('nar','S19b'),('nar','S20n'),('nar','S20bn'),('nar','S21'),('nar','S22'),('nar','S23'),('nar','S22b'),('card','close1',5.0),('card','refs1',9.0),('card','refs2',9.0)]
def narlen(n):
    if not os.path.exists(f'tts/out/{n}.wav'): return 10.0
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'tts/out/{n}.wav']))
def timeline():
    t=0;out=[]
    for it in ORDER:
        k=it[0]
        if k in('card','gfx'): d=it[2]
        elif k=='nar': d=narlen(it[1])+GAP
        else: d=CLIPS[it[1]][2]+PRE+POST
        d=round(d*30)/30
        out.append(dict(kind=k,name=it[1],t0=t,d=d)); t+=d
    return out,t
SH=json.load(open('sh_plan_v11%s.json'%os.environ.get('VAR','A'))) if os.path.exists('sh_plan_v11%s.json'%os.environ.get('VAR','A')) else {}
def pieces(nm,L):
    sh=SH[nm]; fixed=sum(a[2] for a in sh if a[0]=='G')
    mv=[a for a in sh if a[0]!='G']; mw=sum(a[3] for a in mv); rest=max(0.0,L-fixed)
    out=[]
    for a in sh:
        al=a[2] if a[0]=='G' else a[3]*rest/mw
        out.append((a,al))
    tot=sum(d for _,d in out)
    if mv: out[-1]=(out[-1][0],out[-1][1]+(L-tot))
    return out
class _All:
    def __contains__(self,k): return True
TOP=_All()
