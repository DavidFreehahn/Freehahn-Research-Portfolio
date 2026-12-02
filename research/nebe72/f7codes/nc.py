"""pynauty version: canonical certificate and automorphism group of a code under signed permutations."""
import numpy as np, itertools
import pynauty
from codes import rref, perp, rand_selfdual, words, wordset, P
def ngraph(G):
    S, w0, wd = wordset(G); n = len(G[0])
    adj = {}
    def add(a, b):
        adj.setdefault(a, []).append(b)
    # vertices: coord (i, eps) -> 2i + (0 if eps=1 else 1); words: 2n + k; mids after
    nv = 2 * n + len(S)
    mids = {1: [], 2: [], 3: []}
    for i in range(n): add(2*i, 2*i + 1)
    for k, w in enumerate(S):
        for i in np.nonzero(w)[0]:
            v = int(w[i]); eps, m = (0, v) if v <= 3 else (1, P - v)
            x = nv; nv += 1; mids[m].append(x)
            add(2*n + k, x); add(x, 2*i + eps)
    col = [set(range(2*n)), set(range(2*n, 2*n + len(S)))] + [set(mids[m]) for m in (1, 2, 3)]
    g = pynauty.Graph(nv, directed=False, adjacency_dict=adj, vertex_coloring=col)
    return g, w0, tuple(int(x) for x in wd)
def cert(G):
    g, w0, wd = ngraph(G)
    return (w0, wd, pynauty.certificate(g)), g
def aut(g, n):
    gens, s1, s2, orbits, norb = pynauty.autgrp(g)
    size = round(s1 * 10 ** s2)
    sp = []
    for gen in gens:
        p = tuple(gen[2*i] // 2 for i in range(n)); s = tuple(1 if gen[2*i] % 2 == 0 else -1 for i in range(n))
        sp.append((p, s))
    return size, sp
