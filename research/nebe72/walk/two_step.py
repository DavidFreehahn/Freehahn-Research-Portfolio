import sys
ARGV=list(sys.argv)
import random, time, pickle, itertools, numpy as np
sys.path.insert(0,'.')
from walk import *
from walk_run import norm6_of, NEBE
from walk_target import build, killing
def one_step(X, rnd):
    """random A-stable 2-neighbour; also return the defining vector v (X-coordinates)"""
    Gi=toint(gram(X)); Ai=toint(act(X)); Ginv=np.round(np.linalg.inv(Gi)).astype(np.int64)
    for _ in range(400):
        lam=rnd.randint(0,1)
        E=null2((Ai-lam*np.eye(24,dtype=np.int64))%2)
        w=(np.array([rnd.randint(0,1) for _ in range(len(E))])@E)%2
        if not w.any(): continue
        v=(Ginv@w)%2
        if int(v@Gi@v)%4: continue
        if int(v@Gi@v)%8:
            j=next(j for j in range(24) if (Gi@v)[j]%2); v[j]+=2
        Y=build(X,Gi,v)
        if Y is not None: return Y, v
    return None, None
if __name__=="__main__":
    seed=int(ARGV[1]); N=int(ARGV[2])
    rnd=random.Random(seed)
    X0=[[F(int(i==j)) for j in range(24)] for i in range(24)]
    seen={}; t0=time.time(); hits=[]
    for it in range(N):
        Y,v1=one_step(X0,rnd)
        if Y is None: continue
        if len(short(Y,2))==0:
            Z=Y; v2=None
        else:
            ks=killing(Y,rnd,limit=4)
            ks=[K for K in ks if len(short(K,2))==0]
            if not ks: continue
            Z=rnd.choice(ks); v2='k'
        c,err=norm6_of(Z); tag=NEBE.get(c,'?'); seen[tag]=seen.get(tag,0)+1
        print(f'it {it}: distance-2 Leech -> structure {tag} ({time.time()-t0:.0f}s)',flush=True)
        if c==0:
            hits.append((v1,Y,Z)); pickle.dump(hits,open(f'twostep_struct1_{seed}.pkl','wb')); print('FOUND structure 1 at distance 2',flush=True); break
    print('seen',seen,flush=True)
    