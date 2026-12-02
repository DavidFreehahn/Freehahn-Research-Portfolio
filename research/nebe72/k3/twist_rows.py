#!/usr/bin/env python3
"""Open 50.6(3): which twist class of structure no. 7 is the D12+ row of Theorem 41.4, and which the D12- row?

Run from the repository root (standard library; about a minute). For each of the two classes of twists of no. 7
(Proposition 50.3; sigma's class has g-fixed part of det 392, the other 56):
  1. Theorem 40.1 for the structure alpha = L_s: the fixed lattice F with (1/2)b is D12+; its 264 roots give the frame
     +-2e_i, the coordinates x_i = b(v, 2e_i)/4, and the signs are chosen so that the glue is (1/2)^12 (D12+ in these
     coordinates). The code is C = {u mod 7F : u in F, w^-1 u in Lambda_O}, w = 1 + 2 L_s, read in F_7^12 (1/2 -> 4).
  2. C is compared with the code of no. 7 in scripts/twisted_structures.py (code 39) by a search for signed permutations
     with an even or an odd number of sign changes: even means the pair is (D12+, C_39), odd means (D12-, C_39).
  3. The resulting map is made explicit (Theorem 40.1(4)) and checked: it carries Lambda_O onto the model lattice
     Lambda(D12+-, C_39) of scripts/twisted_structures.py, isometrically, with L_s -> alpha and the twist -> conjugation.
  (The vectors of norm 4, 6, 8 of the (-1)-eigenlattice, 264, 2048, 7944, are the same in all four cases, so that
  invariant does not separate the rows.)
"""
import contextlib
import io
from fractions import Fraction as F

ns = {"__name__": "k3_order7"}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(open("scripts/k3_order7.py").read(), "scripts/k3_order7.py", "exec"), ns)
except SystemExit:
    pass
ts = {"__name__": "twisted_structures"}
src = open("scripts/twisted_structures.py").read().split("# ================= 41.1 the classification")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "scripts/twisted_structures.py", "exec"), ts)
Code, extend, CODES, ROOTLESS = ts["Code"], ts["extend"], ts["CODES"], ts["ROOTLESS"]
short_vectors, finv, Qm, CONJ = ts["short_vectors"], ts["finv"], ts["Q"], ts["CONJ"]
G39 = [[int(ch) for ch in row] for row in CODES[39].split()]
C39 = Code(G39)

classes, TWK, SIG, key, LS, G = ns["classes"], ns["TWK"], ns["SIG"], ns["key"], ns["LS"], ns["G"]
int_kernel, gram_of, sub, imm, I24, det = ns["int_kernel"], ns["gram_of"], ns["sub"], ns["imm"], ns["I24"], ns["det"]
GO = ns["GO"]
add24 = lambda X, Y: [[a + b for a, b in zip(r, q)] for r, q in zip(X, Y)]
bform = lambda u, v: sum(u[a] * GO[a][b] * v[b] for a in range(24) if u[a] for b in range(24) if v[b])
vec = lambda co, basis: [sum(c * r[j] for c, r in zip(co, basis)) for j in range(24)]


def counts(Gm, top=8):
    out = {}
    for nv, _ in short_vectors(Gm, top):                     # lists both v and -v
        out[nv] = out.get(nv, 0) + 1
    return dict(sorted(out.items()))


def code_of(c):
    Fb = int_kernel(sub(c, I24))                              # basis of the fixed lattice, LO coordinates
    GF = gram_of(Fb)                                          # b on F, in the coordinates of this basis
    b12 = lambda u, v: sum(u[i] * GF[i][j] * v[j] for i in range(12) if u[i] for j in range(12) if v[j])
    roots = [v for nv, v in short_vectors(GF, 4) if nv == 4]
    assert len(roots) == 264
    IP = [[b12(r, q) for q in roots] for r in roots]
    axes = set()
    for i in range(264):
        for j in range(i + 1, 264):
            if IP[i][j] == 0 and all(IP[i][k] + IP[j][k] in (0, 4, -4) for k in range(264)):
                axes.add(tuple(x + y for x, y in zip(roots[i], roots[j])))
    assert len(axes) == 24 and all(b12(a, a) == 8 for a in axes)
    frame = []
    for a in sorted(axes):
        if tuple(-x for x in a) not in {tuple(f) for f in frame}:
            frame.append(list(a))
    assert len(frame) == 12
    coords_of_basis = lambda fr: [[F(sum(GF[k][j] * a[j] for j in range(12)), 4) for a in fr] for k in range(12)]
    basis_x = coords_of_basis(frame)
    half = next(x for x in basis_x if x[0].denominator == 2)
    if sum(half) % 2:                                        # glue (1/2)^12 has even coordinate sum: flip one axis
        frame[11] = [-x for x in frame[11]]
        basis_x = coords_of_basis(frame)
    assert all(len({x.denominator for x in r}) == 1 and sum(r) % 2 == 0 for r in basis_x)
    # w^-1 u in Lambda  <=>  u (1 + 2 L_s) = 0 mod 7, for u = sum a_k f_k
    W = add24(I24, [[2 * x for x in r] for r in LS])
    rows = [[sum(f[a] * W[a][b] for a in range(24)) % 7 for b in range(24)] for f in Fb]
    # left kernel over F_7 of the 12 x 24 matrix rows
    aug = [rows[i] + [int(i == j) for j in range(12)] for i in range(12)]
    r0 = 0
    for col in range(24):
        piv = next((i for i in range(r0, 12) if aug[i][col] % 7), None)
        if piv is None:
            continue
        aug[r0], aug[piv] = aug[piv], aug[r0]
        iv = pow(aug[r0][col], 5, 7)
        aug[r0] = [x * iv % 7 for x in aug[r0]]
        for i in range(12):
            if i != r0 and aug[i][col] % 7:
                f = aug[i][col]
                aug[i] = [(x - f * y) % 7 for x, y in zip(aug[i], aug[r0])]
        r0 += 1
    kern = [r[24:] for r in aug[r0:]]
    to7 = lambda q: (q.numerator * pow(q.denominator, 5, 7)) % 7
    gens = [[to7(sum(a * basis_x[k][i] for k, a in enumerate(kv))) for i in range(12)] for kv in kern]
    return gens, [vec(a, Fb) for a in frame]


def explicit_isometry(c, frame, ps, sign):
    """Theorem 40.1(4) made explicit: v = f + alpha g with f, g in F (x) Q, alpha = L_s, g = w^-1 (v - c v); send v to
    the model vector 14 (y(f), y(g)), y = the signed permutation ps applied to the frame coordinates x_i = b(., 2e_i)/4.
    Checks that this maps Lambda_O onto Lambda(D12+-, C_39), isometrically, with L_s -> alpha and c -> complex conjugation."""
    p_, s_ = ps
    W = add24(I24, [[2 * x for x in r] for r in LS])
    rowv = lambda v, M: [sum(v[a] * M[a][b] for a in range(24) if v[a]) for b in range(24)]
    Phi = []
    for k in range(24):
        v = [F(int(k == j)) for j in range(24)]
        cv = rowv(v, c)
        g = [-x / 7 for x in rowv([a - b for a, b in zip(v, cv)], W)]
        f = [a - b for a, b in zip(v, rowv(g, LS))]
        xs = [[F(bform(u, a), 4) for a in frame] for u in (f, g)]
        ys = []
        for x in xs:
            y = [F(0)] * 12
            for t in range(12):
                y[p_[t]] = s_[t] * x[t]
            ys += y
        Phi.append([14 * q for q in ys])
    Bm = next(r["basis"] for r in ROOTLESS if r["code"] == 39 and r["glue"] == sign)
    Bi = finv(Bm)
    coef = [[sum(Phi[i][a] * Bi[a][j] for a in range(24)) for j in range(24)] for i in range(24)]
    onto = all(q.denominator == 1 for r in coef for q in r) and abs(det(coef)) == 1
    T_ = lambda M: [list(r) for r in zip(*M)]
    mmq = lambda X, Y: [[sum(X[i][a] * Y[a][j] for a in range(len(Y)) if X[i][a]) for j in range(len(Y[0]))] for i in range(len(X))]
    iso = [[q / 196 for q in r] for r in mmq(mmq(Phi, Qm), T_(Phi))] == [[F(x) for x in r] for r in GO]
    lin = mmq(LS, Phi) == mmq(Phi, ts["ALPHA"])
    conj = mmq(c, Phi) == mmq(Phi, CONJ)
    return onto, iso, lin, conj


def counts(Gm, top=8):
    out = {}
    for nv, _ in short_vectors(Gm, top):                     # lists both v and -v
        out[nv] = out.get(nv, 0) + 1
    return dict(sorted(out.items()))


sigma_class = next(i for i, o in enumerate(classes) if key(SIG) in o)
TW = ns["TW"]
REPS = {sigma_class: SIG, 1 - sigma_class: next(t for t in TW if key(t) in classes[1 - sigma_class])}   # as in the certificate
print("Open 50.6(3): the two twist classes of no. 7 against the rows (D12+, C_39) and (D12-, C_39) of 41.4")
print("representatives: sigma, and the first twist sigma p f (in the certificate's order) of the other class")
DATA = {}
for i in (sigma_class, 1 - sigma_class):
    c = REPS[i]
    name = "sigma" if i == sigma_class else "other"
    K3 = ns["common_fixed"](c, G)                            # ker(c - 1) cap ker(g - 1), as in 50.3
    d3 = det(gram_of(K3))
    gens, frame = code_of(c)
    Cc = Code(gens)
    even = extend(Cc, C39, [], parity=1) is not None
    odd = extend(Cc, C39, [], parity=-1) is not None
    row = "D12+" if even and not odd else "D12-" if odd and not even else "?"
    print(f"  {name}'s class: code self-dual {all(sum(a * b for a, b in zip(r, q)) % 7 == 0 for r in gens for q in gens)}, "
          f"weight distribution {Cc.wd[:9]}; carried onto C_39 by an even signed permutation: {even}, by an odd one: {odd}"
          f"  ->  row (D12{row[-1]}, C_39)")
    ps = extend(Cc, C39, [], parity=1 if even else -1)
    sign = 1 if even else -1
    onto, iso, lin, conj = explicit_isometry(c, frame, ps, sign)
    print(f"      explicit map onto the model Lambda(D12{'+' if sign > 0 else '-'}, C_39) of twisted_structures.py: onto {onto}, "
          f"isometric {iso}, L_s -> alpha {lin}, twist -> complex conjugation {conj}")
    print(f"      invariants: det of Lambda^c cap Lambda^g {d3}; vectors of norm 4, 6, 8 in Lambda^c "
          f"{counts(gram_of(int_kernel(sub(c, I24))))}, in the (-1)-eigenlattice {counts(gram_of(int_kernel(add24(c, I24))))}")
    DATA[name] = {"frame": frame, "perm": list(ps[0]), "signs": list(ps[1])}
import json
print("certificate data:", json.dumps(DATA))
