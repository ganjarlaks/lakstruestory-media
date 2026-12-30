s=open('shorts_m.py').read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:60]; s=s.replace(a,b,cnt)
rep("import plan_t\n","import plan_t8 as plan_t\n")
rep("def close_card(out):","""def title_card(out):
    W,H=1080,1920; im=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(im)
    SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; tf=ImageFont.truetype(SERIF,76)
    d.text((540,380),'A TRUE STORY',font=pf('Poppins-Medium.ttf',34),fill=(255,212,0),anchor='mm')
    lines=wrap(d,TITLE,tf,940); y=560
    for ln in lines: d.text((540,y),ln,font=tf,fill=(255,255,255),anchor='mt'); y+=92
    d.rectangle((460,y+30,620,y+38),fill=(255,210,0)); im.save(out)
def close_card(out):""")
rep("def sent(key,i):","""_WM=None
def align_words(x,text):
    global _WM
    import difflib,scipy.signal as sg
    from faster_whisper import WhisperModel
    if _WM is None: _WM=WhisperModel('base',device='cpu',compute_type='int8',cpu_threads=1)
    y=sg.resample_poly(x,1,3).astype(np.float32)
    segs,_=_WM.transcribe(y,language='en',beam_size=1,word_timestamps=True)
    aw=[(w.start,w.end,re.sub(r'[^a-z0-9]','',w.word.lower())) for q in segs for w in q.words]
    tw=text.split(); tn=[re.sub(r'[^a-z0-9]','',w.lower()) for w in tw]
    sm=difflib.SequenceMatcher(None,tn,[a[2] for a in aw],autojunk=False)
    st=[None]*len(tw); en=[None]*len(tw)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): st[blk.a+k]=aw[blk.b+k][0]; en[blk.a+k]=aw[blk.b+k][1]
    dur=len(x)/SR; t0=aw[0][0] if aw else 0.0; t1=aw[-1][1] if aw else dur
    i=0
    while i<len(tw):
        if st[i] is None:
            j=i
            while j<len(tw) and st[j] is None: j+=1
            a=en[i-1] if i>0 else t0; b=st[j] if j<len(tw) else t1; n=j-i
            for k in range(n): st[i+k]=a+(b-a)*k/n; en[i+k]=a+(b-a)*(k+1)/n
            i=j
        else: i+=1
    print('ALIGN',text[:40],[(w,round(a,2),round(b,2)) for w,a,b in zip(tw,st,en)])
    return tw,st,en
def sent(key,i):""")
a=s.index("    for s in segs:\n        if not s['cap']: continue"); b=s.index("    caps=[list(c) for c in caps]")
s=s[:a]+"""    for s_ in segs:
        if s_.get('hookcaps'):
            caps+=[(s_['t0']+a_,s_['t0']+b_,t_) for a_,b_,t_ in s_['hookcaps']]; continue
        if not s_['cap']: continue
        tw,st,en=align_words(s_['audio'],s_['cap'])
        c=[]
        for k,w in enumerate(tw):
            c.append(k)
            if len(c)>=3 or w.endswith(('.',',')) or k==len(tw)-1:
                caps.append((s_['t0']+st[c[0]],s_['t0']+en[c[-1]]+0.12,' '.join(tw[q] for q in c))); c=[]
"""+s[b:]
rep("if caps[j+1][0]-caps[j][1]<0.8: caps[j][1]=caps[j+1][0]","if caps[j+1][0]-caps[j][1]<0.45: caps[j][1]=caps[j+1][0]")
rep("segs.append(dict(t0=0.0,d=hd+GAP,shots=hook['shots'],audio=hx,cap=None))","segs.append(dict(t0=0.0,d=hd+GAP,shots=hook['shots'],audio=hx,cap=None,hookcaps=hook.get('caps')))")
rep("    hook_png(f'sk/sh/{name}_hook.png',hook['text'],hook['attr']); static_png(f'sk/sh/{name}_static.png')\n    ins+=['-i',f'sk/sh/{name}_hook.png','-i',f'sk/sh/{name}_static.png']; hi=n; si=n+1; n+=2\n    fc.append(f\"[base][{hi}:v]overlay=0:1360:enable='between(t,0,{hd:.2f})'[b1];[b1][{si}:v]overlay=0:0:enable='lt(t,{card_t:.2f})'[b2]\")",
"    static_png(f'sk/sh/{name}_static.png')\n    ins+=['-i',f'sk/sh/{name}_static.png']; si=n; n+=1\n    fc.append(f\"[base][{si}:v]overlay=0:0:enable='lt(t,{card_t:.2f})'[b2]\")")
rep("card_t=t; T=card_t+3.4","card_t=t; TC=2.0; close_t=card_t+TC; T=close_t+3.4")
rep("ins+=['-loop','1','-framerate','30','-t',f'{T:.3f}','-i','sk/sh/close.png']","ins+=['-loop','1','-framerate','30','-t',f'{T:.3f}','-i','sk/sh/title.png','-loop','1','-framerate','30','-t',f'{T:.3f}','-i','sk/sh/close.png']")
rep("""fc.append(f"[{n}:v]fps=30,setsar=1,format=yuv420p[cardv];[base0][cardv]overlay=0:0:enable='gte(t,{card_t:.3f})'[base]"); n+=1""","""fc.append(f"[{n}:v]fps=30,setsar=1,format=yuv420p[tv];[{n+1}:v]fps=30,setsar=1,format=yuv420p[cardv];[base0][tv]overlay=0:0:enable='between(t,{card_t:.3f},{close_t:.3f})'[bt];[bt][cardv]overlay=0:0:enable='gte(t,{close_t:.3f})'[base]"); n+=2""")
rep("a=int((card_t+0.5)*SR); voice[a:a+len(cl)]+=cl","a=int((close_t+0.5)*SR); voice[a:a+len(cl)]+=cl")
rep("close_card('sk/sh/close.png')","close_card('sk/sh/close.png'); title_card('sk/sh/title.png')")
i=s.index("    A=dict(src='BBG1'"); j=s.index("    for w in sys.argv[1:]:")
s=s[:i]+'''    A=dict(src='VHM1',ss=44.8,dur=5.2,shots=[(('blur','BADIA',520),1)],text='',attr='',caps=[(0.2,2.4,'The goal was with the hand. I shout it with all my soul,'),(2.7,4.9,'but I have to tell you what I think.')])
    partsA=[dict(key='S01',i=1,shots=[(('blur','BBCA',60),1)]),
            dict(key='S05',i=0,shots=[(('blur','FKR',300),1)]),
            dict(key='S06',i=0,shots=[(('blur','FKR',66),1)])]
'''+s[j:]
rep("if w=='B': build","if False: build")
rep("sk/sh/maradona_SHORT_A_v2_1080x1920.mp4","sk/sh/maradona_SHORT_A_v6_1080x1920.mp4")
open('shorts_m6.py','w').write(s)
