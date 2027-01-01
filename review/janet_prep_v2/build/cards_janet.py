from cards_lib import *
def refs_two(out,lines,fs=25):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    logo(im,85,80)
    spaced(d,185,'RESEARCH REFERENCES',font('Poppins-Medium.ttf',26),GOLD,10)
    rule(d,222,140,(120,100,0),2)
    f=font('Poppins-Regular.ttf',fs); step=int(fs*1.95); y0=290
    for i,t in enumerate(lines):
        col=i//10; row=i%10
        x=70+col*940
        d.text((x,y0+row*step),t,font=f,fill=(225,225,225))
    im.save(out)
def refs_dense(out,lines,fs=21):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    logo(im,105,96)
    spaced(d,205,'RESEARCH REFERENCES',font('Poppins-Medium.ttf',24),GOLD,10)
    rule(d,238,140,(120,100,0),2)
    step=int(fs*1.62); y0=292
    for i,t in enumerate(lines): center(d,y0+i*step,t,font('Poppins-Regular.ttf',fs),(215,215,215))
    im.save(out)
opening('cards/open.png','Janet Jackson','Super Bowl Controversy','HOUSTON AND WASHINGTON  ·  2004 TO 2012',
 [('This film discusses a broadcast indecency case. The exposure moment is never shown.',WHITE),('Viewer discretion is advised.',(150,150,150))])
for i,(l,t) in enumerate([('CHAPTER ONE','The Singer'),('CHAPTER TWO','The Halftime'),('CHAPTER THREE','The Fallout'),('CHAPTER FOUR','The Fine')]):
    chapter(f'cards/ch{i+1}.png',l,t,f'{i+1}  /  4')
closing('cards/close1.png',['It lasted nine-sixteenths of one second.','The case lasted more than eight years.'])
L=['C-SPAN: House hearing on broadcast decency, 11 Feb 2004',
'C-SPAN: House hearing on broadcast decency, 26 Feb 2004',
'C-SPAN: Third Circuit argument, CBS v. FCC, 2007',
'C-SPAN: Third Circuit argument, CBS v. FCC, 2010',
'Super Bowl XXXVIII halftime show, CBS broadcast (re-upload, excerpts)',
'ARTE: The Dressing Down of Janet Jackson (excerpts)',
'Hey Hey It\'s Saturday: Janet Jackson interview, 1995',
'Janet Jackson: The Rhythm Nation Compilation (LaserDisc)',
'Janet Jackson: Damita Jo promotion clips, 2004 to 2005',
'FCC: Notice of Apparent Liability, NAL 04-209 (2004)',
'FCC: Forfeiture Order on the halftime broadcast (2006)',
'Third Circuit: CBS Corp. v. FCC, 535 F.3d 167 (2008)',
'Third Circuit: CBS Corp. v. FCC, 663 F.3d 122 (2011)',
'Public Law 109-235: Broadcast Decency Enforcement Act (2006)',
'SCOTUSblog: Court declines FCC appeal, 29 June 2012',
'Clerk of the House: Roll call 55, 2004',
'ESPN: Super Bowl halftime show fallout',
'Yahoo Sports: Michael Powell interview, 2014',
'PBS NewsHour: Timberlake apology, February 2021',
'Billboard: Janet Jackson chart history']
assert len(L)==20
refs_dense('cards/refs.png',L)
