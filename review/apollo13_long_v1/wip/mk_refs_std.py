import sys
sys.path.insert(0,'/home/claude/lakstruestory-media/review/apollo13_long_v1/wip')
import cards_lib as C
from PIL import Image, ImageDraw
lines=[
 'NASA Film HQ-200, \u201cApollo 13: Houston, We\u2019ve Got a Problem\u201d (JSC-548, National Archives)',
 'NASA/JSC Apollo 13 F.A.C.T.S., Parts B, C and D  |  Press conference with Gene Kranz, part 2',
 'Footage: NASA JSC-500, Apollo 8 \u201cGo for TLI\u201d  |  JSC-790, Apollo 8 Genesis broadcast (sign-off clip)',
 'Footage: NASA Gemini XII mission film (1966)  |  \u201c25 Years of Progress\u201d, ep. 5, \u201cGemini, The Twins\u201d (1983)',
 'NASA Apollo 13 Mission Report and Apollo Flight Journal',
 'Report of the Apollo 13 Review Board, 15 June 1970 (NTRS 20170000913)',
 'NASA Apollo 13 air-ground audio highlights (JSC)  |  NASA photographs (NASA/JSC, National Archives)',
 'Footage, audio and press conference via the Internet Archive and the National Archives.',
]
im=Image.new('RGB',(C.W,C.H),(0,0,0)); d=ImageDraw.Draw(im)
C.logo(im,150,120)
C.spaced(d,300,'RESEARCH REFERENCES',C.font('Poppins-Medium.ttf',26),C.GOLD,10)
C.rule(d,340,140,(120,100,0),2)
n=len(lines); fs=28 if n<=9 else 25; step=fs*1.62; y0=400
mx=0
for i,t in enumerate(lines):
    f=C.font('Poppins-Regular.ttf',fs); mx=max(mx,d.textlength(t,font=f))
    C.center(d,int(y0+i*step),t,f,(215,215,215))
note=['Narration: AI voice. All footage and audio: U.S. government works, public domain.','Music: \u201cFloating Cities\u201d by Kevin MacLeod (incompetech.com), CC BY 4.0.']
for j,nt in enumerate(note):
    C.center(d,int(y0+n*step+40+35*j),nt,C.font('Poppins-Regular.ttf',22),(110,110,110))
print('max line px',mx)
im.save('refs_std.png')
