import json,torch,torchaudio as ta,sys,os
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(2)
m=ChatterboxTurboTTS.from_pretrained(device='cpu'); sr=m.sr
m.prepare_conditionals('/home/claude/production-house/shared/voice/ref_locked/ref_fraser_LOCKED_2026-12-23.wav')
L=json.load(open('lines.json')); sd=int(sys.argv[1]) if len(sys.argv)>1 else 7
only=set(sys.argv[2:])
gap=torch.zeros(1,int(sr*0.45))
for e in L:
    k=e[0]
    if only and k not in only: continue
    if os.path.exists(f'tts/out/{k}.wav') and not only: continue
    pcs=[];times=[];t=0
    for i,s in enumerate(e[1:]):
        cf=f'tts/out/_{k}_{i}.pt'
        if os.path.exists(cf): w=torch.load(cf)
        else:
            torch.manual_seed(sd); w=m.generate(s); torch.save(w,cf)
        d=w.shape[1]/sr
        times.append((round(t,3),round(t+d,3),s)); pcs.append(w); t+=d
        if i<len(e)-2: pcs.append(gap); t+=0.45
    ta.save(f'tts/out/{k}.wav',torch.cat(pcs,1),sr); json.dump(times,open(f'tts/out/{k}.json','w')); print(k,round(t,2),flush=True)
print('DONE')
