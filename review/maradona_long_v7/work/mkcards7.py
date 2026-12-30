import cards_lib as C
from cards_lib import *
def refs2(out,title,lines,note,fs=36):
    im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
    logo(im,130,110)
    spaced(d,265,title,font('Poppins-Medium.ttf',28),GOLD,10)
    rule(d,305,140,(120,100,0),2)
    step=fs*1.62; y0=385
    for i,t in enumerate(lines): center(d,int(y0+i*step),t,font('Poppins-Regular.ttf',fs),(225,225,225))
    yn=int(y0+len(lines)*step+36)
    for j,nt in enumerate(note): center(d,int(yn+32*1.55*j),nt,font('Poppins-Regular.ttf',28),(150,150,150))
    im.save(out)
C.opening('cards/open.png','Diego Maradona','The Hand Of God','MEXICO CITY  \u00b7  22 JUNE 1986',
 [("The film includes archive news footage of the Falklands War and news reports on Maradona's death.",C.WHITE),('Viewer discretion is advised.',(150,150,150))],ws=33,wstep=54,wy=922)
C.closing('cards/close1.png',['A handball, and a masterpiece.','Both are in the record.'])
refs2('cards/refs1.png','RESEARCH REFERENCES  \u00b7  1 / 2',[
 'BBC, World Cup Classics: England v Argentina, and the final, 1986',
 'BBC Archive: Lineker meets Maradona  \u00b7  BBC studio: Robson, Keegan',
 'Argentine radio call by V\u00edctor Hugo Morales, 1986',
 'NOS (Dutch TV): two reports on Maradona, November 2020',
 'RTVE interview, 1982  \u00b7  Badia y Cia (Argentine TV), 1987',
 'FIFA Player of the Century gala, 2000',
 'Falklands War: 1982 archive film  \u00b7  \u201cFalklands War (1982)\u201d',
 '\u201cTwentieth Century Battlefields: The Falklands War\u201d'],
 ['Footage via the Internet Archive.','Captions on foreign-language clips are translated by the channel.'],fs=34)
refs2('cards/refs2.png','RESEARCH REFERENCES  \u00b7  2 / 2',[
 'Photographs: El Gr\u00e1fico archive, Carlo Fumagalli, N\u00e9stor Chprintzer,',
 'via Wikimedia Commons',
 'FourFourTwo: Ali Bin Nasser interview, 15 November 2022',
 'MercoPress: Peter Shilton on the apology, 2 February 2008',
 "Sotheby's: sale of the 1986 shirt, 4 May 2022",
 'Diego Maradona, Yo soy el Diego, 2000'],
 ['Narration is an AI voice. Music: \u201cRising Tide\u201d, Kevin MacLeod, CC BY 4.0.','The full list with links is in the description.'],fs=38)
