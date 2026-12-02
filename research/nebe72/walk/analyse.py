import sys, pickle, numpy as np
sys.path.insert(0,'.')
from walk import *
from walk_run import norm6_of
from math import lcm
def snf_diag(M):
    """Smith normal form diagonal of an integer matrix (list of lists)"""
    import copy
    A=[list(map(int,r)) for r in M]; m=len(A); n=len(A[0]); d=[]
    r=0
    for c in range(min(m,n)):
        # find pivot with smallest abs value in submatrix
        while True:
            piv=None
            for i in range(r,m):
                for j in range(c,n):
                    if A[i][j] and (piv is None or abs(A[i][j])<abs(A[piv[0]][piv[1]])): piv=(i,j)
            if piv is None: return d
            i,j=piv; A[r],A[i]=A[i],A[r]
            for row in A: row[c],row[j]=row[j],row[c]
            done=True
            for i in range(r+1,m):
                q=A[i][c]//A[r][c]
                if q:
                    A[i]=[a-q*b for a,b in zip(A[i],A[r])]
                if A[i][c]: done=False
            for j in range(c+1,n):
                q=A[r][j]//A[r][c]
                if q:
                    for row in A: row[j]-=q*row[c]
                if A[r][j]: done=False
            if done:
                # divisibility fix
                bad=next(((i,j) for i in range(r+1,m) for j in range(c+1,n) if A[i][j]%A[r][c]),None)
                if bad is None: break
                A[r]=[a+b for a,b in zip(A[r],A[bad[0]])]
        d.append(abs(A[r][c])); r+=1
    return d
path=pickle.load(open(sys.argv[1],'rb'))
Z=path[-1]
c,_=norm6_of(Z); print('norm-6 count of the final lattice:', c)
# index structure: Lambda_O / (Lambda_O meet Z) and Z / (Lambda_O meet Z)
den=1
for r in Z:
    for x in r: den=lcm(den,x.denominator)
print('Lambda\' inside (1/%d) Lambda_O' % den)
D=toint([[x*den for x in r] for r in Z])      # den*Lambda' in Lambda_O coordinates
print('elementary divisors of den*Lambda\' in Lambda_O:', [x for x in snf_diag(D.tolist()) if x!=1][:30], '...')
