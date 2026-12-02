import numpy as np, time, pickle, sys, itertools
from fractions import Fraction as F
from nc import *
from codes import rref, perp, P
n = 12; total = F(9863813, 1741824)
classes = pickle.load(open('classes.pkl', 'rb'))
rng = np.random.default_rng(int(sys.argv[1]))
def apply(g, v):
    p, s = g; y = [0]*n
    for i in range(n): y[p[i]] = (s[i]*v[i]) % P
    return y
def orbit(g, v):
    out = [list(v)]; w = apply(g, v)
    while w != out[0]:
        out.append(w); w = apply(g, w)
        if len(out) > 40: break
    return out
def inv_selfdual(g, tries=400):
    for _ in range(tries):
        W = []
        stuck = False
        while len(rref(W)[0]) < n//2 if W else True:
            B = np.array(perp(W, n)) if W else np.eye(n, dtype=int)
            ok = False
            for _ in range(60):
                v = list((rng.integers(0, P, size=len(B)) @ B) % P)
                O = orbit(g, v)
                cand = W + O
                M = np.array(cand)
                if ((M @ M.T) % P == 0).all() and len(rref(cand)[0]) > (len(rref(W)[0]) if W else 0):
                    W = rref(cand)[0]; ok = True; break
            if not ok: stuck = True; break
            if len(W) == n//2: break
        if not stuck and len(W) == n//2: return W
    return None
def gtypes():
    out = []
    # order 2: k transpositions, f of the fixed points negated
    for k in range(0, 7):
        for f in range(0, n - 2*k + 1):
            if k == 0 and f == 0: continue
            p = list(range(n)); s = [1]*n
            for t in range(k): p[2*t], p[2*t+1] = 2*t+1, 2*t
            for t in range(f): s[2*k + t] = -1
            out.append(('2:%d,%d' % (k, f), (tuple(p), tuple(s))))
    # order 4 from 2-cycles with sign product -1
    for k in range(1, 7):
        p = list(range(n)); s = [1]*n
        for t in range(k): p[2*t], p[2*t+1] = 2*t+1, 2*t; s[2*t] = -1
        out.append(('4:%d' % k, (tuple(p), tuple(s))))
    for L, ks in ((3, range(1, 5)), (5, (1, 2)), (7, (1,)), (11, (1,)), (6, (1, 2)), (4, (1, 2, 3)), (8, (1,)), (10, (1,)), (12, (1,))):
        for k in ks:
            for neg in (False, True):
                p = list(range(n)); s = [1]*n
                for c in range(k):
                    base = c*L
                    for t in range(L): p[base+t] = base + (t+1) % L
                    if neg: s[base] = -1
                out.append(('%d:%d%s' % (L, k, '-' if neg else ''), (tuple(p), tuple(s))))
    return out
t0 = time.time()
reps = int(sys.argv[2]) if len(sys.argv) > 2 else 10
for name, g in gtypes():
    for r in range(reps):
        G = inv_selfdual(g)
        if G is None: break
        key, gr = cert(G)
        if key in classes: continue
        size, gens = aut(gr, n)
        classes[key] = {'G': G, 'aut': size, 'gens': gens, 'hits': 0, 'd': key[0], 'wd': key[1]}
        m = sum(F(1, c['aut']) for c in classes.values())
        print(f'{name}: new class #{len(classes)} d={key[0]} |Aut|={size}  missing {total - m} = {float(total - m):.6f}', flush=True)
        pickle.dump(classes, open('classes.pkl', 'wb'))
        if m == total: print('COMPLETE'); sys.exit()
m = sum(F(1, c['aut']) for c in classes.values())
print('done', len(classes), 'missing', total - m, f'{time.time()-t0:.0f}s')
