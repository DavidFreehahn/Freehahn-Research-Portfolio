import sys, pickle, itertools, numpy as np
sys.path.insert(0,'.')
from ring import *
from hsearch import Rmat, Lmat, quat
sh=pickle.load(open('shells.pkl','rb'))
def null2(M):
    M=(np.asarray(M)%2).astype(np.uint8).copy(); r=0; piv=[]
    rows,cols=M.shape
    for c in range(cols):
        p=next((i for i in range(r,rows) if M[i,c]),None)
        if p is None: continue
        M[[r,p]]=M[[p,r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        piv.append(c); r+=1
    out=[]
    for f in [c for c in range(cols) if c not in piv]:
        v=np.zeros(cols,dtype=np.int64); v[f]=1
        for i,p in enumerate(piv): v[p]=M[i,f]
        out.append(v)
    return np.array(out)
W4=1<<np.arange(4)
def labels(P,X): return ((X@P.T)%2)@W4
class IcoLeech:
    def __init__(s,side,hc):
        M=Rmat if side=='R' else Lmat
        hb=coords(qconj(quat(hc)))
        s.Ps=null2(M(hc)); s.Psb=null2(M(hb))
        s.side=side; s.hc=hc
        s.lab={n:(labels(s.Ps,sh[n]),labels(s.Psb,sh[n])) for n in sh}
    def roots(s):
        cnt=0
        u4,v4=s.lab[4]; cnt+=3*int(((u4==0)&(v4==0)).sum())
        u2,v2=s.lab[2]
        m=(u2==0)
        # pairs in slots (p,q), third zero: u(x)=u(y)=0, v(x)=v(y)
        vv=v2[m]; c=np.bincount(vv,minlength=16); cnt+=3*int((c*c).sum())
        return cnt
if __name__=='__main__':
    res=pickle.load(open('hpol.pkl','rb'))
    out={}
    for side,c,q in res:
        L=IcoLeech(side,c); r=L.roots()
        out.setdefault((side,r),[]).append((c,q))
    for k,v in sorted(out.items()): print(k,len(v))
    pickle.dump(out,open('icoleech.pkl','wb'))
