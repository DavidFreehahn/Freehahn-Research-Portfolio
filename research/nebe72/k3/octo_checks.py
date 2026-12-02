"""8-dimensional checks behind the K3 dictionary for structure no. 7 (spitball, not filed).
Coordinates (1; i_0..i_6) as in scripts/left_right_split.py: i_t i_{t+1} = i_{t+3}."""
from fractions import Fraction as F
import itertools
T = {}
for i in range(8):
    T[(0, i)] = (1, i); T[(i, 0)] = (1, i)
for i in range(1, 8):
    T[(i, i)] = (-1, 0)
for t in range(7):
    a, b, c = [1 + (t + k) % 7 for k in (0, 1, 3)]
    for x, y, z in [(a, b, c), (b, c, a), (c, a, b)]:
        T[(x, y)] = (1, z); T[(y, x)] = (-1, z)
def om(u, v):
    r = [F(0)] * 8
    for i in range(8):
        if u[i]:
            for j in range(8):
                if v[j]:
                    sg, k = T[(i, j)]; r[k] += sg * u[i] * v[j]
    return r
h = F(1, 2)
s = [-h] + [h] * 7
sb = [-h] + [-h] * 7
E = [[F(int(i == j)) for j in range(8)] for i in range(8)]
def mat(f):  # matrix with columns f(e_j)
    cols = [f(E[j]) for j in range(8)]
    return [[cols[j][i] for j in range(8)] for i in range(8)]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
def ap(A, x): return [sum(A[i][k] * x[k] for k in range(8)) for i in range(8)]
def add(*Ms): return [[sum(M[i][j] for M in Ms) for j in range(8)] for i in range(8)]
def perm_idx(f):        # i_t -> i_{f(t)}, real unit fixed
    def g(x):
        y = [F(0)] * 8; y[0] = x[0]
        for t in range(7): y[1 + f(t) % 7] = x[1 + t]
        return y
    return g
g = mat(perm_idx(lambda t: t + 1))
d = mat(perm_idx(lambda t: 2 * t))
pi = mat(perm_idx(lambda t: -t))
Ls, Rs, Lsb, Rsb = mat(lambda x: om(s, x)), mat(lambda x: om(x, s)), mat(lambda x: om(sb, x)), mat(lambda x: om(x, sb))
rho = mat(lambda x: [x[i] - sum(a * b for a, b in zip(x, s)) * s[i] for i in range(8)])   # <s,s> = 2, so x - <x,s> s is the reflection
tau = mm(pi, rho)
I = E
def pw(A, k):
    R = I
    for _ in range(k): R = mm(R, A)
    return R
# basis vectors and random checks
B = E
def is_aut(A):   # A(xy) = A(x)A(y) on basis
    return all(ap(A, om(B[i], B[j])) == om(ap(A, B[i]), ap(A, B[j])) for i in range(8) for j in range(8))
print("g (t -> t+1) and d (t -> 2t) are algebra automorphisms fixing s:", is_aut(g), is_aut(d), ap(g, s) == s, ap(d, s) == s)
print("g^7 = 1:", pw(g, 7) == I, "| d g d^-1 = g^2:", mm(mm(d, g), pw(d, 2)) == pw(g, 2))
print("pi (t -> -t) is an algebra automorphism:", is_aut(pi))
# V_- = {x0 = 0, sum = 0}; check R_s and L_s there against Gauss periods of g
Vm = [[F(0)] + [F(int(k == j)) - F(int(k == j + 1)) for k in range(7)] for j in range(6)]
P1 = add(g, pw(g, 2), pw(g, 4)); P3 = add(pw(g, 3), pw(g, 5), pw(g, 6))
print("on V-: R_s = g + g^2 + g^4:", all(ap(Rs, v) == ap(P1, v) for v in Vm), "| R_s = g^3 + g^5 + g^6:", all(ap(Rs, v) == ap(P3, v) for v in Vm))
print("on V-: L_s = g + g^2 + g^4:", all(ap(Ls, v) == ap(P1, v) for v in Vm), "| L_s = g^3 + g^5 + g^6:", all(ap(Ls, v) == ap(P3, v) for v in Vm))
print("tau^2 = 1:", mm(tau, tau) == I, "| tau g tau = g^-1:", mm(mm(tau, g), tau) == pw(g, 6), "| tau d tau = d:", mm(mm(tau, d), tau) == d)
print("tau R_s tau = R_sbar:", mm(mm(tau, Rs), tau) == Rsb, "| tau L_s tau = L_sbar:", mm(mm(tau, Ls), tau) == Lsb)
print("L_sbar and R_s commute (so sigma = kappa (x) tau intertwines L_s too):", mm(Lsb, Rs) == mm(Rs, Lsb))
