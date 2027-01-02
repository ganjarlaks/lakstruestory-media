from cards_lib import *
opening('cards/open.png','Naomi Campbell','The Blood Diamond','PRETORIA, SIERRA LEONE AND THE HAGUE  ·  1997 TO 2013',
 [('This film discusses war crimes, mutilation and the use of child soldiers. No graphic imagery is shown.',WHITE),('Viewer discretion is advised.',(150,150,150))])
for i,(l,t) in enumerate([('CHAPTER ONE','The Supermodel'),('CHAPTER TWO','The War'),('CHAPTER THREE','The Dinner'),('CHAPTER FOUR','The Verdict')]):
    chapter(f'cards/ch{i+1}.png',l,t,f'{i+1}  /  4')
closing('cards/close1.png',['A pouch of pebbles.','A court weighing a war.'])
L=['INA: Naomi Campbell interview on French television (Thierry Ardisson)',
"Journeyman Pictures: The Mercenaries Profiting From Sierra Leone's Civil War (2000)",
'Documentary: Cry Freetown (Internet Archive)',
'EuropeAid: Blood diamonds, the international response (2004)',
'The Global Report: Charles Taylor at the Special Court',
'AP via Washington Times: the 1997 South Africa dinner (6 Aug 2010)',
'Al Jazeera: Campbell, White and Farrow testimony (Aug 2010)',
'Special Court for Sierra Leone: judgement press release (26 Apr 2012)',
'Human Rights Watch: Prosecutor v. Charles Taylor chronology',
'Open Society Justice Initiative and IJ Monitor: the Taylor trial',
'The Irish Times: Taylor appeal (27 Sep 2013)',
'Daily Maverick: Campbell and Ractliffe reports (2010, 2011)',
'TheJournal.ie: Taylor verdict and Campbell (26 Apr 2012)',
'Sowetan: Mandela man quits over Naomi diamonds (19 Aug 2010)',
'Biography.com: Naomi Campbell',
'The Irish Times: Ex-charity head cleared of diamond charge (16 Jun 2011)',
'NZ Herald: The testimonies of Campbell, White and Farrow',
'London Review of Books: Dirty-looking stones (Aug 2010)',
'Kimberley Process: official website (kimberleyprocess.com)',
'Wikipedia: Sierra Leone Civil War; Charles Taylor; Kimberley Process; Naomi Campbell']
refs('cards/refs.png',L,[],nsize=22)
# graphic cards (dateline / testimony / verdict), same palette as templates
def gcard(out,label,big,sub,ws=96):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    spaced(d,400,label,font('Poppins-Medium.ttf',30),GOLD,12)
    rule(d,450,140,GOLD,3)
    center(d,560,big,font('Lora-Variable.ttf',ws,'Bold'),WHITE)
    center(d,690,sub,font('Poppins-Regular.ttf',34),(170,170,170))
    im.save(out)
gcard('gfx/pret.png','DATELINE','Pretoria, 26 September 1997','A charity dinner at the presidential residence')
gcard('gfx/test.png','TESTIMONY','The Hague, 5 to 10 August 2010','Campbell, White and Farrow give evidence. Accounts are attributed.',ws=84)
gcard('gfx/verd.png','VERDICT','26 April 2012','Taylor convicted on all eleven counts')
gcard('gfx/sent.png','SENTENCE','30 May 2012','Fifty years. Upheld on appeal, 26 September 2013.')
gcard('gfx/exit.png','DATELINE','11 August 2003','Taylor resigns and leaves Liberia for Nigeria')
# photo crops (owner-supplied photo)
ph=Image.open('/home/claude/lakstruestory-media/assets/story_photos/naomi_campbell.jpg').convert('RGB')
def crop169(box,out):
    x0,y0,x1,y1=box; im=ph.crop(box).resize((2560,1440),Image.LANCZOS); im.save(out,quality=92)
crop169((0,800,2560,2240),'gfx/ph1.jpg')
crop169((300,1100,2100,2112),'gfx/ph2.jpg')
