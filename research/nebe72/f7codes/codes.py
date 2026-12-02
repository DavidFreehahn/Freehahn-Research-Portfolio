"""Self-dual codes over F_7 under signed-permutation equivalence: sampling, invariants, isomorphism, automorphisms."""
import numpy as np, itertools, math
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
P = 7
def rref(M):
    M = [[int(x) % P for x in r] for r in M]; rows = len(M); cols = len(M[0]) if M else 0; r = 0; piv = []
    for c in range(cols):
        k = next((i for i in range(r, rows) if M[i][c]), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; inv = pow(M[r][c], P-2, P); M[r] = [x*inv % P for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b) % P for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv
def perp(W, n):
    """basis of W-perp (standard dot product)"""
    if not W: return [list(r) for r in np.eye(n, dtype=int)]
    R, piv = rref(W); free = [c for c in range(n) if c not in piv]; out = []
    for f in free:
        v = [0]*n; v[f] = 1
        for row, p in zip(R, piv): v[p] = (-row[f]) % P
        out.append(v)
    return out
def rand_selfdual(n, rng):
    while True:
        W = []
        ok = True
        while len(W) < n // 2:
            B = np.array(perp(W, n))
            # random vector in W-perp, isotropic and not in W
            for _ in range(200):
                v = (rng.integers(0, P, size=len(B)) @ B) % P
                if v.dot(v) % P == 0 and len(rref(W + [list(v)])[0]) == len(W) + 1:
                    W.append(list(v)); break
            else:
                ok = False; break
        if ok: return rref(W)[0]
COEF = {}
def words(G):
    k = len(G)
    if k not in COEF: COEF[k] = np.array(list(itertools.product(range(P), repeat=k)), dtype=np.int64)
    return (COEF[k] @ np.array(G, dtype=np.int64)) % P
def wordset(G):
    W = words(G); wt = (W != 0).sum(axis=1)
    for w0 in range(1, len(G[0]) + 1):
        S = W[(wt > 0) & (wt <= w0)]
        if len(S) and len(rref(S.tolist())[0]) == len(G):
            return S, w0, np.bincount(wt, minlength=len(G[0]) + 1)
def graph(G):
    S, w0, wd = wordset(G); n = len(G[0])
    H = nx.Graph()
    for i in range(n):
        H.add_node((i, 1), t='c'); H.add_node((i, -1), t='c'); H.add_edge((i, 1), (i, -1), c=0)
    for k, w in enumerate(S):
        H.add_node(('w', k), t='w')
        for i in np.nonzero(w)[0]:
            v = int(w[i]); eps, m = (1, v) if v <= 3 else (-1, P - v)
            H.add_edge(('w', k), (i, eps), c=m)
    return H, w0, tuple(wd)
nm = lambda a, b: a['t'] == b['t']
em = lambda a, b: a['c'] == b['c']
def invariant(H, w0, wd):
    return (w0, wd, nx.weisfeiler_lehman_graph_hash(H, node_attr='t', edge_attr='c', iterations=3))
def isomorphic(H1, H2):
    return GraphMatcher(H1, H2, node_match=nm, edge_match=em).is_isomorphic()
def automorphisms(H, n):
    out = []
    for m in GraphMatcher(H, H, node_match=nm, edge_match=em).isomorphisms_iter():
        p = tuple(m[(i, 1)][0] for i in range(n)); s = tuple(m[(i, 1)][1] for i in range(n))
        out.append((p, s))
    return out
