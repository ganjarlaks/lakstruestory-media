import cards_lib as C
C.opening('cards/open.png','Jim Lovell','Apollo 13 Mission','CLEVELAND, HOUSTON AND THE MOON  \u00b7  1928 TO 2025',
 [('This film contains real recordings of a spacecraft emergency.',C.WHITE),('Original NASA film and radio audio, 1966 to 1970.',(150,150,150))],ws=33,wstep=50,wy=895)
for i,(l,t) in enumerate([('CHAPTER ONE','The Navy Pilot'),('CHAPTER TWO','Apollo 13'),('CHAPTER THREE','The Lifeboat'),('CHAPTER FOUR','Home')]):
    C.chapter(f'cards/ch{i+1}.png',l,t,f'{i+1}  /  4')
C.closing('cards/close1.png',['He never reached the Moon\u2019s surface,','but he brought three men home.'])
lines=['NASA Film HQ-200, "Apollo 13: Houston, We\u2019ve Got a Problem" (JSC-548, NARA)',
 'NASA/JSC Apollo 13 F.A.C.T.S., Part B: crew onboard film',
 'NASA/JSC Apollo 13 F.A.C.T.S., Part C: recovery and splashdown',
 'NASA/JSC Apollo 13 F.A.C.T.S., Part D: crew press conference',
 'NASA Gemini XII mission film, 1966',
 'NASA JSC-790, Apollo 8 Genesis reading, 1968',
 'NASA JSC-500, Apollo 8 "Go for TLI", and crew departure film',
 'NASA, "25 Years of Progress", ep. 5, "Gemini, The Twins", 1983',
 'NASA Apollo 13 Mission Report and Apollo Flight Journal',
 'Report of the Apollo 13 Review Board, 15 June 1970 (NTRS 20170000913)',
 'NASA Apollo 13 air-ground audio highlights (JSC)',
 'NASA photographs (National Archives and NASA Image Library)']
C.refs2('cards/refs.png',lines,['All footage and audio: U.S. government works, public domain.','Music: "Floating Cities" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0.'])
