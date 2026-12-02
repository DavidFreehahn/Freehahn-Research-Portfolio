import sys, random, time, pickle, itertools
import numpy as np
sys.path.insert(0,'.')
from walk import *
from walk_run import norm6_of, NEBE
def build(X,Gi,v):
    f=(Gi@v)%2; j0=next(j for j in range(24) if f[j])
    gens=[]
    for i in range(24):
        e=np.zeros(24,dtype=np.int64); e[i]=2
        if f[i]==0: gens.append(e)
        elif i!=j0: e2=e.copy(); e2[j0]+=2; gens.append(e2)
    e=np.zeros(24,dtype=np.int64); e[j0]=4; gens.append(e); gens.append(v)
    Xn=mm([[F(int(x),2) for x in r] for r in hnf(gens)],X)
    if not isint(gram(Xn)) or not isint(act(Xn)): return None
    return Xn
def killing(X, rnd, limit=40):
    """A-stable 2-neighbours whose defining class has odd product with every root (so all roots die)."""
    Gi=toint(gram(X)); Ai=toint(act(X)); Ginv=np.round(np.linalg.inv(Gi)).astype(np.int64)
    R=short(X,2); R=np.vstack([R,-R]) if len(R) else R
    out=[]
    for lam in (0,1):
        E=null2((Ai-lam*np.eye(24,dtype=np.int64))%2)
        k=len(E)
        W=(np.array(list(itertools.product((0,1),repeat=k)),dtype=np.int64)@E)%2   # all 2^k vectors
        W=W[W.any(axis=1)]
        if len(R):
            ok=((R@W.T)%2==1).all(axis=0); W=W[ok]
        V=(W@Ginv.T)%2
        iso=(np.einsum('ij,jk,ik->i',V,Gi,V)%4==0); V=V[iso]
        idx=list(range(len(V))); rnd.shuffle(idx)
        for i in idx[:limit]:
            v=V[i].copy()
            if int(v@Gi@v)%8:
                j=next(j for j in range(24) if (Gi@v)[j]%2); v[j]+=2
            Y=build(X,Gi,v)
            if Y is not None: out.append(Y)
    return out
if __name__=='__main__':
    seed=int(sys.argv[1]); steps=int(sys.argv[2])
    rnd=random.Random(seed)
    X=[[F(int(i==j)) for j in range(24)] for i in range(24)]
    seen={}; t0=time.time()
    for step in range(steps):
        roots=len(short(X,2))
        if roots==0:
            Y=neighbour(X,rnd)            # leave the Leech node
        else:
            cands=killing(X,rnd,limit=8)
            leech=[Y for Y in cands if len(short(Y,2))==0]
            pool=leech if leech else cands
            if not pool: Y=neighbour(X,rnd)
            else: Y=rnd.choice(pool)
        if Y is None: continue
        X=lll(Y)
        r=len(short(X,2))
        if r==0:
            c,err=norm6_of(X); tag=NEBE.get(c,'?'); seen[tag]=seen.get(tag,0)+1
            print(f'step {step}: LEECH norm6={c} -> structure {tag} ({time.time()-t0:.0f}s)',flush=True)
            if c==0:
                pickle.dump(X,open(f'structure1_X_{seed}.pkl','wb')); print('FOUND structure no. 1',flush=True); break
        else:
            print(f'step {step}: roots {2*r} ({time.time()-t0:.0f}s)',flush=True)
    print('seed',seed,'Leech structures seen:',seen)
