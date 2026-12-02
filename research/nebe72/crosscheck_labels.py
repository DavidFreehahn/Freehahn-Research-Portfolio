import numpy as np, pickle
from count6 import null2, norm6
d=np.load('lam.npz'); C=d['C'].astype(np.int64); A=d['A']; G=d['G']
I=np.eye(24,dtype=np.int64)
res,ops=pickle.load(open('search2.pkl','rb'))
Bz=d['Bz']; BinvD=d['BinvD']; D=int(d['D'])
def toLam(c):
    Bl=np.zeros((24,24),dtype=np.int64)
    for j,k in enumerate(c): Bl[8*j:8*j+8,8*j:8*j+8]=ops[k]
    return (Bz@Bl@BinvD)//D
AL=toLam(res[612864][0])
rng=np.random.default_rng(1)
for name,M in (('R_s',A),('L_s',AL)):
    Mb=-I-M
    P=null2(M); 
    # membership: v in Lambda*M  iff  v*Mb/2 integral   (M*Mb = 2)
    assert not ((M@Mb)-2*I).any()
    X=np.vstack([C[rng.integers(0,len(C),300)], C[rng.integers(0,len(C),300)]+C[rng.integers(0,len(C),300)]])
    lab0=((X@P.T)%2==0).all(axis=1); mem=((X@Mb)%2==0).all(axis=1)
    print(name,'labels agree with membership on',len(X),'vectors:',(lab0==mem).all(), ' members:',mem.sum(), ' norm6:',norm6(M))
for name,M in (('R_s',A),('L_s',AL)):
    Mb=-I-M; P=null2(M)
    In=C[rng.integers(0,len(C),500)]@M                      # certainly in Lambda*M
    Out=In+C[rng.integers(0,len(C),500)]                    # in Lambda*M iff that minimal vector is
    for X,tag in ((In,'in'),(Out,'shifted')):
        lab0=((X@P.T)%2==0).all(axis=1); mem=((X@Mb)%2==0).all(axis=1)
        print(name,tag,'agree:',(lab0==mem).all(),' members:',mem.sum(),'/',len(X))
