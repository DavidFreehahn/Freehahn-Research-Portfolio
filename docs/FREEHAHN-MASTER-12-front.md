# The Freehahn Framework — Master Supplement 12

**Factorial kernels, the Brocard–Pell dictionary, and the Carmichael exponent of \(7!\)**

Perception Research Group · David Freehahn · New Philadelphia, Ohio  
18 September 2026

*The current statements of the framework, with the definitions in force, are collected without revision history in the baseline [FREEHAHN-FRAMEWORK.md](FREEHAHN-FRAMEWORK.md). This file is the working record behind it.*

This file is the document. It does not depend on the explorer, on a URL, or on `freehahn_master-11.tex`. Save it as Markdown (`.md`) or plain text. The explorer, when used, regenerates the finite censuses from integer arithmetic; the theorems are the statements below.

The \(n!\) machine is one chapter. The registry of Master 11, entries 1–159, is §R of [FREEHAHN-MASTER-12.md](FREEHAHN-MASTER-12.md). The statements are in [freehahn_master-11.tex](freehahn_master-11.tex). Supplements 15 through 61 follow §14 and Appendix P in the full file; §R is last.

---

## How this sits against Master 11

*Master Reference 11* (`freehahn_master-11.tex`, 11 September 2026) is the archive of \(\mathbb{Z}/5040\mathbb{Z}\): totient 1152, CRT gears \(16,9,5,7\), cells \(\{11,29,41\}\), sandwich \(S(5040)\), Brocard as the involution \(71^2\equiv 1\pmod{5040}\), Heegner–Wagstaff–NMC census. Load-bearing claims there keep their grades (Theorem, Computational Result, Cited, Correction, Refuted, Logged, Open).

This supplement is the \(n!\) machine that Master 11 did not write: \(n!=S_n^2 K_n\), continued fractions of \(\sqrt{n!}\), units of \(\mathbb{Q}(\sqrt{K_n})\), Legendre parity, Carmichael \(\lambda(n!)\). Reducing modulo 5040 sees only the fibre \(n=7\). Until a generating map from \(\mathbb{Z}[\sqrt{n!}]\) to \(\mathbb{Z}/5040\mathbb{Z}\) is written, the two documents are not merged.

**Correction to Master 11, Registry 157.** The registry states \(\lambda(720720)=5!=120\). Directly \(\lambda(55440)=\lambda(720720)=60=5!/2\). \(\lambda(9017)=630=7!/8\) is correct. Brocard search bound in Registry 87 is \(10^9\); the literature bound is \(n\le 10^{15}\).

---

## Highlights (9 December 2026)

Graded headline results of Masters 11–12. Each row points to the statement; the grade is the record's, not a summary of it.

| Result | Grade | Where |
|---|---|---|
| A solution of \(n!+1=m^2\) with \(n\ge2\cdot10^6\) has unit exponent \(j\in\{1,2,3,6\}\) | Theorem, computer-assisted; constants recomputed independently; human check pending | 46.3, 48.6 |
| \(j\le(n+2)/4\); no solution for \(8\le n\le8000\) by the kernel unit alone, independent of the sieve | Proposition; Computation | 45.2, 45.4.1 |
| Brocard–Ramanujan restated as a regulator lower bound for one family of real quadratic fields | Open, well-posed | 45.8, 47.2 |
| An explicit octonionic model of Nebe's extremal 72-dimensional lattice | Theorem, certified (construction scheme Nebe's) | 29.4, 35.5 |
| \(\Lambda_-\cong\Omega_7(-1)\); the octonion index shift is the symplectic automorphism of order 7 of a K3 surface | Theorem | 50.2, 51.1 |
| Registry 12's \(W\) is a scalar of the Leech lattice in Hurwitz coordinates: it generates the centre of a \(6{\cdot}\mathrm{Suz}\) | Proposition (class Cited) | 56.3 |
| \(E_8\) is a rank-1 Hermitian lattice over the maximal order \(\mathcal H\otimes\mathbb Z[\tfrac{1+\sqrt{-7}}2]\): form \(\operatorname{Tr}\operatorname{trd}(c\,x\,y^*)\) with an explicit \(c\), \(\operatorname{nrd}c=1/14\); Hermitian group of order 6 | Proposition (existence probably folklore) | 56.7, 57.3 |
| An explicit two-sided isometry from Wilson's quaternionic to his octonionic Leech lattice: right \(\mathcal H\) to \(\rho(\mathcal H)\), left \(\omega\) to a three-cycle of \(2{\cdot}A_7\); the octonion \(s\) becomes a block matrix of Eisenstein units | Computation | 56.8, 57.4 |
| The 70 elements of \(2{\cdot}A_7\) of \(W\)'s type split 56 left and 14 right: each oval carries a Hurwitz order acting on the quaternion algebra of its complementary line | Theorem | 56.6, 57.2 |
| Every element of \(W(F_4)\) acts on Wilson's quaternionic Leech lattice through a monomial automorphism; the slot permutations are \(\mathrm{PGL}_2(5)\) on \(\mathbb P^1(\mathbb F_5)\) | Computation; corrects 56.4 | 57.1 |
| In the prime word in \(\mathrm{PSL}_2(\mathbb Z)\), twin gaps are where the relation \((ST)^3=1\) fires; the reduction counts prime constellations at Hardy–Littlewood rates, with constants from the twin-admissible box | Theorem; Computation to \(10^8\) | 58.3, 58.6 |
| The 1152 and 675 coincidences are counting and 3-smoothness; the Logged registry entries are ordinary at their base rates | Correction; Computation | 20.2, 53, 54 |
| In the reduced prime word, absorptions equal twins plus quadruplets plus quintuplets minus sextuplets, and merges equal sextuplets, for every \(x\); the boundary point \(\xi\) is irrational | Theorem (uses only admissibility mod 3 and 5) | 59.2, 59.3 |
| Twins fill the twin-admissible box more evenly than random placement; Hardy–Littlewood 4-tuple constants, whose local factors at \(p\mid q\) are the box's own axes, predict the spread with no free parameters for ten moduli to \(10^9\) | Identity; Proposition conditional on Hardy–Littlewood; Computation | 59.5, 59.6 |
| For Kaprekar's routine on prime factors with weighted places (a base-free form), \(f(n)<n\) for every \(n\) exactly when the weights grow no faster than doubling; then every orbit collapses to 0. The primorial weights sit on that edge at primes and break at three and four factors | Theorem | 60.4 |
| For the base-free Kaprekar map under the primorial weights (capped at \(29\#\)), the growth set \(\{n:f(n)\ge n\}\) has natural density 0: every member has \(n/P(n)<64{,}463{,}596{,}641\) and at most 36 prime factors; for three to five prime factors it is described exactly | Theorem; Theorem, computer-assisted | 61.2.5, 61.2.8, 61.2.9 |
| The image of \(p^r(p+g)^s\) under the base-free Kaprekar map does not depend on \(p\); for every twin prime pair, \(p^4(p+2)^5\) and \(p^5(p+2)^4\) never reach 0, and for 16 gaps \(g\le200\) every such power reaches 0. For starts in \([2^{20},2^{22})\) containing a prime pair of gap \(g\le63\), no gap moves survival by 3 standard errors | Theorem; Theorem, computer-assisted; Computation | 61.8.1, 61.8.3, 61.8.5, 61.8.6 |

---

## Classification (same standard as Master 11)

| Grade | Meaning |
|---|---|
| Theorem / Proposition / Lemma | Proved. Proof given or classical. |
| Identity | Direct integer equality. |
| Census / Computation | Exact arithmetic on a stated finite range. Default range \(4\le n\le 14\). |
| Correction | Repair of a recorded figure. The old statement is named. |
| Refuted | A previously entertained identification shown false. |
| Logged | Two constructions hit the same integer; no generating map. Not promoted, not discarded. |
| Open | Well-posed, unproved. |

No floating-point value supports a promoted claim. Class numbers of real quadratic fields are from OEIS A003649, not computed here.

---

## Brocard–Ramanujan, with sources

Equation \(n!+1=m^2\). Known solutions \((n,m)=(4,5),\ (5,11),\ (7,71)\). Brocard 1876/1885; Ramanujan 1913; Erdős conjectured no others (Guy D25; Erdős problem 398). Overholt 1993: a weak abc conjecture implies finitely many. No further \(n\le 10^{15}\): Gupta 1935 (\(n\le 63\)); Berndt–Galway, *Ramanujan J.* 4 (2000), \(10^9\); Peters 2006, \(4\cdot 10^9\); Matson 2017, \(10^{12}\); Epstein–Glickman 2020, \(10^{15}\). OEIS A146968, A216071, A085692. This document’s own census is \(4\le n\le 14\); its hunter (Supplement 44) covers \(1\le n\le 10^9\) and \(10^{15}-10^6\le n<10^{15}+10^8\), and its kernel-unit test (Supplement 45) covers \(4\le n\le 8000\) without the sieve.

---

## Independent verification (no explorer)

In Python, PARI, Sage, or Magma:

```python
import math
def is_square(n):
    r = math.isqrt(n)
    return r * r == n

for n in range(4, 15):
    print(n, is_square(math.factorial(n) + 1))
# True only at 4, 5, 7
```

Period of \(\sqrt{n!}\) equals 2 at exactly those three \(n\) in the range. Kernel: write \(n!=S^2 K\) with \(K\) square-free; \(K\) is OEIS A055204. Carmichael: \(\lambda(5040)=12\), \(\lambda(720720)=60\), \(\lambda(n!)=12\) only for \(n=6,7\) among \(n\le 12\).

PARI one-liners: `core(n!)` is \(K_n\); `quadunit(4*core(n!))` is the fundamental unit of the order \(\mathbb{Z}[\sqrt{K_n}]\) of discriminant \(4K_n\), which is the order this document uses (not the maximal order when \(K_n\equiv 1\pmod 4\); see Remark 3.3); the period comes from the integer \((m,d,a)\)-loop in `scripts/verify.gp`, not from `contfrac(sqrt(n!))`, which is floating (Appendix P). *Correction 19.1.*

Quaternion and octonion checks (Supplements 56–57): `python3 scripts/quaternionic_leech.py` (standard library, exact, 46 checks, about 3 to 4 minutes). Prime word in the modular group (Supplement 58): `python3 scripts/prime_word_psl2z.py` (standard library, 22 checks, about 20 seconds). Twin-admissible box, reduction theorem and twin variance law (Supplement 59): `python3 scripts/twin_box_variance.py` (standard library, 18 checks, about 20 seconds; `FULL=1` adds the \(10^9\) counts: 19 checks, about 75 seconds). Base-free Kaprekar maps and the collapse criterion (Supplement 60): `python3 scripts/kaprekar_collapse.py` (standard library, 29 checks, about 10 seconds; `FULL=1` adds the recorded controls: 36 checks, about 10 seconds). Supplement 61 (the growth set, survival census, geometric weights and prime-gap rules) has no certificate yet (Open 61.12(6)); its data files are in [research/kaprekar/](../research/kaprekar/).

---

## Contents of the mathematics

0. Notation  
1. Kernel decomposition (Legendre, recurrence, A055204, 720/1440, 1008/1080, radians)  
2. Continued fractions and Pell units (Theorem 2.1, \(n=13\), Prop 2.5)  
3. Field unit versus order unit (\(71+\sqrt{5040}=(6+\sqrt{35})^2\))  
4. Wall \(V_k=S_n\)  
5. The case \(k=2\) (the \(Z\)-quadratic)  
6. 2-adic lifting (conductor \(k\) versus adic \(k\))  
7. Zsigmondy; Open 7.3  
8. Status  
9. Identities on 5040 (\(\lambda\), CRT, sandwich, cells, 4159, Cayley, Leech kissing)  
10. Classification instrument (91 families; not a theorem)  
11. What this document is not  
12. Code map (optional; the explorer)  
13. Session record 17–18 September 2026  
14. Archive map (Master 10 and 11)  
P. PARI/GP verification (appendix)  
15–61. Supplements, 22 September – 9 December 2026  
R. Registry 1–159 (Master 11)  

The sections that follow are the lemma record in full.

---

