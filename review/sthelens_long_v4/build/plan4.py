import json,sys
sys.path.insert(0,'/home/claude/w4')
from tl import T0,END
F=0.2
V3='/home/claude/lakstruestory-media/review/sthelens_long_v3/sthelens_long_v3_1080p.mp4'
S='/home/claude/w4/src/'
SRC={'U':S+'U13504.mpeg','N':S+'NR13364.mpeg','NR':S+'NR13364.mpeg','KP':S+'KEEPER.mp4','KS':S+'KSPS.mp4','KM':S+'CAP1413.mp4','CF':S+'COLFAX.mp4'}
SH=json.load(open('/home/claude/w4/build/sh_plan.json'))
# --- v4 replacements: real footage instead of own graphics ---
M=lambda k,s,l,g=None:["M",k,s,l]+([g] if g else [])
SH['A1']=[M('N',503.0,3.8),M('U',160.5,2.8),M('N',216.5,3.0)]
SH['A2']=[M('N',48.0,2.8),["P",'portrait_close',4.6],M('N',56.0,3.2)]
SH['A3']=[M('U',80.0,3.9),M('N',208.0,3.8),M('N',168.0,3.8)]
SH['B3']=[M('N',256.0,3.4),M('N',260.0,2.2),M('N',264.0,2.4),M('U',320.0,2.6)]
SH['C4']=[M('N',405.0,3.8),M('N',1090.0,3.8),M('N',1096.5,3.3)]
SH['D3']=[M('N',650.0,3.6),M('N',736.0,3.4),M('U',576.0,3.2),M('N',1152.0,3.4),M('N',704.0,2.8),M('N',1040.0,2.9)]
SH['H3']=[["P",'portrait',5.5],["M","U",365,4],["M","U",395,3.5]]
SH['C7']=[["P",'portrait',5.5]]
SH['CARTERPIC']=[M('N',1160.0,4.6),M('U',790.0,5.0),M('N',912.0,5.0)]
CLIPS={'JOHN':('U',268.1,45.4),'RADIO':('U',688.5,30.0),'PORCH':('KM',1327.7,23.8),'RANGER':('U',1129.3,10.7)}
# blocks
BL=[]
for i,(k,n,t) in enumerate(T0):
    e=T0[i+1][2] if i+1<len(T0) else END
    BL.append(dict(i=i,kind=k,name=n,t0=t,d=e-t))
def cuts():
    out=[]
    for b in BL:
        i=b['i']
        s=b['t0'] if (b['kind']=='card' or i==0) else b['t0']-F
        out.append(s)
    out.append(END)
    return out
