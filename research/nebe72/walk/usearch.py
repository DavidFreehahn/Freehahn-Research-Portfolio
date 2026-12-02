import sys
ARGV=list(sys.argv)
import sys, random, time, pickle, numpy as np
sys.path.insert(0,'.')
from ucode import *
from walk_run import norm6_of, NEBE
from walk import F
d=np.load('lam.npz'); BinvD=d['BinvD']
def to_lamO(B):
    XO=np.array(B,dtype=np.int64)@BinvD
    return [[F(int(x),2) for x in r] for r in XO]
seed=int(ARGV[1]); N=int(ARGV[2]); dims=[int(x) for x in ARGV[3].split(',')] if len(ARGV)>3 else [6]
rnd=random.Random(seed); t0=time.time(); stats={}; found=[]
for it in range(N):
    k=rnd.choice(dims)
    gens=[rnd.randrange(1,4096) for _ in range(k)]
    tU,S=span_table(gens)
    if len(S)!=2**k: continue
    tV=dual(S)
    r=roots(tU,tV)
    if r: stats['roots']=stats.get('roots',0)+1; continue
    X=to_lamO(basis_from(tU,tV))
    c,err=norm6_of(X); tag=NEBE.get(c,('?',c,err))
    stats[tag]=stats.get(tag,0)+1
    print(f'it {it}: dim U={k} LEECH -> structure {tag} ({time.time()-t0:.0f}s)',flush=True)
    if c==0: found.append(sorted(S)); pickle.dump(found,open(f'U_struct1_{seed}.pkl','wb'))
print(stats, f'{time.time()-t0:.0f}s')
