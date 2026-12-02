import sys, pickle, numpy as np
sys.path.insert(0,'.')
from ring import *
sh=pickle.load(open('shells.pkl','rb'))
MULn=np.array(MUL,dtype=np.int64)            # MUL[i][j][k]
def quat(c): # coords -> quaternion
    q=(Z0,Z0,Z0,Z0)
    for ci,b in zip(c,BASIS):
        if ci: q=qadd(q,tuple(R5(ci)*x for x in b))
    return q
def Rmat(c):  # matrix of x -> x*h (rows: b_i h) in coords
    return np.einsum('j,ijk->ik',np.array(c,dtype=np.int64),MULn)
def Lmat(c):  # x -> h*x
    return np.einsum('i,ijk->jk',np.array(c,dtype=np.int64),MULn)
def rank2(M):
    M=(M%2).astype(np.uint8).copy(); r=0
    for c in range(M.shape[1]):
        p=next((i for i in range(r,M.shape[0]) if M[i,c]),None)
        if p is None: continue
        M[[r,p]]=M[[p,r]]
        for i in range(M.shape[0]):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
    return r
H=[]
for c in sh[4]:
    q=quat(c); n=qnorm(q)
    if n==R5(2): H.append((tuple(int(x) for x in c),q))
print('elements of reduced norm exactly 2:', len(H))
res=[]
for c,q in H:
    cb=coords(qconj(q))
    for side,M in (('R',Rmat),('L',Lmat)):
        r1,r2,r12=rank2(M(c)),rank2(M(cb)),rank2(np.vstack([M(c),M(cb)]))
        if (r1,r2,r12)==(4,4,8): res.append((side,c,q))
print('polarising (h, h-bar) pairs: R side', sum(1 for r in res if r[0]=='R'), ' L side', sum(1 for r in res if r[0]=='L'))
tr={}
for side,c,q in res: tr.setdefault((side,repr(q[0])),0); tr[(side,repr(q[0]))]+=1
print('real parts of polarising h:', tr)
pickle.dump(res,open('hpol.pkl','wb'))
