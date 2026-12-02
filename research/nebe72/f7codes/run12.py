import numpy as np, time, pickle, sys
from fractions import Fraction as F
from nc import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
n = 12; total = F(9863813, 1741824)
classes = {}
try: classes = pickle.load(open('classes.pkl', 'rb'))
except Exception: pass
t0 = time.time(); it = 0
while time.time() - t0 < float(sys.argv[2]) if len(sys.argv) > 2 else 600:
    G = rand_selfdual(n, rng); key, g = cert(G); it += 1
    if key in classes: classes[key]['hits'] += 1; continue
    size, gens = aut(g, n)
    classes[key] = {'G': G, 'aut': size, 'gens': gens, 'hits': 1, 'd': key[0], 'wd': key[1]}
    m = sum(F(1, c['aut']) for c in classes.values())
    print(f'{it:6d} new class #{len(classes)} d={key[0]} |Aut|={size}  mass {float(m):.6f} of {float(total):.6f}', flush=True)
m = sum(F(1, c['aut']) for c in classes.values())
print('samples', it, 'classes', len(classes), 'mass found', m, 'missing', total - m, float(total - m))
pickle.dump(classes, open('classes.pkl', 'wb'))
