import sys, pickle, itertools, numpy as np
sys.path.insert(0,'.')
from walk import *
from walk_run import norm6_of
d=np.load('lam.npz'); Bz=d['Bz']; G=toint(G0); A=toint(A0)
path=pickle.load(open(sys.argv[1],'rb')); Z=path[-1]
Z4=toint([[4*x for x in r] for r in Z])
half=short(Z,4); Y4=half@Z4                     # 4y, Lambda_O coordinates
order4=((2*Y4)%4).any(axis=1)                   # y has order 4 modulo Lambda_O
Y4=Y4[order4]; YL4=Y4@Bz                        # 4y in L^3 coordinates
h=np.abs(YL4).max(axis=1)+0.01*np.abs(YL4).sum(axis=1)
order=np.argsort(h)
def indep(a,b):
    for x in range(4):
        for y in range(4):
            if (x,y)!=(0,0) and not ((x*a+y*b)%4).any(): return False
    return True
cand=order[:400]
pair=None
for i,j in itertools.combinations(cand,2):
    if indep(Y4[i],Y4[j]): pair=(i,j); break
i,j=pair
y1,y2=Y4[i],Y4[j]
print('4*y1 in L^3:',YL4[i].tolist()); print('4*y2 in L^3:',YL4[j].tolist())
# rebuild: K = {x in Lambda_O : B(x,y1), B(x,y2) in Z}; Lambda'' = K + Z y1 + Z y2
c1=(G@y1)%4; c2=(G@y2)%4                         # 4*B(e_i, y)
gens=[[int(c1[k]),int(c2[k])]+[int(k==m) for m in range(24)] for k in range(24)]+[[4,0]+[0]*24,[0,4]+[0]*24]
H=hnf(gens); K=[r[2:] for r in H if r[0]==0 and r[1]==0]
assert len(K)==24
S=hnf([[4*x for x in r] for r in K]+[list(map(int,y1)),list(map(int,y2))])
Y=[[F(x,4) for x in r] for r in S]
Gy=gram(Y)
print('rebuilt lattice: rank',len(Y),' even integral',isint(Gy) and all(Gy[k][k]%2==0 for k in range(24)),
      ' det', round(np.linalg.det(np.array([[float(x) for x in r] for r in Gy]))), ' s-stable', isint(act(Y)))
Yl=lll(Y)
print('roots:', len(short(Yl,2)))
c,_=norm6_of(Yl); print('norm-6 vectors of Barnes (x) (Lambda\'\', R_s):', c)
pickle.dump((y1,y2,YL4[i],YL4[j],Y),open('struct1_twovec.pkl','wb'))
