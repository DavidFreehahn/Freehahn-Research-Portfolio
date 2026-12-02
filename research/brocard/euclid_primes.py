#!/usr/bin/env python3
"""Supplement 47, Review 47.8 (research run, not in CI): the Euclid primes p#+1 with p <= bound.

First, the smallest factor of p#+1 for p = 13..29 (all composite). Then every p <= bound with p#+1 prime:
screened by a base-2 Fermat test and PROVED prime by the Pocklington-Lehmer test, which applies because
N-1 = p# is completely factored. For each it prints N mod 8 and c(p), the number of primes q = 3 mod 4 with
q <= p (p#+1 = 3 mod 8 iff c(p) is even). Usage: python3 research/brocard/euclid_primes.py 3300 (about 6 min).
"""
import sys, time, math
sys.set_int_max_str_digits(0)
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,math.isqrt(n)+1):
        if s[i]: s[i*i::i]=bytes(len(range(i*i,n+1,i)))
    return [i for i in range(n+1) if s[i]]
P=primes(int(sys.argv[1]))
small=primes(10**6)
# 1) the note's list p = 13..29: smallest factor of p#+1
pr=1
for p in P:
    pr*=p
    if 13<=p<=29:
        N=pr+1; f=next((q for q in small if N%q==0),None)
        print(f"{p}#+1 = {N}: smallest factor {f} -> composite" if f else f"{p}#+1 = {N}: no factor below 10^6")
# 2) all Euclid primes p#+1 for p <= bound: screen with base 2, prove by Pocklington (N-1 = p# fully factored)
t0=time.time(); pr=1; cnt3=0; out=[]
for i,p in enumerate(P):
    pr*=p; N=pr+1
    if p==2: out.append((2,3,3,True)); continue
    if pow(2,N-1,N)!=1: continue
    # Pocklington-Lehmer: for every prime q | N-1 find a with a^(N-1)=1 and gcd(a^((N-1)/q)-1, N)=1
    proved=True
    for q in P[:i+1]:
        for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
            if pow(a,N-1,N)!=1: proved=False; break
            if math.gcd(pow(a,(N-1)//q,N)-1,N)==1: break
        else:
            proved=False
        if not proved: break
    c3=sum(1 for q in P[:i+1] if q%4==3)
    out.append((p,N%8,c3,proved))
    print(f"p={p}: p#+1 has {len(str(N))} digits, prime (Pocklington {'proved' if proved else 'NOT proved'}), = {N%8} mod 8; primes = 3 mod 4 up to p: {c3} ({time.time()-t0:.1f}s)",flush=True)
