import sys, itertools
sys.path.insert(0,'.')
from icosian import *
from fractions import Fraction as F
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','scripts'))
U=units()
def flat(q):   # 8 rationals: (a0,b0,a1,b1,...)
    return [c for x in q for c in (x.a,x.b)]
def unflat(v): return tuple(R5(v[2*i],v[2*i+1]) for i in range(4))
gens=[flat(u) for u in U]+[flat(tuple(PHI*c for c in u)) for u in U]
def hnf_rows(rows):
    rows=[list(r) for r in rows if any(r)]
    basis=[]; n=len(rows[0]); col=0
    while rows and col<n:
        if not any(r[col] for r in rows): col+=1; continue
        while len([r for r in rows if r[col]])>1:
            piv=sorted((r for r in rows if r[col]),key=lambda r:abs(r[col])); p=piv[0]
            for r in piv[1:]:
                q=r[col]//p[col]
                for k in range(n): r[k]-=q*p[k]
            rows=[r for r in rows if any(r)]
        p=next(r for r in rows if r[col])
        if p[col]<0: p[:]=[-c for c in p]
        basis.append(p); rows=[r for r in rows if r is not p]; col+=1
    return basis
B4=hnf_rows([[int(4*c) for c in g] for g in gens])
BASIS=[unflat([F(c,4) for c in r]) for r in B4]
assert len(BASIS)==8
def solve8(v):
    # coordinates of quaternion v in BASIS (rational), via Fraction Gaussian elimination
    M=[[F(c,4) for c in r] for r in B4]   # rows = basis vectors as 8-vectors
    # solve x * M = v
    import copy
    A=[[M[j][i] for j in range(8)]+[v[i]] for i in range(8)]
    n=8
    for c in range(n):
        p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[a-f*b for a,b in zip(A[r],A[c])]
    return [A[i][n] for i in range(n)]
_inv=None
def coords(q):
    x=solve8(flat(q))
    assert all(c.denominator==1 for c in x), 'not in I'
    return [int(c) for c in x]
def inI(q):
    return all(c.denominator==1 for c in solve8(flat(q)))
MUL=[[coords(qmul(BASIS[i],BASIS[j])) for j in range(8)] for i in range(8)]   # MUL[i][j] = coords of b_i b_j
PHIM=[coords(tuple(PHI*c for c in b)) for b in BASIS]
def euclid(x,y):
    # 2 * (a + b) where <x,y>_{Z[phi]} = a + b sqrt5 ;  <x,y> = Re(x ybar)
    v=qmul(x,qconj(y))[0]
    return 2*(v.a+v.b)
GRAM=[[euclid(a,b) for b in BASIS] for a in BASIS]
