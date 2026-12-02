import sys, pickle, itertools, io, contextlib, numpy as np
from fractions import Fraction as F
sys.path.insert(0,'.')
from walk import *
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','scripts','octoleech_tensor.py')).read()
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('# ---------------- 27.2')])
BAS=np.array([[F(c) for c in b] for b in BASIS],dtype=object)
d=np.load('lam.npz'); Bz=d['Bz']; G=toint(G0)
path=pickle.load(open('path_struct1_d4_31.pkl','rb')); Z=path[-1]
Z4=toint([[4*x for x in r] for r in Z]); half=short(Z,4); Y4=half@Z4
Y4=Y4[((2*Y4)%4).any(axis=1)]; YL4=Y4@Bz
def octo(yl4):   # octonion triple (8 real coords per slot) of y = yl4/4 in BASIS coords
    out=[]
    for k in range(3):
        c=yl4[8*k:8*k+8]
        out.append([sum(F(int(c[i]),4)*BAS[i][j] for i in range(8)) for j in range(8)])
    return out
def score(t):
    den=max(x.denominator for s in t for x in s); nz=sum(1 for s in t for x in s if x!=0)
    return (den, nz, max(abs(x) for s in t for x in s))
T=[octo(y) for y in YL4]
S=[score(t) for t in T]
order=sorted(range(len(T)),key=lambda i:S[i])
print('best single-vector scores (max denominator, nonzero coords, max |coord|):',[S[i] for i in order[:8]])
def indep(a,b):
    return all(((x*a+y*b)%4).any() for x in range(4) for y in range(4) if (x,y)!=(0,0))
best=None
for a,b in itertools.combinations(order[:3000],2):
    if indep(Y4[a],Y4[b]):
        sc=(max(S[a][0],S[b][0]), S[a][1]+S[b][1], max(S[a][2],S[b][2]))
        if best is None or sc<best[0]: best=(sc,a,b)
        if sc[0]<=2 and sc[1]<=12: break
sc,a,b=best
fmt=lambda t:'( '+' , '.join('['+' '.join(str(x) for x in s)+']' for s in t)+' )'
print('pair score',sc); print('y1 =',fmt(T[a])); print('y2 =',fmt(T[b]))
pickle.dump((Y4[a],Y4[b],T[a],T[b]),open('struct1_pretty.pkl','wb'))
