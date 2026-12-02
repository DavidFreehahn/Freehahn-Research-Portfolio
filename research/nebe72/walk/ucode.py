import sys, io, contextlib, itertools, random, time, pickle
import numpy as np
from fractions import Fraction as F
sys.argv=['x']
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','scripts','octoleech_tensor.py')).read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index('VEC = [[F(0)] * 8] + ROOTS + NORM4')])
from count6 import null2
from walk import short, toint, mm, mat, inv, isint, hnf
sys.path.insert(0,'.')
G0F=[[sum(a * b for a, b in zip(BASIS[i], BASIS[j])) for j in range(8)] for i in range(8)]
PsA=np.array(Ps,dtype=np.int64); PsbA=np.array(Psb,dtype=np.int64)
W4=1<<np.arange(4)
# E8 vectors of norm 2 and 4 with labels
R2=np.array([coords(v) for v in ROOTS],dtype=np.int64); R4=np.array([coords(v) for v in NORM4],dtype=np.int64)
lab=lambda X,P: ((X@P.T)%2)@W4
u2,v2,u4,v4=lab(R2,PsA),lab(R2,PsbA),lab(R4,PsA),lab(R4,PsbA)
# pairing beta between labels: a in Ls-bar/2L with Ps a = e_k ; b in Ls/2L with Psb b = e_l
Tsb=np.array(RSB,dtype=np.int64)%2; Ts=np.array(RS,dtype=np.int64)%2      # rows span Ls-bar/2L, Ls/2L
def lift(T,P,target):
    for c in itertools.product((0,1),repeat=len(T)):
        x=(np.array(c)@T)%2
        if ((P@x)%2==target).all(): return x
G0i=np.array([[int(2*g) for g in r] for r in G0F],dtype=np.int64)   # 2*<.,.>
A_=[lift(Tsb,PsA,np.eye(4,dtype=np.int64)[k]) for k in range(4)]
B_=[lift(Ts,PsbA,np.eye(4,dtype=np.int64)[l]) for l in range(4)]
BETA=np.array([[ (a@G0i@b//2)%2 for b in B_] for a in A_],dtype=np.int64)
assert round(np.linalg.det(BETA))%2==1
def bits(x): return np.array([(x>>i)&1 for i in range(12)],dtype=np.int64)
def span_table(gens):
    S={0}
    for g in gens: S|={s^g for s in S}
    t=np.zeros(4096,dtype=bool); t[list(S)]=True; return t, S
def dual(Sset):
    # U' = {v : sum_i beta(u_i, v_i) = 0 for all u in U}; labels packed slot-major: bits 4i..4i+3 = slot i
    big=np.kron(np.eye(3,dtype=np.int64),BETA)
    U=np.array([bits(u) for u in Sset]); ok=[]
    for v in range(4096):
        if not ((U@big@bits(v))%2).any(): ok.append(v)
    t=np.zeros(4096,dtype=bool); t[ok]=True; return t
def pack(a,b,c): return a|(b<<4)|(c<<8)
def roots(tU,tV):
    n=0
    for pos in range(3):
        key=[0,0,0]
        uu=np.zeros(len(u4),dtype=np.int64); vv=np.zeros(len(u4),dtype=np.int64)
        uu=u4<<(4*pos); vv=v4<<(4*pos); n+=int((tU[uu]&tV[vv]).sum())
    for p,q in ((0,1),(0,2),(1,2)):
        uu=(u2[:,None]<<(4*p))|(u2[None,:]<<(4*q)); vv=(v2[:,None]<<(4*p))|(v2[None,:]<<(4*q))
        n+=int((tU[uu]&tV[vv]).sum())
    return n
def basis_from(tU,tV):
    # preimage in (F2^8)^3 of {u-labels in U, v-labels in U'}; parity checks from the complements
    def checks(t,P):
        S=[x for x in range(4096) if t[x]]
        Smat=np.array([bits(x) for x in S]); H=null2(Smat)        # h with S h = 0
        rows=[]
        for h in H:
            for k in range(4):
                pass
        # condition: label(x) in S  <=>  h . label(x) = 0 for all h in H ; label bits 4i+k = P_k . x_i
        for h in H:
            rows.append([int(sum(h[4*i+k]*P[k][j] for k in range(4))%2) for i in range(3) for j in range(8)])
        return rows
    rows=checks(tU,PsA)+checks(tV,PsbA)
    lifts=null2(np.array(rows)) if rows else np.eye(24,dtype=np.int64)
    gens=[list(map(int,r)) for r in lifts]+[[2*int(i==j) for j in range(24)] for i in range(24)]
    return hnf(gens)
if __name__=='__main__':
    # sanity: U = rep (x) F2^4 must give Wilson's lattice: 0 roots
    rep=[pack(x,x,x) for x in range(16)]
    tU,S=span_table(rep); tV=dual(S); print('rep (x) F2^4: |U|,|U\'| =',tU.sum(),tV.sum(),' roots',roots(tU,tV))
    zero=[0]; tU,S=span_table(zero); tV=dual(S); print('U = 0: roots',roots(tU,tV),' (E8^3 expects 720)')
