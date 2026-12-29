import cards_lib as C
C.opening('cards/open.png','Jim Lovell','Apollo 13 Mission','CLEVELAND, HOUSTON AND THE MOON  \u00b7  1928 TO 2025',
 [('This film contains real recordings of a spacecraft emergency.',C.WHITE),('Original NASA film and radio audio, 1966 to 1970.',(150,150,150))],ws=33,wstep=50,wy=895)
for i,(l,t) in enumerate([('CHAPTER ONE','The Navy Pilot'),('CHAPTER TWO','Apollo 13'),('CHAPTER THREE','The Lifeboat'),('CHAPTER FOUR','Home')]):
    C.chapter(f'cards/ch{i+1}.png',l,t,f'{i+1}  /  4')
C.closing('cards/close1.png',['He never reached the Moon\u2019s surface,','but he brought three men home.'])
