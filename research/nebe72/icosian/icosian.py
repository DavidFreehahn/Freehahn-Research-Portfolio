"""Icosian ring I as a Z-lattice: quaternions with coordinates in Q(sqrt5), stored exactly as (a, b) = a + b*sqrt5."""
import itertools
from fractions import Fraction as F

class R5:
    __slots__=('a','b')
    def __init__(s,a=0,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): return R5(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return R5(s.a-o.a,s.b-o.b)
    def __neg__(s): return R5(-s.a,-s.b)
    def __mul__(s,o):
        if not isinstance(o,R5): o=R5(o)
        return R5(s.a*o.a+5*s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def __eq__(s,o): return s.a==o.a and s.b==o.b
    def __hash__(s): return hash((s.a,s.b))
    def __repr__(s): return f"({s.a}+{s.b}r5)"
    def conj(s): return R5(s.a,-s.b)
    def iszero(s): return s.a==0 and s.b==0
Z0=R5(0); ONE=R5(1); HALF=R5(F(1,2))
PHI=R5(F(1,2),F(1,2)); PHIB=R5(F(1,2),F(-1,2))   # phi, 1-phi

def qmul(x,y):
    a1,b1,c1,d1=x; a2,b2,c2,d2=y
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
def qconj(x): return (x[0],-x[1],-x[2],-x[3])
def qnorm(x): return x[0]*x[0]+x[1]*x[1]+x[2]*x[2]+x[3]*x[3]
def qadd(x,y): return tuple(p+q for p,q in zip(x,y))

def units():
    U=set()
    for i in range(4):
        for sg in (1,-1):
            v=[Z0]*4; v[i]=R5(sg); U.add(tuple(v))
    for sg in itertools.product((1,-1),repeat=4):
        U.add(tuple(R5(F(e,2)) for e in sg))
    base=[Z0, HALF, HALF*PHI, HALF*(PHI-ONE)]          # (0, 1/2, phi/2, (phi-1)/2)
    even=[p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i+1,4) if p[i]>p[j])%2==0]
    for p in even:
        for sg in itertools.product((1,-1),repeat=3):
            v=[None]*4
            vals=[base[0], base[1]*sg[0], base[2]*sg[1], base[3]*sg[2]]
            for k in range(4): v[p[k]]=vals[k]
            U.add(tuple(v))
    return sorted(U,key=repr)
