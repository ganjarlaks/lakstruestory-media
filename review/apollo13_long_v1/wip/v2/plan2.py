import json,os,subprocess
PRE=0.4; POST=0.4; F=0.2; GAP=0.45
_c=lambda n:f'clips/{n}.mp4'
SRC={'HQ':'src/JSC548.mp4','GEN':'raw/genesis.mp4','KR':'src/kranz.mp4','JSC':'raw/jsc500.mp4'}
RCPIC={'RCA':323.3,'RCB':281.0,'RC2':922.0}  # picture start per rc block (NARA HQ times); audio stays the real clip
for n in ['g12_launch','g12_eva1','g12_eva2','g12_para','g12_crew','pb_a','pb_b','pb_c','pc_a','pc_b','pc_c','a8_launch','a8_earth','a8_moon','a8_crew','pq_a','pq_b','pd_a','pd_b']: SRC[n]=_c(n)
SL={k:'' for k in SRC}   # no burned-in source tags
ST={k:(k,'') for k in ['lbio1','lbio2','sm1119','mailbox','sm8500','lovell']}
RC={'RCA':('HQ',319.2,10.0),'RCB':('HQ',329.2,19.8),'RC2':('HQ',483.0,15.8),'GEN':('GEN',0.0,122.0),'GENS':('GEN',102.6,13.0),'PD':('pd_a',0.0,28.5),'PD2':('pd_b',0.0,24.4)}
MC={}
VIS={
'H1':[('v','HQ',62,4),('v','HQ',72,4)],
'H2':[('v','HQ',357,3.5),('v','HQ',890,3.5),('v','HQ',1225,3)],
'A1':[('s','lbio1',1.2,'down'),('s','lbio2',1,'down')],
'A2':[('v','pq_a',1,1),('v','pq_b',1,1.4)],
'A3':[('v','g12_launch',8,1),('v','g12_eva1',10,1)],
'A4':[('v','a8_launch',4,1.2),('v','a8_earth',3,1),('v','a8_moon',6,1.2)],
'G1':[('v','JSC',440.5,1),('v','JSC',861,1)],
'G2':[('v','JSC',166,1),('v','JSC',176,1),('v','JSC',182,1)],
'G3':[('v','JSC',35.5,1),('v','JSC',48,1),('v','JSC',64,0.8),('v','JSC',108,1.3)],
'G4':[('v','JSC',318,1),('v','JSC',372,1),('v','JSC',540,1)],
'G5':[('v','JSC',565,1),('v','JSC',640,1),('v','JSC',1266,1.6)],
'G6':[('v','GEN',22,1),('v','GEN',74,1)],
'G7':[('v','JSC',1122,1),('v','JSC',1146,0.8),('v','JSC',1282,1)],
'A5':[('v','a8_crew',4,1),('v','HQ',147,1)],
'B1':[('v','HQ',187,1.2),('v','HQ',155,1),('v','HQ',160,1)],
'B2':[('v','HQ',118,1)],
'B3':[('v','pb_a',3,1),('v','HQ',700,1)],
'B4':[('s','sm1119',1.2,'in'),('v','pb_b',2,1)],
'B5':[('v','HQ',372,1),('v','KR',100,1),('v','HQ',395,1)],
'B6':[('v','HQ',1380,1)],
'C1':[('v','HQ',1387,1),('v','HQ',1200,1)],
'C2':[('v','HQ',270,1),('v','HQ',461,1)],
'C3':[('v','HQ',1395,1)],
'C4':[('v','HQ',1262,1)],
'C5':[('s','mailbox',1.2,'in'),('v','HQ',1289,1)],
'C6':[('v','HQ',1330,1)],
'D1':[('v','HQ',1360,1),('s','sm8500',1,'in'),('v','HQ',1365,1)],
'D2':[('v','HQ',1479,1),('v','pc_a',20,1.4),('v','pc_b',5,1)],
'D3':[('v','HQ',1596,2),('v','pc_c',8,1)],
'D4':[('v','HQ',1373,1),('v','HQ',1143,1)],
'D5':[('v','HQ',1253.5,1.05),('v','HQ',1027,1)],
'D6':[('v','pb_c',5,1),('v','HQ',1572,1)],
'D7':[('s','lovell',1,'in')],
}
ORDER=[('card','open',5.0),('nar','H1'),('rc','RCA'),('nar','H2'),
('card','ch1',5.0),('nar','A1'),('nar','A2'),('nar','A3'),('nar','A4'),('nar','G1'),('nar','G2'),('nar','G3'),('nar','G4'),('nar','G5'),('nar','G6'),('rc','GENS'),('nar','G7'),('nar','A5'),
('card','ch2',5.0),('nar','B1'),('nar','B2'),('nar','B3'),('nar','B4'),('rc','RCB'),('nar','B5'),('rc','RC2'),('nar','B6'),('rc','PD'),
('card','ch3',5.0),('nar','C1'),('nar','C2'),('rc','PD2'),('nar','C3'),('nar','C4'),('nar','C5'),('nar','C6'),
('card','ch4',5.0),('nar','D1'),('nar','D2'),('nar','D3'),('nar','D4'),('nar','D5'),('nar','D6'),('nar','D7'),('card','close1',5.0),('card','refs',5.0)]
def narlen(n):
    p=f'tts/out/{n}.wav'
    if not os.path.exists(p): return 8.0
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def timeline():
    t=0;out=[]
    for it in ORDER:
        k=it[0]
        if k=='card': d=it[2]
        elif k=='nar': d=narlen(it[1])+GAP
        elif k=='rc': d=RC[it[1]][2]+PRE+POST
        else: d=MC[it[1]][2]
        d=round(d*30)/30
        out.append(dict(kind=k,name=it[1],t0=t,d=d)); t+=d
    return out,t
