import sys, pickle, numpy as np
sys.path.insert(0,'.')
from walk import *
A=toint(A0); I=np.eye(24,dtype=np.int64); Ab=-I-A
path=pickle.load(open(sys.argv[1],'rb')); Z=path[-1]
Z4=toint([[4*x for x in r] for r in Z])     # rows: 4*(basis of Lambda'), Lambda_O coordinates
def frac_ok(M): return not (M%4).any()        # M = 4*vectors; in Lambda_O iff divisible by 4
for name,P in (('A',A),('Abar',Ab),('A^2',A@A),('Abar^2',Ab@Ab),('2',2*I),('4',4*I)):
    print(f'{name} maps Lambda\' into Lambda_O:', frac_ok(Z4@P))
