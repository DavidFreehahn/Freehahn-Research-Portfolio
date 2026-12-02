import numpy as np, random, sys, time, pickle
from fractions import Fraction as F
from fpylll import IntegerMatrix, GSO, LLL, Enumeration
from count6 import null2
d=np.load('lam.npz'); G0=d['G'].astype(object); A0=d['A'].astype(object)
n=24
def mat(X): return [[F(x) for x in r] for r in X]
def mm(X,Y): return [[sum(X[i][k]*Y[k][j] for k in range(len(Y)) if X[i][k]) for j in range(len(Y[0]))] for i in range(len(X))]
def T(X): return [list(r) for r in zip(*X)]
def inv(M):
    m=len(M); Aa=[list(r)+[F(int(i==j)) for j in range(m)] for i,r in enumerate(M)]
    for c in range(m):
        p=next(r for r in range(c,m) if Aa[r][c]!=0); Aa[c],Aa[p]=Aa[p],Aa[c]
        pv=Aa[c][c]; Aa[c]=[x/pv for x in Aa[c]]
        for r in range(m):
            if r!=c and Aa[r][c]!=0:
                f=Aa[r][c]; Aa[r]=[a-f*b for a,b in zip(Aa[r],Aa[c])]
    return [r[m:] for r in Aa]
G0=mat(G0); A0=mat(A0)
def gram(X): return mm(mm(X,G0),T(X))
def act(X): return mm(mm(X,A0),inv(X))
def isint(M): return all(x.denominator==1 for r in M for x in r)
def toint(M): return np.array([[int(x) for x in r] for r in M],dtype=np.int64)
def lll(X):
    Gi=toint(gram(X)); GM=IntegerMatrix.from_matrix(Gi.tolist()); U=IntegerMatrix.identity(n)
    M=GSO.Mat(GM,gram=True,U=U); M.update_gso(); LLL.Reduction(M)()
    Un=[[U[i,j] for j in range(n)] for i in range(n)]
    return mm(mat(Un),X)
def short(X,radius):
    """all nonzero vectors of N <= radius, up to sign, in X-coordinates (integer rows)"""
    Gi=toint(gram(X)); GM=IntegerMatrix.from_matrix(Gi.tolist()); U=IntegerMatrix.identity(n)
    M=GSO.Mat(GM,gram=True,U=U); M.update_gso(); LLL.Reduction(M)()
    M.update_gso()
    enum=Enumeration(M,nr_solutions=10**6)
    try: sols=enum.enumerate(0,n,radius+0.01,0)
    except Exception as e: return np.zeros((0,n),dtype=np.int64)
    Un=np.array([[U[i,j] for j in range(n)] for i in range(n)],dtype=np.int64)
    C=np.array([[int(round(c)) for c in s[1]] for s in sols],dtype=np.int64)
    return C@Un
def neighbour(X, rnd):
    Gi=toint(gram(X)); Ai=toint(act(X))
    lam=rnd.choice((0,1))
    E=null2((Ai+lam*np.eye(n,dtype=np.int64)).T % 2)   # w with (A^T + lam) w = 0 ... see below
    # condition: A_X w = lam w (mod 2), w = G v^T ; with row convention we need (A G v^T) = lam (G v^T)
    E=null2((Ai - lam*np.eye(n,dtype=np.int64))%2)       # columns w: A w = lam w  -> rows of A minus lam annihilate w
    for _ in range(200):
        coef=np.array([rnd.randint(0,1) for _ in range(len(E))]); w=(coef@E)%2
        if not w.any(): continue
        Ginv=np.round(np.linalg.inv(Gi)).astype(np.int64)
        v=(Ginv@w)%2
        if (v@Gi@v)%4: continue
        Nv=int(v@Gi@v)
        if Nv%8:
            j=next(j for j in range(n) if (Gi@v)[j]%2)        # B(v,e_j) odd
            u=np.zeros(n,dtype=np.int64); u[j]=1; v=v+2*u
        assert int(v@Gi@v)%8==0
        f=(Gi@v)%2; j0=next(j for j in range(n) if f[j])
        gens=[]
        for i in range(n):
            e=np.zeros(n,dtype=np.int64); e[i]=2
            if f[i]==0: gens.append(e)
            elif i!=j0: e2=e.copy(); e2[j0]+=2; gens.append(e2)
        e=np.zeros(n,dtype=np.int64); e[j0]=4; gens.append(e)
        gens.append(v)                          # v/2 scaled by 2
        Hm=hnf(gens)
        Xn=mm([[F(int(x),2) for x in r] for r in Hm],X)
        if not isint(gram(Xn)) or not isint(act(Xn)): continue
        return lll(Xn)
    return None
def hnf(rows):
    rows=[list(map(int,r)) for r in rows if any(r)]
    basis=[]; m=len(rows[0]); col=0
    while rows and col<m:
        if not any(r[col] for r in rows): col+=1; continue
        while len([r for r in rows if r[col]])>1:
            piv=sorted((r for r in rows if r[col]),key=lambda r:abs(r[col])); p=piv[0]
            for r in piv[1:]:
                q=r[col]//p[col]
                for k in range(m): r[k]-=q*p[k]
            rows=[r for r in rows if any(r)]
        p=next(r for r in rows if r[col])
        if p[col]<0: p[:]=[-c for c in p]
        basis.append(p); rows=[r for r in rows if r is not p]; col+=1
    return basis
