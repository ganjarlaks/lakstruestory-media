import json
SHP=json.load(open('/home/claude/lakstruestory-media/review/sthelens_long_v3/build/sh_plan.json'))
F=0.2
# block start times (video/audio timeline, seconds)
T0=[('card','open',0.0),('clip','HOOK',5.0),('nar','H1',15.667),('nar','H2',24.84),('nar','H3',28.24),('card','ch1',38.75),
('nar','A1',43.75),('nar','A2',53.3),('nar','A3',64.1),('nar','A4',75.75),('nar','A5',88.5),('card','ch2',103.0),
('nar','B1',108.0),('nar','B2',119.7),('clip','JOHN',134.5),('nar','B3',180.7),('nar','B4',190.45),('nar','B5',196.8),('nar','B6',204.1),('clip','PORCH',219.95),('nar','B7',244.55),
('card','ch3',259.75),('nar','C1',264.75),('nar','C2',274.45),('nar','C3',283.4),('clip','RADIO',296.2),('nar','C4',327.0),('nar','C5',338.15),('nar','C6',342.17),('nar','C7',354.83),
('card','ch4',358.25),('nar','D1',363.25),('nar','D2',377.1),('nar','D3',390.15),('nar','D4',408.55),('clip','CARTER',412.15),('nar','D5',426.05),('nar','D6',432.35),('clip','RANGER',445.6),('nar','D7',457.1),
('card','close1',471.5),('card','refs',476.5)]
END=485.6
BL=[]
for i,(k,n,t) in enumerate(T0):
    e=T0[i+1][2] if i+1<len(T0) else END
    BL.append(dict(kind=k,name=n,t0=t,t1=e,d=e-t))
if __name__=='__main__':
    for b in BL: print(b['kind'],b['name'],round(b['t0'],2),round(b['d'],2))
