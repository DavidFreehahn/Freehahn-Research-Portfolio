import os, sys, time, itertools
import numpy as np
from fractions import Fraction as F
from math import lcm
sys.argv=['x']
TENSOR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','scripts','octoleech_tensor.py')
src=open(TENSOR).read()
exec(src[:src.index('def wilson(t):')])
t0=time.time()
def genN(target):
    out=[]
    for v in itertools.product(range(-2,3),repeat=8):
        if sum(c*c for c in v)==target and sum(v)%2==0: out.append([F(c) for c in v])
    for v in itertools.product((-5,-3,-1,1,3,5),repeat=8):
        w=[F(c,2) for c in v]
        if sum(c*c for c in w)==target and sum(w)%2==1: out.append(w)
    return out
E8={2:ROOTS,4:NORM4,6:genN(6),8:genN(8)}
print({k:len(v) for k,v in E8.items()})
Lc={k:[coords(v) for v in vs] for k,vs in E8.items()}          # integer coords in BASIS
key={k:[(cls(Ps,c),cls(Psb,c)) for c in cs] for k,cs in Lc.items()}
Z8=[0]*8
from collections import defaultdict
idx={k:defaultdict(list) for k in E8}
for k in E8:
    for i,kv in enumerate(key[k]): idx[k][kv].append(i)
mins=[]
def add(slots):
    mins.append(sum((s if s is not None else Z8 for s in slots),[]))
# (8,0,0): x in 2L i.e. key (0,0)
for pos in range(3):
    for i in idx[8][(0,0)]:
        t=[None]*3; t[pos]=Lc[8][i]; add(t)
# two nonzero slots, norms (a,b) with a+b=8: both u=0, v equal
for p,q in ((0,1),(0,2),(1,2)):
    for a,b in ((6,2),(2,6),(4,4)):
        for v in range(16):
            for i in idx[a][(0,v)]:
                for j in idx[b][(0,v)]:
                    t=[None]*3; t[p]=Lc[a][i]; t[q]=Lc[b][j]; add(t)
# three nonzero: norms a perm of (4,2,2); u equal, v xor 0
for norms in set(itertools.permutations((4,2,2))):
    for u in range(16):
        for v1 in range(16):
            for v2 in range(16):
                v3=v1^v2
                A=idx[norms[0]][(u,v1)]; B=idx[norms[1]][(u,v2)]; C=idx[norms[2]][(u,v3)]
                for i in A:
                    for j in B:
                        for k in C: add([Lc[norms[0]][i],Lc[norms[1]][j],Lc[norms[2]][k]])
print('minimal vectors of Lambda_O:', len(mins), f'{time.time()-t0:.0f}s')
# Z-basis of Lambda_O (rows, L^3 coordinates) and conversion
Bz,_=lattice_basis(REP)
Binv=inverse(Bz)
D=lcm(*[c.denominator for r in Binv for c in r])
BinvD=np.array([[int(c*D) for c in r] for r in Binv],dtype=np.int64)
W=np.array(mins,dtype=np.int64)
CD=W@BinvD
assert (CD%D==0).all(); C=CD//D
print('D =',D,' coords range',C.min(),C.max())
# Gram of Lambda_O in the N-form: (1/2) sum_slots <.,.>; G0 is the |.|^2 Gram of BASIS
G0i=np.array([[int(2*g) for g in r] for r in G0],dtype=np.int64)  # 2*G0 (integers)
Bn=np.array(Bz,dtype=np.int64)
Gblock=np.kron(np.eye(3,dtype=np.int64),G0i)                    # 2 * |.|^2 Gram on L^3 coords
G4=Bn@Gblock@Bn.T                                               # = 4 * N-Gram
assert (G4%4==0).all(); G=G4//4
norms=np.einsum('ij,jk,ik->i',C,G,C)
print('N-norms of the minimal vectors:', set(norms.tolist()), ' det G =', round(np.linalg.det(G)))
# R_s on Lambda_O in basis coordinates (row-vector convention: v -> v A)
RSn=np.array(RS,dtype=np.int64); Rblock=np.kron(np.eye(3,dtype=np.int64),RSn)
AD=Bn@Rblock@BinvD; assert (AD%D==0).all(); A=AD//D
I=np.eye(24,dtype=np.int64)
print('A^2+A+2 = 0:', not (A@A+A+2*I).any(), '  A G A^T = 2G:', ((A@G@A.T)==2*G).all())
np.savez('lam.npz',C=C.astype(np.int8),G=G,A=A,Bz=Bn,BinvD=BinvD,D=D)
print('saved', f'{time.time()-t0:.0f}s')
