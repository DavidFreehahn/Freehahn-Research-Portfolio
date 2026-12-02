import os, sys, itertools, time, pickle
import numpy as np
from fractions import Fraction as F
sys.argv=['x']
TENSOR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','scripts','octoleech_tensor.py')
src=open(TENSOR).read()
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('VEC = [[F(0)] * 8] + ROOTS + NORM4')])
from count6 import norm6
d=np.load('lam.npz'); Bz=d['Bz']; BinvD=d['BinvD']; D=int(d['D']); G=d['G']
I24=np.eye(24,dtype=np.int64)
h=F(1,2)
ops={}
for signs in itertools.product((1,-1),repeat=7):
    t=[-h]+[h*e for e in signs]
    for side in ('R','L'):
        imgs=[om(b,t) if side=='R' else om(t,b) for b in BASIS]
        if all(inL(v) for v in imgs):
            ops[(side,signs)]=np.array([coords(v) for v in imgs],dtype=np.int64)
keys=list(ops)
PsA=np.array(Ps,dtype=np.int64); PsbA=np.array(Psb,dtype=np.int64)
W=1<<np.arange(4)
def sig(k,slot):
    X=Bz[:,8*slot:8*slot+8]@ops[k]              # 24 x 8: slot-j images of the basis
    u=((X@PsA.T)%2)@W; v=((X@PsbA.T)%2)@W
    return tuple(u.tolist()), tuple(v.tolist())
S=[{k:sig(k,j) for k in keys} for j in range(3)]
# slot-3 lookup by (u-signature, v-signature)
look={}
for k in keys: look.setdefault(S[2][k],[]).append(k)
cands=[]
for k1 in keys:
    u1,v1=S[0][k1]
    for k2 in keys:
        u2,v2=S[1][k2]
        if u1!=u2: continue
        need=(u1,tuple(a^b for a,b in zip(v1,v2)))
        for k3 in look.get(need,[]): cands.append((k1,k2,k3))
print('ops',len(keys),' Lambda_O-preserving triples:',len(cands))
def toLam(k1,k2,k3):
    Bl=np.zeros((24,24),dtype=np.int64)
    for j,k in enumerate((k1,k2,k3)): Bl[8*j:8*j+8,8*j:8*j+8]=ops[k]
    AD=Bz@Bl@BinvD; assert not (AD%D).any(); return AD//D
t=time.time(); res={}
for c in cands:
    A=toLam(*c)
    assert not (A@A+A+2*I24).any() and (A@G@A.T==2*G).all()
    r=norm6(A); res.setdefault(r[0] if r else None,[]).append(c)
print(f'{time.time()-t:.0f}s')
for k,v in sorted(res.items(),key=lambda kv:(kv[0] is None, kv[0] or 0)):
    print('norm-6 count',k,':',len(v),' e.g.',v[0])
pickle.dump((res,{k:ops[k] for k in keys}),open('search2.pkl','wb'))
