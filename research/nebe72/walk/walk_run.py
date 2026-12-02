import sys, random, time, pickle, numpy as np
sys.path.insert(0,'.')
from walk import *
I24=np.eye(24,dtype=np.int64)
def norm6_of(X):
    half=short(X,4)
    if len(half)!=98280: return None, len(half)
    C=np.vstack([half,-half])
    A=toint(act(X)); Ab=-I24-A
    def lab(M):
        P=null2(M); bits=(C@P.T)%2
        return bits@(1<<np.arange(bits.shape[1],dtype=np.int64)), P.shape[0]
    u,ku=lab(A); v,kv=lab(Ab)
    if ku!=12 or kv!=12: return None,(ku,kv)
    order=np.argsort(u,kind='stable'); u=u[order]; v=v[order]
    total=0
    for gu,gv in zip(np.split(u,np.flatnonzero(np.diff(u))+1),np.split(v,np.flatnonzero(np.diff(u))+1)):
        if gu[0]==0: return None,'min vector in Lambda A'
        cnt=np.bincount(gv,minlength=4096); total+=int(cnt[(gv[:,None]^gv[None,:]).ravel()].sum())
    return total, None
NEBE={0:1, 40320:2, 104832:3, 201600:'4/5', 354816:6, 612864:7, 1008000:8, 2419200:9}
if __name__=="__main__":
    rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    X=[[F(int(i==j)) for j in range(24)] for i in range(24)]
    seen={}; t0=time.time()
    for step in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
        Y=neighbour(X,rnd)
        if Y is None: print('no neighbour'); continue
        X=Y
        r=len(short(X,2))
        if r==0:
            c,err=norm6_of(X)
            tag=NEBE.get(c,'?')
            seen[tag]=seen.get(tag,0)+1
            print(f'step {step}: LEECH  norm6={c} -> structure {tag}  ({time.time()-t0:.0f}s)',flush=True)
            if c==0:
                pickle.dump(X,open('structure1_X.pkl','wb')); print('FOUND structure no. 1'); break
        else:
            print(f'step {step}: roots {2*r}  ({time.time()-t0:.0f}s)',flush=True)
    print('Leech structures seen:',seen)
    