import numpy as np, sys, time
d=np.load('lam.npz'); C=d['C'].astype(np.int64); G=d['G']; A=d['A']
I=np.eye(24,dtype=np.int64)
def null2(M):
    """basis of {f : M f = 0 mod 2} (column vectors)"""
    M=(M%2).astype(np.uint8).copy(); r=0; piv=[]
    rows,cols=M.shape
    for c in range(cols):
        p=next((i for i in range(r,rows) if M[i,c]),None)
        if p is None: continue
        M[[r,p]]=M[[p,r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        piv.append(c); r+=1
    out=[]
    for f in [c for c in range(cols) if c not in piv]:
        v=np.zeros(cols,dtype=np.uint8); v[f]=1
        for i,p in enumerate(piv): v[p]=M[i,f]
        out.append(v)
    return np.array(out)
def labels(Mat):
    P=null2(Mat)                      # k x 24
    bits=(C@P.T.astype(np.int64))%2   # n x k
    return bits@(1<<np.arange(bits.shape[1],dtype=np.int64)), P.shape[0]
def norm6(A):
    Ab=-I-A
    u,ku=labels(A); v,kv=labels(Ab)
    assert ku==12 and kv==12, (ku,kv)
    order=np.argsort(u,kind='stable'); u=u[order]; v=v[order]
    bounds=np.flatnonzero(np.diff(u))+1
    total=0; sizes=[]
    for grp_u,grp_v in zip(np.split(u,bounds),np.split(v,bounds)):
        sizes.append(len(grp_v))
        if grp_u[0]==0: return None   # minimal vector inside Lambda*A: impossible for a polarisation by sqrt2-Leech
        cnt=np.bincount(grp_v,minlength=4096)
        x=(grp_v[:,None]^grp_v[None,:]).ravel()
        total+=int(cnt[x].sum())
    return total, (min(sizes),max(sizes),len(sizes))
if __name__=='__main__':
    t=time.time()
    print('A^2+A+2=0', not (A@A+A+2*I).any(), ' AGA^T=2G', (A@G@A.T==2*G).all())
    print('norm-6 vectors of P_b (x) Lambda_O (diagonal s):', norm6(A), f'{time.time()-t:.1f}s')
