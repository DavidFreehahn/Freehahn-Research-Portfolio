#!/usr/bin/env python3
"""twist9_centralizer.py -- Proposition 49.2: the centralizer of a twist of Hermitian Leech structure no. 9 (exploration).

By 40.1(4) and 41.4 the centralizer C(c) of a twist c of no. 9 is the automorphism group of its code, the bordered Paley
code [I | 2S_6] over F_7, under signed permutations. This script builds that group from scripts/twisted_structures.py's
own routines (read with ast, so the certificate's checks do not run), and prints its order, centre, derived subgroup and
element orders, and the element orders of C(c)/{+1,-1}, against those of 2 x S5 and of 2^2 x A5.
Run from the repository root. Standard library only; about a minute.
"""
import ast, sys, itertools
src = open("scripts/twisted_structures.py").read()
tree = ast.parse(src)
keep = {"all_words", "Code", "extend", "circ"}
ns = {}
exec("import itertools, math, sys\nP = 7\nINV7 = {a: pow(a, 5, 7) for a in range(1, 7)}\n", ns)
for node in tree.body:
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in keep:
        exec(compile(ast.Module([node], []), "ts", "exec"), ns)
circ = ns["circ"]
chi5 = lambda a: 0 if a % 5 == 0 else (1 if a % 5 in (1, 4) else -1)
gen = lambda M: [[int(i == j) for j in range(6)] + [x % 7 for x in M[i]] for i in range(6)]
G9 = gen([[0] + [2] * 5] + [[2] + [2 * chi5(j - i) for j in range(5)] for i in range(5)])
C = ns["Code"](G9)
extend = ns["extend"]

# all automorphisms: orbit-stabilizer transversals, then closure
def compose(g, h):        # apply h then g; elements are (perm, signs): x_i -> s_i x at position p_i
    p1, s1 = g; p2, s2 = h
    return (tuple(p1[p2[i]] for i in range(12)), tuple(s2[i] * s1[p2[i]] for i in range(12)))
gens = []
prefix = []
for b in range(12):
    taken = {x[1] for x in prefix}
    for q in range(12):
        if q in taken or C.cinv[q] != C.cinv[b]:
            continue
        for sg in (1, -1):
            g = extend(C, C, prefix + [(b, q, sg)])
            if g is not None:
                gens.append(g)
    prefix.append((b, b, 1))
e = (tuple(range(12)), (1,) * 12)
grp = {e}
frontier = [e]
while frontier:
    nxt = []
    for x in frontier:
        for g in gens:
            y = compose(g, x)
            if y not in grp:
                grp.add(y); nxt.append(y)
    frontier = nxt
G = list(grp)
def inv(g):
    p, s = g
    pi = [0] * 12
    for i in range(12): pi[p[i]] = i
    return (tuple(pi), tuple(s[pi[j]] for j in range(12)))
def order(g):
    k, x = 1, g
    while x != e:
        x = compose(g, x); k += 1
    return k
center = [z for z in G if all(compose(z, g) == compose(g, z) for g in G)]
comms = {compose(compose(inv(a), inv(b)), compose(a, b)) for a in G for b in G}
D = set(comms)
frontier = list(D)
while frontier:
    nxt = []
    for x in frontier:
        for c in comms:
            y = compose(c, x)
            if y not in D:
                D.add(y); nxt.append(y)
    frontier = nxt
from collections import Counter
oc = Counter(order(g) for g in G)
print("|Aut(C)| =", len(G), "| centre:", len(center), "| derived subgroup:", len(D),
      "| element orders:", dict(sorted(oc.items())))
Dl = list(D)
oD = Counter(order(g) for g in Dl)
cD = [z for z in Dl if all(compose(z, g) == compose(g, z) for g in Dl)]
print("derived subgroup: element orders", dict(sorted(oD.items())), "| its centre:", len(cD))
# the quotient by the centre {+1, -1}
minus = (tuple(range(12)), (-1,) * 12)
assert minus in grp and set(center) == {e, minus}
def qorder(g):
    k, x = 1, g
    while x != e and x != minus:
        x = compose(g, x); k += 1
    return k
oq = {k: v // 2 for k, v in Counter(qorder(g) for g in G).items()}      # each coset counted twice
s5 = {1: 1, 2: 51, 3: 20, 4: 60, 5: 24, 6: 60, 10: 24}                    # 2 x S5
a5 = {1: 1, 2: 63, 3: 20, 5: 24, 6: 60, 10: 72}                           # 2^2 x A5
print("C(c)/{+-1}: element orders", dict(sorted(oq.items())))
print("  equal to those of 2 x S5:", oq == s5, "| of 2^2 x A5:", oq == a5)
