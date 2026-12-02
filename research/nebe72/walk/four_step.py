import sys
ARGV=list(sys.argv)
import random, time, pickle, numpy as np
sys.path.insert(0,'.')
from walk import *
from walk_run import norm6_of, NEBE
from walk_target import killing
from two_step import one_step
def hop(X,rnd):
    """two neighbour steps ending at a Leech lattice"""
    for _ in range(20):
        Y,v=one_step(X,rnd)
        if Y is None: continue
        if len(short(Y,2))==0: return Y
        ks=[K for K in killing(Y,rnd,limit=4) if len(short(K,2))==0]
        if ks: return rnd.choice(ks)
    return None
seed=int(ARGV[1]); N=int(ARGV[2]); depth=int(ARGV[3])
rnd=random.Random(seed); t0=time.time(); seen={}
X0=[[F(int(i==j)) for j in range(24)] for i in range(24)]
for it in range(N):
    path=[X0]; ok=True
    for dpt in range(depth):
        Z=hop(path[-1],rnd)
        if Z is None: ok=False; break
        path.append(Z)
    if not ok: continue
    c,err=norm6_of(path[-1]); tag=NEBE.get(c,'?'); seen[tag]=seen.get(tag,0)+1
    print(f'it {it}: distance-{2*depth} Leech -> structure {tag} ({time.time()-t0:.0f}s)',flush=True)
    if c==0:
        pickle.dump(path,open(f'path_struct1_d{2*depth}_{seed}.pkl','wb')); print('FOUND',flush=True); break
print('seen',seen,flush=True)
