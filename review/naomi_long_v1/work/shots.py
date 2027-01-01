R='raw/'
SRC=dict(IN=R+'ina_naomi.mp4',JM=R+'journeyman.mp4',V10=R+'videoplayback10.mp4',CF=R+'cry_freetown.mp4',CS=R+'childsoldiers.mp4',TH=R+'taylor_hague.mp4')
# per-source cleanup crop (removes third-party marks / burned-in subtitles) -> output 16:9 except V10 (4:3 kept, pillar-blurred in build)
FLT={
 'IN':'crop=645:363:105:30',          # drops ina.fr mark (bottom) and pillarbox
 'JM':'crop=1446:810:226:95',          # drops JOURNEYMAN.TV mark (top-left), burned subtitles (bottom), pillarbox
 'CF':'crop=384:216:0:0',              # drops burned subtitles (bottom)
 'CS':'crop=1067:600:106:0',           # drops burned subtitles (bottom)
 'V10':'null',
 'TH':'crop=264:148:70:30',
}
GFX={'G_PRET':'gfx/pret.png','G_TEST':'gfx/test.png','G_VERD':'gfx/verd.png','G_SENT':'gfx/sent.png','G_EXIT':'gfx/exit.png','PH1':'gfx/ph1.jpg','PH2':'gfx/ph2.jpg'}
BL={
'H1':[('IN',122,.5),('IN',502,.5)],
'H2':[('IN',376,.5),('V10',192,.5)],
'H3':[('V10',0,.34),('V10',240,.33),('V10',10,.33)],
'H4':[('IN',332,.5),('V10',100,.5)],
'A1':[('IN',132,1)],
'A2':[('IN',1362,.5),('IN',1190,.5)],
'A3':[('IN',762,.34),('IN',632,.33),('IN',462,.33)],
'A4':[('IN',1292,.5),('G_PRET',0,.5)],
'A5':[('IN',502,.3),('PH1',0,.7)],
'B1':[('JM',290,.5),('JM',325,.5)],
'B2':[('CF',390,.34),('CF',420,.33),('JM',300,.33)],
'B3':[('CF',540,.5),('JM',1150,.5)],
'B4':[('CF',1265,.34),('CF',1410,.33),('CS',2940,.33)],
'B5':[('V10',10,.34),('V10',160,.33),('V10',172,.33)],
'B6':[('CF',270,.34),('CF',300,.33),('CF',420,.33)],
'B7':[('JM',840,.25),('JM',1320,.25),('JM',960,.25),('JM',1640,.25)],
'B8':[('TH',10.3,.6),('JM',335,.4)],
'B9':[('CF',1200,.5),('CF',1170,.5)],
'C1':[('G_PRET',0,.35),('PH2',0,.65)],
'C2':[('PH1',0,.6),('IN',1212,.4)],
'C3':[('V10',190,.5),('V10',245,.5)],
'C4':[('IN',106,.5),('V10',5,.5)],
'C5':[('V10',250,.5),('V10',305,.5)],
'C6':[('G_TEST',0,.35),('IN',1092,.65)],
'C7':[('IN',332,.5),('V10',100,.5)],
'C8':[('IN',1462,.5),('IN',1282,.5)],
'D2b':[('V10',325,.5),('V10',345,.5)],
'D1':[('G_EXIT',0,.45),('CF',300,.55)],
'D2':[('TH',10.3,.3),('V10',30,.35),('V10',70,.35)],
'D3':[('V10',190,.5),('V10',246,.5)],
'D3b':[('IN',372,.5),('IN',612,.5)],
'D4':[('G_TEST',0,.35),('IN',502,.65)],
'D5':[('V10',200,.5),('V10',290,.5)],
'D6':[('V10',256,.5),('V10',412,.5)],
'D7':[('G_VERD',0,.4),('V10',392,.3),('CF',210,.3)],
'D8':[('V10',15,.5),('V10',60,.5)],
'D9':[('V10',360,.5),('V10',372,.5)],
'D10b':[('V10',420,.5),('JM',345,.5)],
'D10':[('G_SENT',0,.4),('V10',380,.3),('V10',430,.3)],
'D11':[('V10',200,.5),('V10',345,.5)],
'D12':[('CF',1410,.34),('CF',1440,.33),('CF',1500,.33)],
}
# original-audio clips (visual + audio from the same window): name -> [(key,start,dur)]
CLIPDEF={
 'CK_RUF':[('V10',37.7,18.4)],
 'CK_KIM':[('V10',164.7,24.6)],
 'CK_MOH':[('V10',80.9,15.5)],
 'CK_LEAD':[('V10',438.8,21.3)],
 'CK_MCK':[('JM',383.3,20.1)],
}
for _n,_w in CLIPDEF.items(): BL[_n]=[(_w[0][0],_w[0][1],1)]
