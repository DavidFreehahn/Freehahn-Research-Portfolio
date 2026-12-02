#!/usr/bin/env python3
"""Full signed-permutation automorphism groups of the three F_7 codes of Master 12, Supplement 40 (exploration, not in CI).

The certificate scripts/twist_codes.py checks that each code is invariant under a group of the stated order. This script
shows those groups are the whole group of signed permutations preserving the code: it computes all automorphisms of the
design of weight-6 supports (networkx VF2) and, for each, every sign pattern that preserves the code.
Needs numpy and networkx; several minutes (the Paley code is the slow one).
"""
import itertools
import numpy as np
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

def circ(row, neg=False):
    out, r = [], list(row)
    for _ in range(len(row)):
        out.append(r[:]); r = [(-r[-1] if neg else r[-1])] + r[:-1]
    return out
chi5 = lambda a: 0 if a % 5 == 0 else (1 if a % 5 in (1, 4) else -1)
B1 = [[0] + [2] * 5] + [[2] + r for r in circ([-1, 1, -2, 3, -1])]
N8 = circ([3, -1, -3, -3, -2, 3], neg=True)
S9 = [[0] + [2] * 5] + [[2] + [2 * chi5(j - i) for j in range(5)] for i in range(5)]
gen = lambda M: [[int(i == j) for j in range(6)] + [x % 7 for x in M[i]] for i in range(6)]
CODES = {'C1': gen(B1), 'C8': gen(N8), 'C9': gen(S9)}

def words(G):
    coeffs = np.array(list(itertools.product(range(7), repeat=6)), dtype=np.int64)
    return (coeffs @ np.array(G, dtype=np.int64)) % 7

for name, G in CODES.items():
    W = words(G)
    Wset = {tuple(w) for w in W}
    supp = sorted({tuple(np.nonzero(w)[0]) for w in W if (w != 0).sum() == 6})
    Gr = nx.Graph()
    Gr.add_nodes_from([('p', i) for i in range(12)], t=0)
    for k, b in enumerate(supp):
        Gr.add_node(('b', k), t=1)
        Gr.add_edges_from((('p', i), ('b', k)) for i in b)
    perms = {tuple(m[('p', i)][1] for i in range(12))
             for m in GraphMatcher(Gr, Gr, node_match=lambda a, b: a['t'] == b['t']).isomorphisms_iter()}
    auts = []
    for p in perms:
        for eps in itertools.product((1, -1), repeat=12):
            ok = True
            for r in G:
                y = [0] * 12
                for i in range(12):
                    y[p[i]] = (eps[i] * r[i]) % 7
                if tuple(y) not in Wset:
                    ok = False
                    break
            if ok:
                auts.append((p, eps))
    print(f"{name}: design automorphisms {len(perms)}, signed automorphisms of the code {len(auts)}, "
          f"with an even number of sign changes {sum(1 for _, e in auts if np.prod(e) == 1)}")
