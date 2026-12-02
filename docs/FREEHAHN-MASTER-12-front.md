# The Freehahn Framework — Master Supplement 12

**Factorial kernels, the Brocard–Pell dictionary, and the Carmichael exponent of \(7!\)**

Perception Research Group · David Freehahn · New Philadelphia, Ohio  
18 September 2026

*The current statements of the framework, with the definitions in force, are collected without revision history in the baseline [FREEHAHN-FRAMEWORK.md](FREEHAHN-FRAMEWORK.md). This file is the working record behind it.*

This file is the document. It does not depend on the explorer, on a URL, or on `freehahn_master-11.tex`. Save it as Markdown (`.md`) or plain text. The explorer, when used, regenerates the finite censuses from integer arithmetic; the theorems are the statements below.

The \(n!\) machine is one chapter. The registry of Master 11, entries 1–159, is §R of [FREEHAHN-MASTER-12.md](FREEHAHN-MASTER-12.md). The statements are in [freehahn_master-11.tex](freehahn_master-11.tex). Supplements 15 through 55 follow §14 and Appendix P in the full file; §R is last.

---

## How this sits against Master 11

*Master Reference 11* (`freehahn_master-11.tex`, 11 September 2026) is the archive of \(\mathbb{Z}/5040\mathbb{Z}\): totient 1152, CRT gears \(16,9,5,7\), cells \(\{11,29,41\}\), sandwich \(S(5040)\), Brocard as the involution \(71^2\equiv 1\pmod{5040}\), Heegner–Wagstaff–NMC census. Load-bearing claims there keep their grades (Theorem, Computational Result, Cited, Correction, Refuted, Logged, Open).

This supplement is the \(n!\) machine that Master 11 did not write: \(n!=S_n^2 K_n\), continued fractions of \(\sqrt{n!}\), units of \(\mathbb{Q}(\sqrt{K_n})\), Legendre parity, Carmichael \(\lambda(n!)\). Reducing modulo 5040 sees only the fibre \(n=7\). Until a generating map from \(\mathbb{Z}[\sqrt{n!}]\) to \(\mathbb{Z}/5040\mathbb{Z}\) is written, the two documents are not merged.

**Correction to Master 11, Registry 157.** The registry states \(\lambda(720720)=5!=120\). Directly \(\lambda(55440)=\lambda(720720)=60=5!/2\). \(\lambda(9017)=630=7!/8\) is correct. Brocard search bound in Registry 87 is \(10^9\); the literature bound is \(n\le 10^{15}\).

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

Equation \(n!+1=m^2\). Known solutions \((n,m)=(4,5),\ (5,11),\ (7,71)\). Brocard 1876/1885; Ramanujan 1913; Erdős conjectured no others (Guy D25; Erdős problem 398). Overholt 1993: a weak abc conjecture implies finitely many. No further \(n\le 10^{15}\): Gupta 1935 (\(n\le 63\)); Berndt–Galway, *Ramanujan J.* 4 (2000), \(10^9\); Peters 2006, \(4\cdot 10^9\); Matson 2017, \(10^{12}\); Epstein–Glickman 2020, \(10^{15}\). OEIS A146968, A216071, A085692. This document’s own census is \(4\le n\le 14\).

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
15–55. Supplements, 22 September – 29 November 2026  
R. Registry 1–159 (Master 11)  

The sections that follow are the lemma record in full.

---

