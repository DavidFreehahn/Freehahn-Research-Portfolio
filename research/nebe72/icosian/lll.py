import numpy as np
from fractions import Fraction as F
def lll_gram(G, delta=F(3,4)):
    """LLL on a Gram matrix (exact). Returns unimodular T (rows) with reduced basis T*B."""
    n=len(G); T=[[int(i==j) for j in range(n)] for i in range(n)]
    G=[[F(x) for x in r] for r in G]
    def gs():
        mu=[[F(0)]*n for _ in range(n)]; Bn=[F(0)]*n
        for i in range(n):
            for j in range(i):
                mu[i][j]=(G[i][j]-sum(mu[j][k]*mu[i][k]*Bn[k] for k in range(j)))/Bn[j]
            Bn[i]=G[i][i]-sum(mu[i][k]**2*Bn[k] for k in range(i))
        return mu,Bn
    def addrow(i,j,q):   # b_i -= q b_j
        T[i]=[a-q*b for a,b in zip(T[i],T[j])]
        for k in range(n): G[i][k]-=q*G[j][k]
        for k in range(n): G[k][i]=G[i][k] if k!=i else G[k][i]
        G[i][i]=G[i][i]-2*q*0  # recomputed below
    def recompute(Gorig):
        return [[sum(T[i][a]*Gorig[a][b]*T[j][b] for a in range(n) for b in range(n)) for j in range(n)] for i in range(n)]
    Gorig=[r[:] for r in G]
    k=1
    while k<n:
        G=recompute(Gorig); mu,Bn=gs()
        for j in range(k-1,-1,-1):
            q=round(mu[k][j])
            if q:
                T[k]=[a-q*b for a,b in zip(T[k],T[j])]
                G=recompute(Gorig); mu,Bn=gs()
        if Bn[k] >= (delta-mu[k][k-1]**2)*Bn[k-1]: k+=1
        else:
            T[k],T[k-1]=T[k-1],T[k]; k=max(k-1,1)
    return T
