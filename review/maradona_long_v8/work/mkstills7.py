import sys
from mkstill import make
I='v5/img/c_'
J={ 'st_italy':(I+'Maradona_1986_vs_italy.jpg',14.0,'in'),
 'st_goal2b':(I+'../c_goal_clean.jpg'.replace('c_../',''),6.2,'in'),
 'st_goal2c':('v5/img/c_goal_clean.jpg',12.6,'out'),
 'st_cupb1':(I+'Maradona_cup_azteca.jpg',4.4,'in'),
 'st_cupc1':(I+'Maradona-Mundial_86_con_la_copa.JPG',4.4,'in'),
 'st_stadio':(I+'Stadio_Maradona_Serie_A.jpg',5.6,'in'),
 'st_rum':(I+'Maradona_and_Rummenigge.jpg',8.2,'in'),
 'st_cupc2':(I+'Maradona-Mundial_86_con_la_copa.JPG',8.2,'out'),
 'st_cupb2':(I+'Maradona_cup_azteca.jpg',8.2,'out'),
 'st_boca':(I+'Maradona_presentacion_bombonera.jpg',3.2,'in'),
 'st_barca':(I+'Maradona_v_realmadrid.jpg',3.2,'in'),
 'st_napoli':(I+'Maradona_entrenando_napoli.jpg',3.2,'in'),
 'st_team87':(I+'Napoli_calcio_team_champion_1987.jpg',4.2,'in'),
 'st_platini':(I+'Maradona_platini_napoli_juventus.jpg',4.2,'in')}
J['st_pat']=(I+'Maradona_pateando_v_inglaterra.jpg',6.4,'in')
J['st_goal2b']=('v5/img/c_goal_clean.jpg',6.2,'in')
for k,(img,d,m) in J.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    print(k,make(f'gfx7/{k}.mp4',img,d,[],m),flush=True)
