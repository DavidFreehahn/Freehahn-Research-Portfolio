import sys, itertools, numpy as np, pickle
sys.path.insert(0,'.')
from ring import *
from lll import lll_gram
T=lll_gram([[int(g) for g in r] for r in GRAM])
Tn=np.array(T,dtype=np.int64)
G0=np.array([[int(g) for g in r] for r in GRAM],dtype=np.int64)
G=Tn@G0@Tn.T
R=4
tail=np.array(list(itertools.product(range(-R,R+1),repeat=6)),dtype=np.int64)
out={n:[] for n in (2,4,6,8)}
for a in range(-R,R+1):
    for b in range(-R,R+1):
        pts=np.hstack([np.full((len(tail),1),a),np.full((len(tail),1),b),tail])
        nrm=np.einsum('ij,jk,ik->i',pts,G,pts)
        for n in out: out[n].append(pts[nrm==n])
sh={n:np.vstack(v)@Tn for n,v in out.items()}
print({n:len(v) for n,v in sh.items()})
pickle.dump(sh,open('shells.pkl','wb'))
