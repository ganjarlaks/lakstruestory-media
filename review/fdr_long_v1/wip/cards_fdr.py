from cards_lib import *
opening('cards/open.png','Franklin D. Roosevelt','The Pearl Harbor Story','HAWAII AND WASHINGTON  ·  1941',
 [('This film includes wartime footage of war damage and of wounded people.',WHITE),('Viewer discretion is advised.',(150,150,150))])
for i,(l,t) in enumerate([('CHAPTER ONE','The President'),('CHAPTER TWO','The Road To Hawaii'),('CHAPTER THREE','Infamy'),('CHAPTER FOUR','The War He Led')]):
    chapter(f'cards/ch{i+1}.png',l,t,f'{i+1}  /  4')
closing('cards/close1.png',['One Sunday morning.','Six minutes in front of Congress.'])
