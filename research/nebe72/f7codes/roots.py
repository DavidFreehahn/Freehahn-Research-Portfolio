import numpy as np, pickle, itertools
from fractions import Fraction as F
from collections import Counter
classes = pickle.load(open('classes.pkl', 'rb'))
n = 12
def mod7(x):   # x in 1/2 Z  ->  F_7
    return int((2 * x) * 4) % 7
def n7(sign):
    """norm-7 vectors of D12^sign: two entries +-3/2, ten +-1/2, glue parity"""
    g = [F(1, 2)] * 11 + [F(sign, 2)]
    out = []
    for pos in itertools.combinations(range(n), 2):
        for sg in itertools.product((1, -1), repeat=n):
            if sg[0] == -1: continue            # up to overall sign
            x = [F(3 * sg[i], 2) if i in pos else F(sg[i], 2) for i in range(n)]
            d = [a - b for a, b in zip(x, g)]
            if sum(d) % 2 == 0: out.append([mod7(v) for v in x])
    return np.array(out, dtype=np.int64)
def n14r():
    """integer norm-14 vectors of types (3,2,1), (2,2,2,1,1), (2,1^10): exactly those congruent to a root mod 2E"""
    out = set()
    for pattern in ((3, 2, 1), (2, 2, 2, 1, 1), (2,) + (1,) * 10):
        k = len(pattern)
        for pos in itertools.permutations(range(n), k) if len(set(pattern)) == k else []:
            pass
    vecs = []
    def place(pattern):
        # distinct arrangements of the multiset pattern on 12 coordinates, all sign choices (up to overall sign)
        k = len(pattern)
        for pos in itertools.combinations(range(n), k):
            for perm in set(itertools.permutations(pattern)):
                for sg in itertools.product((1, -1), repeat=k):
                    if sg[0] == -1: continue
                    v = [0] * n
                    for p_, a, s_ in zip(pos, perm, sg): v[p_] = a * s_
                    vecs.append([x % 7 for x in v])
    place((3, 2, 1)); place((2, 2, 2, 1, 1))
    # (2, 1^10): position of the 2 and of the 0
    for a in range(n):
        for b in range(n):
            if a == b: continue
            others = [i for i in range(n) if i not in (a, b)]
            for sg in itertools.product((1, -1), repeat=11):
                if sg[0] == -1: continue
                v = [0] * n; v[a] = 2 * sg[0]
                for i, s_ in zip(others, sg[1:]): v[i] = s_
                vecs.append([x % 7 for x in v])
    return np.array(vecs, dtype=np.int64)
T7 = {1: n7(1), -1: n7(-1)}
T14 = n14r()
print('test vectors: norm 7 (+,-):', len(T7[1]), len(T7[-1]), ' norm 14 root-type:', len(T14))
res = []
for key, c in classes.items():
    G = np.array(c['G'], dtype=np.int64)
    hit14 = ((G @ T14.T) % 7 == 0).all(axis=0).sum()
    for sign in (1, -1):
        hit7 = ((G @ T7[sign].T) % 7 == 0).all(axis=0).sum()
        if hit7 == 0 and hit14 == 0:
            res.append((key, sign))
            print('ROOTLESS: d =', c['d'], '|Aut| =', c['aut'], 'glue', sign, 'wd', c['wd'][:9])
print('rootless (class, glue) pairs:', len(res))
pickle.dump(res, open('rootless.pkl', 'wb'))
print('classes by d:', sorted(Counter(c['d'] for c in classes.values()).items()))
print('d=6 classes |Aut|:', sorted(c['aut'] for c in classes.values() if c['d'] == 6))
