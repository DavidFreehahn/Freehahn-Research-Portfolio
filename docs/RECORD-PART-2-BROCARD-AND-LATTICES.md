# Research record, Part 2: Brocard, Pell and the lattices

*One record in two parts: [Part 1, Foundations](RECORD-PART-1-FOUNDATIONS.md) and [Part 2, Brocard, Pell and the lattices](RECORD-PART-2-BROCARD-AND-LATTICES.md); start from [the record's start page](README.md). Part 1 was earlier called Master Reference 11 and Part 2 Master Supplement 12: in the text below, "Master 11" means Part 1 and "Master 12" means Part 2.*

**Factorial kernels, the Brocard–Pell dictionary, and the Carmichael exponent of $`7!`$**

Perception Research Group · David Freehahn · New Philadelphia, Ohio  
18 September 2026

*The current statements of the framework, with the definitions in force, are collected without revision history in the baseline [CURRENT-RESULTS.md](CURRENT-RESULTS.md). This file is the working record behind it.*

This file is the document. It does not depend on the explorer, on a URL, or on `RECORD-PART-1-FOUNDATIONS.tex`. Save it as Markdown (`.md`) or plain text. The explorer, when used, regenerates the finite censuses from integer arithmetic; the theorems are the statements below.

The $`n!`$ machine is **one chapter**. Master 11 remains the archive of $`\mathbb{Z}/5040\mathbb{Z}`$. Its registry, entries 1–159 with the status of each, is §R of this file. The statements are in [RECORD-PART-1-FOUNDATIONS.tex](RECORD-PART-1-FOUNDATIONS.tex), in this same folder, and readable in [RECORD-PART-1-FOUNDATIONS.md](RECORD-PART-1-FOUNDATIONS.md). Supplements 15 through 61, after §14 and Appendix P, are the 22 September – 9 December computations and reviews; the registry §R is last. They are not postponed until Brocard is closed.

---

## How this sits against Master 11

*Master Reference 11* (`RECORD-PART-1-FOUNDATIONS.tex`, 11 September 2026) is the archive of $`\mathbb{Z}/5040\mathbb{Z}`$: totient 1152, CRT gears $`16,9,5,7`$, cells $`\{11,29,41\}`$, sandwich $`S(5040)`$, Brocard as the involution $`71^2\equiv 1\pmod{5040}`$, Heegner–Wagstaff–NMC census. Load-bearing claims there keep their grades (Theorem, Computational Result, Cited, Correction, Refuted, Logged, Open).

This supplement is the $`n!`$ machine that Master 11 did not write: $`n!=S_n^2 K_n`$, continued fractions of $`\sqrt{n!}`$, units of $`\mathbb{Q}(\sqrt{K_n})`$, Legendre parity, Carmichael $`\lambda(n!)`$. Reducing modulo 5040 sees only the fibre $`n=7`$. Until a generating map from $`\mathbb{Z}[\sqrt{n!}]`$ to $`\mathbb{Z}/5040\mathbb{Z}`$ is written, the two documents are not merged.

**Correction to Master 11, Registry 157.** The registry states $`\lambda(720720)=5!=120`$. Directly $`\lambda(55440)=\lambda(720720)=60=5!/2`$. $`\lambda(9017)=630=7!/8`$ is correct. Brocard search bound in Registry 87 is $`10^9`$; the literature bound is $`n\le 10^{15}`$.

---

## Highlights (9 December 2026)

Graded headline results of Masters 11–12. Each row points to the statement; the grade is the record's, not a summary of it.

| Result | Grade | Where |
|---|---|---|
| A solution of $`n!+1=m^2`$ with $`n\ge2\cdot10^6`$ has unit exponent $`j\in\{1,2,3,6\}`$ | Theorem, computer-assisted; constants recomputed independently; human check pending | 46.3, 48.6 |
| $`j\le(n+2)/4`$; no solution for $`8\le n\le8000`$ by the kernel unit alone, independent of the sieve | Proposition; Computation | 45.2, 45.4.1 |
| Brocard–Ramanujan restated as a regulator lower bound for one family of real quadratic fields | Open, well-posed | 45.8, 47.2 |
| An explicit octonionic model of Nebe's extremal 72-dimensional lattice | Theorem, certified (construction scheme Nebe's) | 29.4, 35.5 |
| $`\Lambda_-\cong\Omega_7(-1)`$; the octonion index shift is the symplectic automorphism of order 7 of a K3 surface | Theorem | 50.2, 51.1 |
| Registry 12's $`W`$ is a scalar of the Leech lattice in Hurwitz coordinates: it generates the centre of a $`6{\cdot}\mathrm{Suz}`$ | Proposition (class Cited) | 56.3 |
| $`E_8`$ is a rank-1 Hermitian lattice over the maximal order $`\mathcal H\otimes\mathbb Z[\tfrac{1+\sqrt{-7}}2]`$: form $`\mathop{\mathrm{Tr}}\nolimits \mathop{\mathrm{trd}}\nolimits (c\,x\,y^*)`$ with an explicit $`c`$, $`\mathop{\mathrm{nrd}}\nolimits c=1/14`$; Hermitian group of order 6 | Proposition (existence probably folklore) | 56.7, 57.3 |
| An explicit two-sided isometry from Wilson's quaternionic to his octonionic Leech lattice: right $`\mathcal H`$ to $`\rho(\mathcal H)`$, left $`\omega`$ to a three-cycle of $`2{\cdot}A_7`$; the octonion $`s`$ becomes a block matrix of Eisenstein units | Computation | 56.8, 57.4 |
| The 70 elements of $`2{\cdot}A_7`$ of $`W`$'s type split 56 left and 14 right: each oval carries a Hurwitz order acting on the quaternion algebra of its complementary line | Theorem | 56.6, 57.2 |
| Every element of $`W(F_4)`$ acts on Wilson's quaternionic Leech lattice through a monomial automorphism; the slot permutations are $`\mathrm{PGL}_2(5)`$ on $`\mathbb P^1(\mathbb F_5)`$ | Computation; corrects 56.4 | 57.1 |
| In the prime word in $`\mathrm{PSL}_2(\mathbb Z)`$, twin gaps are where the relation $`(ST)^3=1`$ fires; the reduction counts prime constellations at Hardy–Littlewood rates, with constants from the twin-admissible box | Theorem; Computation to $`10^8`$ | 58.3, 58.6 |
| The 1152 and 675 coincidences are counting and 3-smoothness; the Logged registry entries are ordinary at their base rates | Correction; Computation | 20.2, 53, 54 |
| In the reduced prime word, absorptions equal twins plus quadruplets plus quintuplets minus sextuplets, and merges equal sextuplets, for every $`x`$; the boundary point $`\xi`$ is irrational | Theorem (uses only admissibility mod 3 and 5) | 59.2, 59.3 |
| Twins fill the twin-admissible box more evenly than random placement; Hardy–Littlewood 4-tuple constants, whose local factors at $`p\mid q`$ are the box's own axes, predict the spread with no free parameters for ten moduli to $`10^9`$ | Identity; Proposition conditional on Hardy–Littlewood; Computation | 59.5, 59.6 |
| For Kaprekar's routine on prime factors with weighted places (a base-free form), $`f(n)<n`$ for every $`n`$ exactly when the weights grow no faster than doubling; then every orbit collapses to 0. The primorial weights sit on that edge at primes and break at three and four factors | Theorem | 60.4 |
| For the base-free Kaprekar map under the primorial weights (capped at $`29\#`$), the growth set $`\{n:f(n)\ge n\}`$ has natural density 0: every member has $`n/P(n)<64{,}463{,}596{,}641`$ and at most 36 prime factors; for three to five prime factors it is described exactly | Theorem; Theorem, computer-assisted | 61.2.5, 61.2.8, 61.2.9 |
| The image of $`p^r(p+g)^s`$ under the base-free Kaprekar map does not depend on $`p`$; for every twin prime pair, $`p^4(p+2)^5`$ and $`p^5(p+2)^4`$ never reach 0, and for 16 gaps $`g\le200`$ every such power reaches 0. For starts in $`[2^{20},2^{22})`$ containing a prime pair of gap $`g\le63`$, no gap moves survival by 3 standard errors | Theorem; Theorem, computer-assisted; Computation | 61.8.1, 61.8.3, 61.8.5, 61.8.6 |

---

## Classification (same standard as Master 11)

| Grade | Meaning |
|---|---|
| Theorem / Proposition / Lemma | Proved. Proof given or classical. |
| Identity | Direct integer equality. |
| Census / Computation | Exact arithmetic on a stated finite range. Default range $`4\le n\le 14`$. |
| Correction | Repair of a recorded figure. The old statement is named. |
| Refuted | A previously entertained identification shown false. |
| Logged | Two constructions hit the same integer; no generating map. Not promoted, not discarded. |
| Open | Well-posed, unproved. |

No floating-point value supports a promoted claim. Class numbers of real quadratic fields are from OEIS A003649, not computed here.

---

## Brocard–Ramanujan, with sources

Equation $`n!+1=m^2`$. Known solutions $`(n,m)=(4,5),\ (5,11),\ (7,71)`$. Brocard 1876/1885; Ramanujan 1913; Erdős conjectured no others (Guy D25; Erdős problem 398). Overholt 1993: a weak abc conjecture implies finitely many. No further $`n\le 10^{15}`$: Gupta 1935 ($`n\le 63`$); Berndt–Galway, *Ramanujan J.* 4 (2000), $`10^9`$; Peters 2006, $`4\cdot 10^9`$; Matson 2017, $`10^{12}`$; Epstein–Glickman 2020, $`10^{15}`$. OEIS A146968, A216071, A085692. This document’s own census is $`4\le n\le 14`$; its hunter (Supplement 44) covers $`1\le n\le 10^9`$ and $`10^{15}-10^6\le n<10^{15}+10^8`$, and its kernel-unit test (Supplement 45) covers $`4\le n\le 8000`$ without the sieve.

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

Period of $`\sqrt{n!}`$ equals 2 at exactly those three $`n`$ in the range. Kernel: write $`n!=S^2 K`$ with $`K`$ square-free; $`K`$ is OEIS A055204. Carmichael: $`\lambda(5040)=12`$, $`\lambda(720720)=60`$, $`\lambda(n!)=12`$ only for $`n=6,7`$ among $`n\le 12`$.

PARI one-liners: `core(n!)` is $`K_n`$; `quadunit(4*core(n!))` is the fundamental unit of the order $`\mathbb{Z}[\sqrt{K_n}]`$ of discriminant $`4K_n`$, which is the order this document uses (not the maximal order when $`K_n\equiv 1\pmod 4`$; see Remark 3.3); the period comes from the integer $`(m,d,a)`$-loop in `scripts/verify.gp`, not from `contfrac(sqrt(n!))`, which is floating (Appendix P). *Correction 19.1.*

Quaternion and octonion checks (Supplements 56–57): `python3 scripts/quaternionic_leech.py` (standard library, exact, 46 checks, about 3 to 4 minutes). Prime word in the modular group (Supplement 58): `python3 scripts/prime_word_psl2z.py` (standard library, 22 checks, about 20 seconds). Twin-admissible box, reduction theorem and twin variance law (Supplement 59): `python3 scripts/twin_box_variance.py` (standard library, 18 checks, about 20 seconds; `FULL=1` adds the $`10^9`$ counts: 19 checks, about 75 seconds). Base-free Kaprekar maps and the collapse criterion (Supplement 60): `python3 scripts/kaprekar_collapse.py` (standard library, 29 checks, about 10 seconds; `FULL=1` adds the recorded controls: 36 checks, about 10 seconds). Supplement 61 (the growth set, survival census, geometric weights and prime-gap rules) has no certificate yet (Open 61.12(6)); its data files are in [research/kaprekar/](../research/kaprekar/).

---

## Contents of the mathematics

0. Notation  
1. Kernel decomposition (Legendre, recurrence, A055204, 720/1440, 1008/1080, radians)  
2. Continued fractions and Pell units (Theorem 2.1, $`n=13`$, Prop 2.5)  
3. Field unit versus order unit ($`71+\sqrt{5040}=(6+\sqrt{35})^2`$)  
4. Wall $`V_k=S_n`$  
5. The case $`k=2`$ (the $`Z`$-quadratic)  
6. 2-adic lifting (conductor $`k`$ versus adic $`k`$)  
7. Zsigmondy; Open 7.3  
8. Status  
9. Identities on 5040 ($`\lambda`$, CRT, sandwich, cells, 4159, Cayley, Leech kissing)  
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


## 0. Notation

- $`n! = S_n^2 K_n`$ with $`K_n`$ square-free and $`S_n \ge 1`$. Call $`S_n`$ the conductor and $`K_n`$ the kernel.
- $`\mathbb{Z}[\sqrt{K_n}]`$ is an order in $`\mathbb{Q}(\sqrt{K_n})`$. $`\mathbb{Z}[\sqrt{n!}] = \mathbb{Z}[S_n\sqrt{K_n}]`$ is the suborder of conductor $`S_n`$.
- $`\varepsilon_K = u + v\sqrt{K_n}`$ denotes a fundamental unit of $`\mathbb{Z}[\sqrt{K_n}]`$, i.e. a generator of the norm-$`\pm 1`$ solutions of $`x^2 - K_n y^2 = \pm 1`$ of least $`x>1`$. (If $`K_n \equiv 1 \pmod{4}`$, the maximal order may be strictly larger; the explorer uses $`\mathbb{Z}[\sqrt{K_n}]`$.)
- $`\varepsilon_K^k = U_k + V_k \sqrt{K_n}`$. Then $`V_k=v\,L_k`$, where $`(L_k)`$ is the Lucas sequence with $`P=2u`$, $`Q=N(\varepsilon_K)`$. (Correction 43.8(5): Remark 7.4 used to call it $`U_k`$, the letter already used here for the rational part.)
- Pell unit of a positive non-square $`D`$: the least convergent $`x/y`$ of $`\sqrt{D}`$ with $`x^2 - D y^2 = \pm 1`$.
- $`\tau(2)`$: least positive $`k`$ with $`V_k`$ even.
- $`\nu_2`$: 2-adic valuation. $`s_2(n)`$: sum of binary digits of $`n`$.
- Brocard–Ramanujan: integer solutions of $`n! + 1 = m^2`$. Known solutions $`(n,m) = (4,5),\ (5,11),\ (7,71)`$.

---

## 1. Kernel decomposition

**Identity 1.1.** For $`n \ge 1`$, writing $`n! = \prod_p p^{e_p}`$,

```math
S_n = \prod_p p^{\lfloor e_p/2 \rfloor},\qquad
K_n = \prod_{e_p\ \mathrm{odd}} p.
```

Census:

| n | $`S_n`$ | $`K_n`$ | $`n!`$ |
|--:|--:|--:|--:|
| 4 | 2 | 6 | 24 |
| 5 | 2 | 30 | 120 |
| 6 | 12 | 5 | 720 |
| 7 | 12 | 35 | 5040 |
| 8 | 24 | 70 | 40320 |
| 9 | 72 | 70 | 362880 |
| 10 | 720 | 7 | 3628800 |
| 11 | 720 | 77 | 39916800 |
| 12 | 1440 | 231 | 479001600 |
| 13 | 1440 | 3003 | 6227020800 |
| 14 | 10080 | 858 | 87178291200 |

**Identity 1.2 (Legendre / de Polignac).** For a prime $`p`$,

```math
\nu_p(n!)=\sum_{k\ge 1}\Bigl\lfloor\frac{n}{p^k}\Bigr\rfloor=\frac{n-s_p(n)}{p-1},
```

where $`s_p(n)`$ is the sum of the base-$`p`$ digits of $`n`$. In particular $`\nu_2(n!)=n-s_2(n)`$, and $`\nu_2(S_n)=\lfloor\nu_2(n!)/2\rfloor`$. Verified for $`4\le n\le 19`$ at $`p=2`$, and for all $`p\le n`$ at $`n=7,10,12,13,16`$.

A prime $`p\le n`$ divides $`K_n`$ if and only if $`\nu_p(n!)`$ is odd (Proposition 1.8). Hence the kernel step is Legendre parity, not a separate mechanism.

Instances: $`\nu_*(7!)=(4,2,1,1)`$ for $`p=2,3,5,7`$, so $`7!=2^4\cdot3^2\cdot5\cdot7=5040`$. $`\nu_3(13!)=5`$ (odd), $`\nu_2(13!)=10`$ (even), so $`3\mid K_{13}`$ and $`2\nmid K_{13}`$. Trailing zeros of $`n!`$ in base $`10`$ equal $`\nu_5(n!)=\min(\nu_2,\nu_5)`$. The exponent $`\lambda(n!)`$ jumps at $`n=8`$ because $`\nu_2(8!)=7\ge 5`$, so $`\lambda(2^7)=32`$ enters the lcm (Computation 9.1.2).

**Proposition 1.7 (kernel step).** Write $`n! = S_n^2 K_n`$ with $`K_n`$ square-free. For the next integer, write $`n+1 = u^2 v`$ with $`v`$ square-free, and set $`g=\gcd(K_n,v)`$. Then

```math
S_{n+1} = S_n\cdot u\cdot g,\qquad
K_{n+1} = \frac{K_n}{g}\cdot\frac{v}{g}.
```

Primes in $`v`$ that already sit in $`K_n`$ complete to squares and move into $`S`$. Primes in $`v`$ that do not sit in $`K_n`$ adjoin to the square-free pool. Verified for $`4\le n\le 14`$.

*Proof* (43.1). $`(n+1)!=(S_nu)^2K_nv=(S_nug)^2\,(K_n/g)(v/g)`$. The factors $`K_n/g`$ and $`v/g`$ are square-free and coprime: a prime dividing both divides $`g`$, so its square would divide $`K_n`$. □

**Identity 1.3.** Instances of 1.7:

- $`9\to10`$: $`10=2\cdot5`$, $`K_9=70=2\cdot5\cdot7`$, $`g=10`$, so $`S_{10}=72\cdot10=720`$ and $`K_{10}=7`$. Also $`10!=7\cdot(6!)^2`$.
- $`11\to12`$: $`12=2^2\cdot3`$, $`u=2`$, $`v=3`$, $`g=1`$, so $`S_{12}=720\cdot2=1440`$ and $`K_{12}=7\cdot11\cdot3=231`$.
- $`12\to13`$: $`13`$ prime, $`g=1`$, so $`S_{13}=1440`$ and $`K_{13}=231\cdot13=3003=3\cdot7\cdot11\cdot13=3\cdot1001`$.

Thus $`1001=7\cdot11\cdot13`$ is the product of the three primes remaining to the first power in $`13!`$, not a base-$`10`$ pattern. The leftover $`3`$ is the square-free part of $`12`$. Also $`6!\cdot1001=7!\cdot11\cdot13=720720`$.

**Proposition 1.8 (square-free part of $`n!`$).** $`K_n`$ is the square-free part of $`n!`$, OEIS [A055204](https://oeis.org/A055204): $`K_n = \mathrm{core}(n!) = n!/S_n^2`$. It is not the radical $`\mathrm{rad}(n!)`$, which is the primorial of primes $`\le n`$ ([A007947](https://oeis.org/A007947)$`(n!)`$, [A034386](https://oeis.org/A034386)). A prime $`p\le n`$ divides $`K_n`$ if and only if $`\nu_p(n!)`$ is odd.

Primes in $`(n/2,n]`$ have $`\nu_p=1`$, so they always divide $`K_n`$. Their product is [A055773](https://oeis.org/A055773). Write $`K_n = F_n\cdot L_n`$ with $`F_n=`$ A055773$`(n)`$ and leftover $`L_n=K_n/F_n`$ (the small primes with odd valuation). At $`n=13`$: $`F_{13}=7\cdot11\cdot13=1001`$, $`L_{13}=3`$.

By 1.7, $`K_{m^2}=K_{m^2-1}`$ (the step $`m^2=u^2\cdot 1`$ does not change $`K`$). Direct: $`K_8=K_9=70`$, $`K_{15}=K_{16}=1430`$, $`K_{24}=K_{25}`$.

Asymptotic: $`\log K_n \sim n\log 2`$ (Greathouse on A055204; Broughan, *Integers* 2 (2002), A.10). The Chebyshev expansion $`\log K_n \approx \sum_{k\ge 1}(-1)^{k+1}\theta(n/k)`$ (Jagy) is exact on the primes $`p>\sqrt n`$ (smaller primes have $`\nu_p(n!)\ne\lfloor n/p\rfloor`$). Its leading term is $`\theta(n)-\theta(n/2)\sim n/2`$, and the alternating series sums toward $`n\log 2`$. (Correction 43.8(4): the leading term was given as $`(n/2)\log 2`$.)

**Identity 1.4.** Twin-admissible residues modulo $`5040`$ number $`360=8\cdot 3\cdot 3\cdot 5`$ (master, product formula). Integer multiples, not a rotation group:

```math
720 = 2\cdot 360 = 6! = S_{10},\qquad
1440 = 4\cdot 360 = S_{12},\qquad
180 = 360/2.
```

$`180`$ is also $`\mathrm{period}(\sqrt{13!})`$ and $`180\mid 5040`$ ($`5040=180\cdot 28`$). $`1440\nmid 5040`$. Writing $`720^\circ`$ or $`1440^\circ`$ as skateboard turns uses a circle of $`360`$ degrees; the $`360`$ in the master is a residue count. There is no substitution $`S_n \mapsto e^{2\pi i S_n/360}`$ that enters the Pell equation.

**Identity 1.5.** $`72=S_9=8\cdot 9`$. The covering $`72\times 70=5040`$. Hex torus $`1008=5040/5=T(24,12)=14\cdot 72`$. Then $`1008+72=15\cdot 72=1080`$. Factorizations: $`1008=2^4\cdot 3^2\cdot 7`$, $`1080=2^3\cdot 3^3\cdot 5`$. $`\gcd(1080,5040)=360`$, and $`1080\nmid 5040`$. Replacing $`1008`$ by $`1080`$ leaves $`\mathbb{Z}/5040\mathbb{Z}`$. Digit permutation $`1008\leftrightarrow 1080`$ is base $`10`$.

**Identity 1.9 (radians).** Interpreting an integer $`k`$ as degrees gives $`\theta=k\pi/180`$. Then $`e^{i\theta}=1`$ for $`k\in\{360,720,1440,1080\}`$ and $`e^{i\pi}=-1`$ for $`k=180`$. The only cyclotomic hit in this list is $`72^\circ=2\pi/5`$, landing in $`\mathbb{Q}(\zeta_5)=\mathbb{Q}(\sqrt{5})`$, which is already $`K_6=5`$. $`1008^\circ`$ reduces to the same field because $`1008=14\cdot 72`$. Multiplying a conductor by $`\pi/180`$ adjoins a transcendental and does not enter $`x^2-n!\,y^2=1`$. The map $`k\mapsto e^{ik\pi/180}`$ factors through $`\mathbb{Z}/360\mathbb{Z}`$ and sends every multiple of $`360`$ to $`1`$, so it cannot distinguish $`S_{10}=720`$ from $`0`$.

**Remark 1.6.** See Proposition 1.8. $`K_n`$ is $`n`$-smooth and unbounded: $`\log K_n\sim n\log 2`$.

---

## 2. Continued fractions and Pell units

Let $`D > 0`$ be non-square, $`a_0=\lfloor\sqrt{D}\rfloor`$, $`\delta=D-a_0^2`$. Then $`1\le\delta\le 2a_0`$. Write $`\sqrt{D}=[a_0;\overline{a_1,\ldots,a_\ell}]`$. The last partial quotient is always $`a_\ell=2a_0`$. The convergent $`p_{\ell-1}/q_{\ell-1}`$ (indexing $`p_{-2}=0,p_{-1}=1`$) satisfies $`p^2-D q^2=(-1)^\ell`$; if $`\ell`$ is even this is $`+1`$, if odd the $`+1`$ solution is at $`2\ell-1`$.

**Proposition 2.0 (period 2).** $`\mathrm{period}(\sqrt{D})=2`$ if and only if $`\delta\ge 2`$ and $`\delta\mid 2a_0`$. (If $`\delta=1`$, that is $`D=a_0^2+1`$, then $`\sqrt{D}=[a_0;\overline{2a_0}]`$ has period $`1`$; Correction 22.2.) In that case
```math
\sqrt{D}=\bigl[a_0;\overline{2a_0/\delta,\ 2a_0}\bigr].
```
In particular $`\delta=2a_0`$ if and only if $`D=a_0(a_0+2)`$ if and only if $`D+1=(a_0+1)^2`$ if and only if the repeating block is $`\overline{1,\ 2a_0}`$.

*Proof.* The first complete quotient has $`d_1=\delta`$ and $`a_1=\lfloor 2a_0/\delta\rfloor`$. If $`\delta\mid 2a_0`$ and $`\delta\ge 2`$, set $`t=2a_0/\delta\le a_0<2a_0`$. Then $`a_1=t`$, the next state is $`m=a_0`$, $`d=1`$, $`a=2a_0`$, and the following state returns to $`(a_0,\delta,t)`$. Conversely, period 2 forces the palindromic last term $`2a_0`$ at $`d=1`$, which is exactly $`\delta\mid 2a_0`$; and $`a_1\neq 2a_0`$ forces $`\delta\ge 2`$. □

Counterexamples to “period 2 $`\Rightarrow`$ $`D=a_0(a_0+2)`$”: $`\sqrt{39}=[6;\overline{4,12}]`$ ($`\delta=3\mid 12`$); $`\sqrt{6}=[2;\overline{2,4}]`$ ($`3!=6`$, $`\delta=2\mid 4`$).

**Proposition 2.0.1 (classical, $`\sqrt{D}`$).** Let $`D>0`$ not a square, $`a_0=\lfloor\sqrt{D}\rfloor`$, $`\ell=\mathrm{period}(\sqrt{D})`$. Then:

1. (Lagrange.) The CF is eventually periodic; quadratic irrationals are exactly the eventually periodic CFs.
2. (Galois.) $`a_0+\sqrt{D}`$ is reduced ($`-1<\overline{a_0+\sqrt{D}}<0`$) and purely periodic. Hence $`\sqrt{D}=[a_0;\overline{a_1,\ldots,a_{\ell-1},2a_0}]`$ with a preperiod of length 1.
3. (Palindrome.) $`(a_1,\ldots,a_{\ell-1})`$ is a palindrome, and $`a_\ell=2a_0`$. Intermediate partial quotients satisfy $`a_i\le a_0`$.
4. (Pell via the period.) The convergent $`p_{\ell-1}/q_{\ell-1}`$ solves $`x^2-Dy^2=(-1)^\ell`$. If $`\ell`$ is odd this is the negative Pell unit; the $`+1`$ unit is then $`p_{2\ell-1}/q_{2\ell-1}`$ (Correction 43.8(2): this said "at $`2\ell`$"). If $`\ell`$ is even, $`x^2-Dy^2=-1`$ has no solution, and $`p_{\ell-1}/q_{\ell-1}`$ is the $`+1`$ unit.
5. Complete quotients are $`(\sqrt{D}+P_i)/Q_i`$ with $`Q_i\mid(D-P_i^2)`$ and $`0<Q_i\le 2a_0`$. The term $`2a_0`$ occurs exactly when $`Q_i=1`$ and $`P_i=a_0`$.

These are standard (e.g. Waldschmidt, *Diophantine approximation on linear algebraic groups*, course notes; Rockett–Szűsz). They are the engine of Theorem 2.1 and Census 2.2, not a new test.

**Proposition 2.0.2.** For every $`n\ge 4`$, $`\mathrm{period}(\sqrt{n!})`$ is even, and $`x^2-n!\,y^2=-1`$ has no integer solution.

*Proof.* If $`y`$ is even then $`x^2\equiv-1\pmod 4`$, impossible. If $`y`$ is odd and $`n\ge 4`$ then $`n!\equiv 0\pmod 4`$, so $`x^2\equiv-1\pmod 4`$, again impossible. Thus there is no negative Pell unit. Proposition 2.0.1(4) forces $`\ell`$ even. □

(The same obstruction is $`n!\equiv 0\pmod 8`$ for $`n\ge 6`$, still only $`-1\pmod 4`$ is needed.) At $`n=2`$, period 1 is odd and $`1^2-2\cdot 1^2=-1`$. At $`n=3`$, period 2 is even; $`x^2-6y^2=-1`$ fails separately mod 8.

**Identity 2.0.3.** $`\sqrt{D}=[a_0;\overline{1,2a_0}]`$ if and only if $`D=(a_0+1)^2-1`$. Equivalently, the Brocard-form CF is exactly the CF of $`\sqrt{m^2-1}`$. In particular $`\sqrt{35}=[5;\overline{1,10}]`$ and $`\sqrt{5040}=[70;\overline{1,140}]`$ are the same *shape* because $`35=6^2-1`$ and $`5040=71^2-1`$, which is Correction 2.1.2.

**Theorem 2.1.** The following are equivalent for $`n \ge 2`$ (Correction 43.8(1): at $`n=1`$, $`1!=1`$ is a square, so (2) and (3) are undefined):

1. $`n! + 1 = m^2`$ for some integer $`m > 1`$.
2. $`\sqrt{n!} = [a_0;\overline{1,\ 2a_0}]`$ with $`m = a_0+1`$.
3. The $`+1`$ Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ has $`y=1`$.

Bare period length 2 is **not** in the list.

*Proof.* (1)$`\Rightarrow`$(3): $`m^2-n!\cdot 1^2=1`$. Any smaller positive $`y`$ is impossible, so $`(m,1)`$ is the $`+1`$ unit. (3)$`\Rightarrow`$(1): immediate. (1)$`\Rightarrow`$(2): $`m-1<\sqrt{n!}<m`$, so $`a_0=m-1`$ and $`\delta=n!-a_0^2=2a_0`$. Proposition 2.0 gives the block $`\overline{1,2a_0}`$. (2)$`\Rightarrow`$(1): $`p_1/q_1=(a_0+1)/1`$ and $`p_1^2-n!=1`$. □

**Correction 2.1.1.** An earlier wording of Theorem 2.1 listed $`\mathrm{period}(\sqrt{n!})=2`$ as a fourth equivalent. That is the case $`\delta\mid 2a_0`$ of Proposition 2.0, strictly weaker than $`\delta=2a_0`$. Factorial instance: $`n=3`$, period 2, $`3!+1=7`$ not square. The code path `isPeriodTwoBrocardForm` already required the block $`\overline{1,2a_0}`$; the theorem statement did not.

On $`4\le n\le 20`$, period 2 occurs only at the three Brocard rows (those have $`\delta=2a_0`$). That is a census, not a proof that $`n!`$ never again hits $`\delta\mid 2a_0`$ with $`\delta\neq 2a_0`$.

**Census 2.2.** Period of $`\sqrt{n!}`$:

| n | $`a_0`$ | period | Pell $`(x,y)`$ | Brocard |
|--:|--:|--:|---|:--:|
| 4 | 4 | 2 | (5, 1) | yes |
| 5 | 10 | 2 | (11, 1) | yes |
| 6 | 26 | 4 | (161, 6) | no |
| 7 | 70 | 2 | (71, 1) | yes |
| 8 | 200 | 16 | (31752504001, 158131255) | no |
| 9 | 602 | 48 | 30-digit $`y`$ | no |
| 10 | 1904 | 8 | (8193151, 4301) | no |
| 11 | 6317 | 4 | (246401, 39) | no |
| 12 | 21886 | 56 | 48-digit $`y`$ | no |
| 13 | 78911 | 180 | 127-digit $`y`$ | no |
| 14 | 295259 | 44 | $`y = 1.0106\times 10^{32}`$ | no |

Period is not monotone.

**Computation 2.7 (three continued fractions attached to $`n!`$).** They are not the same object.

1. $`\mathrm{period}(\sqrt{n!})`$ is OEIS A064025 (Labos 2001): $`n=2,3,\ldots`$ gives $`1,2,2,2,4,2,16,48,8,4,56,180,44,156,300,7936,\ldots`$. Census 2.2 is the slice $`n=4..14`$. The last partial quotient is always $`2a_0`$ (palindrome theorem for $`\sqrt{D}`$); OEIS A218088 is therefore $`2\lfloor\sqrt{n!}\rfloor`$, not an independent sequence. The first partial quotient is $`a_1=\lfloor 2a_0/\delta\rfloor`$ with $`\delta=n!-a_0^2`$. Brocard is $`\delta=2a_0`$, equivalently $`a_1=1`$ and period 2 (Proposition 2.0). At $`n=3`$, $`\delta=2`$, $`a_1=2`$, period 2, not Brocard.

2. $`\mathrm{period}(\sqrt{n!+1})`$ is A078145, and $`\mathrm{period}(\sqrt{n!-1})`$ is A078146. At a Brocard $`n`$, $`n!+1`$ is square, so A078145 vanishes (period 0). Dual of Theorem 2.1(1): Brocard iff A078145$`(n)=0`$. At $`n=3`$, A078145$`(3)=4`$ ($`\sqrt7=[2;\overline{1,1,1,4}]`$).

3. Stieltjes’ continued fraction for $`\log\Gamma(z)`$ (and Luschny’s variants) approximates $`n!`$. It is a Padé/QD expansion of the Stirling series, not a CF of the quadratic irrational $`\sqrt{n!}`$, and it does not enter the Pell equation.

The field of $`\sqrt{n!}`$ is $`\mathbb{Q}(\sqrt{K_n})`$, but the CF of $`\sqrt{n!}=S_n\sqrt{K_n}`$ is not in general the CF of $`\sqrt{K_n}`$. The pair that shows it is $`\mathrm{period}(\sqrt{231})=2`$, $`\mathrm{period}(\sqrt{12!})=56`$. Also $`\mathrm{period}(\sqrt7)=4`$, $`\mathrm{period}(\sqrt{10!})=8`$; $`\mathrm{period}(\sqrt5)=1`$, $`\mathrm{period}(\sqrt{6!})=4`$.

**Correction 2.1.2.** $`\mathrm{period}(\sqrt{35})=2`$, not 4. $`\sqrt{35}=[5;\overline{1,10}]`$, the same period-2 Brocard form as $`\sqrt{5040}=[70;\overline{1,140}]`$, because $`6^2-35\cdot 1^2=1`$. At $`n=7`$ the field and order CFs *coincide*. The field/order distinction there is the unit identity $`71+\sqrt{5040}=(6+\sqrt{35})^2`$, not the period. The $`\sqrt{35}`$ vs $`\sqrt{5040}`$ period pair is withdrawn.

Euler’s expansion $`e=[2;\overline{1,2k,1}]`$ uses even integers $`2k`$, not $`n!`$.

The ratio $`\delta/(2a_0)`$ on $`2\le n\le 20`$ is 1 exactly at the three Brocard rows and at no other. The upward gap $`(a_0+1)^2-n!`$ is 1 at those rows, 9 at $`n=6`$, 81 at $`n=8`$, and then grows. That gap is $`2a_0+1-\delta`$.

**Computation 2.8 ($`n=21=F_8`$).** Not Brocard ($`\mathrm{issquare}(21!+1)=\mathrm{false}`$; already inside the $`10^{15}`$ search). Independent of the 13-million period:

```math
21!=51090942171709440000,\quad a_0=7147792818,\quad \delta=2657058876,\quad \delta\nmid 2a_0,\quad a_1=5.
```

Kernel (Legendre): $`K_{21}=969969=3\cdot7\cdot11\cdot13\cdot17\cdot19`$, leftover $`21=3\cdot7`$, forced $`11\cdot13\cdot17\cdot19=46189`$, $`S_{21}=7257600=2^9\cdot3^4\cdot5^2\cdot7=7!\,S_{13}`$. Period of $`\sqrt{K_{21}}`$ is 36. Field unit $`N=+1`$, $`v`$ 17 digits. Conductor $`k=\mathrm{lcm}(128,81,10,7)=362880=9!`$ (verified $`V_k\equiv 0\pmod{S_{21}}`$; no proper listed divisor works). Adic 2-index $`128`$. Then $`k>n+1=22`$ and $`k>30`$, so Proposition 7.1 applies: this row is automatic Zsigmondy, not Type C undershoot. Period of $`\sqrt{21!}`$ is A064025$`(21)=13469268`$ (not recomputed). Pell $`y`$ of $`21!`$ was not computed. $`n=21`$ is not a Fibonacci copy of $`n=13`$.

**Computation 2.4.** At $`n=13`$, $`a_0=\lfloor\sqrt{13!}\rfloor=78911=7\cdot 11273`$, period $`180`$, and $`|y|`$ has $`127`$ decimal digits ($`\log_{10} y \approx 126.263`$). $`127 \nmid y`$ and $`127 \nmid x`$. Digit length is a base-$`10`$ function of $`y`$. Separately, $`71 \mid y`$ with valuation $`1`$, and $`x\equiv 1\pmod{71}`$. Also $`x\equiv 1\pmod{1440}`$ with $`1440=S_{13}`$, and the leftover of $`Y`$ after primes $`\le 13`$ equals $`y`$ (no prime $`\le 13`$ divides $`y`$). The congruence $`71\mid y`$ occurs at no other $`n`$ in $`4\le n\le 14`$.

**Computation 2.9 ($`71\mid y`$ past $`n=14`$; $`n=21`$).** Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ at the convergent $`p_{\ell-1}`$ (even period). $`71>n`$ on this range, so $`71\mid y\Leftrightarrow x\equiv\pm 1\pmod{71}`$ (Prop 2.5).

| n | period | $`71\mid y`$ | $`x\bmod 71`$ | $`127\mid y`$ | $`x\bmod 127`$ |
|--:|--:|:--:|--:|:--:|--:|
| 13 | 180 | yes | $`1`$ | no | 63 |
| 14 | 44 | no | 26 | no | 119 |
| 15 | 156 | no | 26 | no | 8 |
| 16 | 300 | no | 2 | no | 0 |
| 17 | 7936 | yes | $`1`$ | yes | $`-1`$ |
| 18 | 10388 | yes | $`1`$ | yes | $`1`$ |
| 19 | 11516 | yes | $`1`$ | no | 21 |
| 20 | 9104 | yes | $`1`$ | no | 33 |
| 21 | 13469268 | yes | $`1`$ | yes | $`1`$ |
| 22 | 2684084 | yes | $`1`$ | yes | $`1`$ |
| 23 | 2418800 | yes | $`1`$ | yes | $`1`$ |

On every yes-row for 71, also $`x\equiv 1\pmod{71^2}`$ (checked mod 5041). At $`n=21`$, $`v_{71}(y)=1`$. So $`71\mid y`$ is not a Fibonacci marker and not unique to $`n=13`$; it is the first occurrence, then a gap $`n=14,15,16`$, then all of $`17\le n\le 23`$. $`127\mid y`$ is irregular (off at 19, 20). Neither is computed for $`n\ge 24`$ here (A064025 periods jump).

Kernel at $`n=21`$: rank of 71 in $`V_k(\varepsilon_K)`$ is 35, of 127 is 63; both divide $`k=362880`$, so $`71\mid Y`$ and $`127\mid Y`$. Rank 35 is not the Pell period 180 of $`n=13`$.

The $`k>n+1`$ column at $`n=21`$ is 2-adic: $`\tau(2)=1`$, $`\nu_2(S_{21})=9`$, adic index 128 already exceeds $`22`$; conductor $`\mathrm{lcm}(128,81,10,7)=362880`$. Same clause as $`n=13`$ (adic $`16>14`$, cond $`48`$), larger because $`\nu_2(S)`$ grew.

**Computation 2.10 ($`n=17`$, emirp of 71 tagged base 10).** Digit reversal $`17\leftrightarrow 71`$ is a base-$`10`$ relation. It is not used below. The row is computed because Computation 2.9 first hits $`71\mid y`$ at $`n=13`$, gaps $`14`$–$`16`$, then $`n=17`$.

```math
17!=355687428096000,\quad a_0=18859677,\quad \delta=11551671,\quad \delta\nmid 2a_0,\quad a_1=3.
```
Period of $`\sqrt{17!}`$ is $`7936`$ (A064025; last term $`2a_0=37719354`$). Not Brocard.

Kernel: $`\nu_2(17!)=15`$ odd, so $`2\mid K_{17}`$.
```math
K_{17}=24310=2\cdot5\cdot11\cdot13\cdot17,\quad
\text{leftover }=10,\quad
\text{forced }=11\cdot13\cdot17=2431,
```
```math
S_{17}=120960=2^7\cdot 3^3\cdot 5\cdot 7=84\cdot 1440.
```
Field: $`\sqrt{K_{17}}=[155;\overline{1,10,1,310}]`$, period 4, unit $`1871+12\sqrt{24310}`$ ($`N=+1`$, $`v=12=S_7`$).

Conductor: valuation ranks $`2^{7}\mapsto 32`$, $`3^{3}\mapsto 9`$, $`5\mapsto 5`$, $`7\mapsto 4`$,
```math
k=\mathrm{lcm}(32,9,5,4)=1440=S_{13}.
```
Verified $`V_{1440}\equiv 0\pmod{S_{17}}`$, and $`k=720`$ fails. Then $`k=1440>18=n+1`$, so Proposition 7.1 applies (same clause as $`n=13`$ and $`n=21`$, not Type C). Adic 2-index $`32>18`$ already.

Pell of $`\mathbb{Z}[\sqrt{17!}]`$: $`71\mid y`$ with $`x\equiv 1\pmod{71}`$ and $`x\equiv 1\pmod{71^2}`$; $`127\mid y`$ with $`x\equiv -1\pmod{127}`$ (Computation 2.9). Kernel ranks: $`71\mapsto 36\mid 1440`$, $`127\mapsto 32\mid 1440`$, so both divide $`Y`$. Rank of 17 is 17, which does not divide $`1440`$, so $`17\nmid Y`$ (17 already sits in $`K`$).

Primes $`p\le 5000`$ dividing $`Y`$ and not dividing $`S_{17}`$ include $`19,23,29,31,37,43,47,59,71,73,79,89,101,107,127,\ldots,1871,\ldots`$. Automatic extra primes, as required by $`k>n+1`$.

$`\mathrm{ord}_{71}(17)=10`$, $`71\equiv 3\pmod{17}`$. Neither is an emirp identity in $`\mathbb{Z}`$. The content of the row is $`k=1440=S_{13}`$ and $`v=12=S_7`$, both kernel constants from smaller $`n`$, not a digit reversal.

**Proposition 2.5.** Let $`x^2 - n!\, y^2 = 1`$ with $`y>0`$, and let $`p`$ be an odd prime. Then $`\gcd(x-1,x+1)\mid 2`$. Hence:

1. If $`p > n`$, then $`p\nmid n!`$, so $`p\mid y`$ if and only if $`x\equiv \pm 1\pmod p`$.
2. If $`x\equiv 1\pmod p`$ and $`p>n`$, then $`v_p(x+1)=0`$ and $`v_p(x-1)=2v_p(y)\ge 2`$, so $`x\equiv 1\pmod{p^2}`$.
3. If $`x\equiv -1\pmod p`$ and $`p>n`$, then $`x\equiv -1\pmod{p^2}`$.

*Proof.* $`(x-1)(x+1)=n!\, y^2`$. For odd $`p`$, $`p`$ cannot divide both $`x-1`$ and $`x+1`$. If $`p>n`$ then $`p\nmid n!`$, so the full even valuation of $`p`$ on the right sits on $`y^2`$ and therefore on exactly one of $`x\pm 1`$. □

At $`n=13`$, $`71>13`$, so $`71\mid y`$ is equivalent to $`x\equiv \pm1\pmod{71}`$, and then to $`x\equiv \pm1\pmod{71^2}`$. Here the sign is $`+`$: $`x\equiv 1\pmod{71^2}`$ (valuation $`v_{71}(y)=1`$, $`v_{71}(x-1)=2`$). The reason is Proposition 43.7: the rank of 71 is 12, it divides the conductor index $`k=48`$, and $`48/12=4`$ is even. (Correction 43.8(3): this paragraph gave the equivalence with $`x\equiv1`$ alone; the sign $`-`$ occurs at $`n=17`$, $`p=127`$.)

Census of Brocard $`m\in\{5,11,71\}`$ dividing later $`y`$, $`n\le 14`$: $`5\mid y`$ at $`n=8,9`$ (here $`5<n`$, so (1) does not apply); $`11\mid y`$ at $`n=10`$ with $`x\equiv -1\pmod{11}`$; $`71\mid y`$ at $`n=13`$ with $`x\equiv 1\pmod{71}`$. Three points, no closed pattern.

**Identity 2.6.** $`71\equiv 3\pmod 4`$, so the circle $`u^2+v^2=1`$ over $`\mathbb{F}_{71}`$ has $`72`$ points. Reducing $`x^2-13!\,y^2=1`$ modulo $`71`$ uses $`7!\equiv -1\pmod{71}`$, hence $`x^2+(7y)^2\equiv 1\pmod{71}`$. The condition $`71\mid y`$ is the pair of points $`(\pm 1,0)`$ on that circle. Count $`72`$ is $`p+1`$, also equal to $`S_9`$ and to the width of the $`72\times 70`$ covering of $`5040`$. Equality of counts is not a map of units.

**Identity 2.3.** The three Brocard units and their minimal polynomials:

| n | m | $`\sqrt{n!}`$ | polynomial |
|--:|--:|---|---|
| 4 | 5 | $`[4;\overline{1,8}]`$ | $`x^2-10x+1`$ |
| 5 | 11 | $`[10;\overline{1,20}]`$ | $`x^2-22x+1`$ |
| 7 | 71 | $`[70;\overline{1,140}]`$ | $`x^2-142x+1`$ |

---

## 3. Field unit versus order unit

**Proposition 3.1.** For every $`n\ge3`$, the $`+1`$ Pell unit $`X + Y\sqrt{n!}`$ of $`\mathbb{Z}[\sqrt{n!}]`$ equals $`\varepsilon_K^k`$, where $`k`$ is the least positive integer with $`S_n \mid V_k`$. Equivalently $`X = U_k`$ and $`Y S_n = V_k`$.

*Proof:* Proposition 43.2 (units of an order). It fails at $`n=2`$, where $`1+\sqrt2`$ has norm $`-1`$. (Correction 43.3: this was recorded as a census only, "for each $`n`$ in the census", although Theorem 4.1 used it for every $`n`$.) Also verified on the census by matching $`(U_k, V_k)`$ against the independently computed Pell unit of $`n!`$.

Census of $`k`$, $`\varepsilon_K`$, class number $`h(\mathbb{Q}(\sqrt{K_n}))`$ (OEIS A003649):

| n | $`\varepsilon_K`$ | $`N(\varepsilon_K)`$ | k | $`h`$ |
|--:|---|--:|--:|--:|
| 4 | $`5+2\sqrt{6}`$ | +1 | 1 | 1 |
| 5 | $`11+2\sqrt{30}`$ | +1 | 1 | 2 |
| 6 | $`2+\sqrt{5}`$ | −1 | 4 | 1 |
| 7 | $`6+\sqrt{35}`$ | +1 | 2 | 2 |
| 8 | $`251+30\sqrt{70}`$ | +1 | 4 | 2 |
| 9 | $`251+30\sqrt{70}`$ | +1 | 12 | 2 |
| 10 | $`8+3\sqrt{7}`$ | +1 | 6 | 1 |
| 11 | $`351+40\sqrt{77}`$ | +1 | 2 | 1 |
| 12 | $`76+5\sqrt{231}`$ | +1 | 24 | — |
| 13 | $`274+5\sqrt{3003}`$ | +1 | 48 | — |
| 14 | $`703+24\sqrt{858}`$ | +1 | 12 | — |

**Identity 3.2.** $`71 + \sqrt{5040} = (6+\sqrt{35})^2`$. Direct: $`(6+\sqrt{35})^2 = 36+12\sqrt{35}+35 = 71+12\sqrt{35}`$ and $`12\sqrt{35}=\sqrt{5040}`$.

**Remark 3.3.** For $`n=6`$, the maximal-order unit of $`\mathbb{Q}(\sqrt{5})`$ is $`\varphi=(1+\sqrt{5})/2`$. The explorer uses the unit of $`\mathbb{Z}[\sqrt{5}]`$, namely $`2+\sqrt{5}=\varphi^3`$, norm $`-1`$. The exponent $`k=4`$ is measured against $`\mathbb{Z}[\sqrt{5}]`$, consistent with the order $`\mathbb{Z}[\sqrt{720}]`$.

**Remark 3.4.** Class number does not detect Brocard: $`h(\mathbb{Q}(\sqrt{5}))=1`$ and $`6!`$ fails; $`h(\mathbb{Q}(\sqrt{35}))=2`$ and $`7!`$ hits; $`h(\mathbb{Q}(\sqrt{70}))=2`$ and both $`8!`$ and $`9!`$ fail. Dirichlet’s formula $`h\log\varepsilon = \sqrt{\Delta}\, L(1,\chi)/2`$ governs the *field* unit. $`8!`$ and $`9!`$ share $`\mathbb{Q}(\sqrt{70})`$; the field unit is constant while $`k`$ goes from 4 to 12.

---

## 4. The reduction $`V_k = S_n`$

**Theorem 4.1.** For $`n\ge3`$, Brocard holds at $`n`$ if and only if $`V_k = S_n`$, where $`k`$ is the least integer with $`S_n \mid V_k`$.

*Proof.* By Proposition 3.1 (proved for every $`n\ge3`$ in 43.2), $`V_k = Y S_n`$. Brocard is $`Y=1`$ (Theorem 2.1(3)). □ At $`n=2`$ the statement is false: $`V_1=1=S_2`$, but $`2!+1=3`$ is not a square (Correction 43.3).

Write $`Y = V_k / S_n`$. If a prime $`p > n`$ divides $`Y`$, then $`p`$ divides $`V_k`$ and cannot divide $`S_n`$ ($`S_n`$ is $`n`$-smooth), so $`V_k \ne S_n`$.

**Census 4.2.** After dividing every integer $`2,\ldots,n`$ out of $`Y`$, leftover $`R_n`$:

| n | k | $`V_k = S_n`$? | $`Y`$ | $`R_n`$ | obstruction |
|--:|--:|:--:|---|---|---|
| 4 | 1 | yes | 1 | 1 | Brocard |
| 5 | 1 | yes | 1 | 1 | Brocard |
| 6 | 4 | no | 6 | 1 | $`Y>1`$, $`n`$-smooth |
| 7 | 2 | yes | 1 | 1 | Brocard |
| 8 | 4 | no | 158131255 | $`>1`$ | prime $`>8`$ in $`Y`$ |
| 9 | 12 | no | 30-digit | $`>1`$ | prime $`>9`$ in $`Y`$ |
| 10 | 6 | no | 4301 | $`>1`$ | 11, 17, 23 divide $`Y`$ |
| 11 | 2 | no | 39 | 13 | $`13>11`$ |
| 12 | 24 | no | 48-digit | $`>1`$ | prime $`>12`$ in $`Y`$ |
| 13 | 48 | no | 127-digit | $`>1`$ | prime $`>13`$ in $`Y`$ |
| 14 | 12 | no | 33-digit | $`>1`$ | prime $`>14`$ in $`Y`$ |

**Corollary 4.3.** There is no Brocard solution for $`8 \le n \le 14`$.

This is a finite verification, not a proof for all $`n \ge 8`$.

---

## 5. The case $`k=2`$

Assume $`N(\varepsilon_K)=+1`$. Then $`V_2 = 2uv`$.

**Lemma 5.1** (corrected, 43.4). The following are equivalent:

1. $`k=2`$ and $`V_2 = S_n`$.
2. $`2uv = S_n`$ and $`u^2 - K_n v^2 = 1`$.
3. $`Z^2 + 2Z - n! = 0`$ for $`Z = 2 K_n v^2`$, with $`Z`$ a positive integer.
4. $`n! + 1`$ is a perfect square, and $`k=2`$.

Brocard alone does not imply (1)–(3): at $`n=4`$ and $`n=5`$, $`N(\varepsilon_K)=+1`$ and Brocard holds, but $`k=1`$. (Correction 43.4: item (4) used to read "$`n!+1`$ is a perfect square".)

*Proof.* (1) $`\Rightarrow`$ (2) is the definition of $`V_2`$. (2) $`\Rightarrow`$ (1): $`S_n\mid V_2`$, so $`k\le2`$; if $`k=1`$, then $`S_n\mid v\mid 2uv=S_n`$, so $`v=S_n`$ and $`2u=1`$, which is impossible. From (2): $`u = S_n/(2v)`$ (so $`2v \mid S_n`$). Substitute into the Pell equation:

```math
\frac{S_n^2}{4v^2} - K_n v^2 = 1 \implies S_n^2 - 4 K_n v^4 = 4v^2.
```

Multiply by $`K_n`$: $`n! - 4(K_n v^2)^2 = 4 K_n v^2`$. Set $`Z = 2 K_n v^2`$. Then $`n! - Z^2 = 2Z`$, i.e. $`Z^2 + 2Z - n! = 0`$. Conversely, (3) gives $`S_n^2=4v^2(K_nv^2+1)=4u^2v^2`$, which is (2). Finally (1) $`\Leftrightarrow`$ (4) is Theorem 4.1 at $`k=2`$. □

(The old proof ended "an integer $`Z`$ exists iff $`1+n!`$ is square; the converse retraces the same algebra". An integer exists, $`Z=m-1`$, but (3) asks for $`Z=2K_nv^2`$ with $`v`$ from $`\varepsilon_K`$, and at $`n=4,5`$ that fails.)

**Corollary 5.2.** Lemma 5.1 does not eliminate the case $`k=2`$ for $`n \ge 8`$. It restates Theorem 4.1 when $`k=2`$; it does not identify the case $`k=2`$ with Brocard (43.4). Independently of Brocard one may still have $`k=2`$ and $`V_2 \ne S_n`$ ($`n=11`$).

**Census 5.3.** $`k=2`$ occurs at $`n=7`$ ($`V_2=S_7=12`$) and at $`n=11`$ ($`V_2=28080 \ne 720 = S_{11}`$). No other $`k=2`$ in $`4\le n \le 14`$.

**Identity 5.4.** For $`n=7`$: $`v=1`$, $`u=6`$, $`2uv=12=S_7`$.

---

## 6. 2-adic lifting

**Proposition 6.1.** Let $`\tau = \tau(2)`$; then $`\tau\in\{1,2\}`$. For every $`n`$ (indeed every order; proof in 43.3), $`V_k`$ is odd unless $`\tau\mid k`$, and whenever $`\tau \mid k`$,

```math
\nu_2(V_k) = \nu_2(V_\tau) + \nu_2(k) - \nu_2(\tau).
```

The formula $`\nu_2(V_k) = \nu_2(k) + \nu_2(V_\tau)`$ fails whenever $`\nu_2(\tau) \ge 1`$. Counterexample: $`n=7`$, $`\tau=2`$, $`\nu_2(V_2)=2`$, not $`3`$.

**Census 6.2.** Least $`k`$ with $`\nu_2(V_k) \ge \nu_2(S_n)`$. This $`k`$ is the **adic** index. It is not the conductor index of Census 4.2.

| n | $`\nu_2(S_n)`$ | $`\tau`$ | $`\nu_2(V_\tau)`$ | adic $`k`$ | $`\lvert V_k\rvert`$ vs $`S_n`$ | cond $`k`$ |
|--:|--:|--:|--:|--:|---|--:|
| 4 | 1 | 1 | 1 | 1 | $`= 2`$ | 1 |
| 5 | 1 | 1 | 1 | 1 | $`= 2`$ | 1 |
| 6 | 2 | 2 | 2 | 2 | $`4 < 12`$ | 4 |
| 7 | 2 | 2 | 2 | 2 | $`= 12`$ | 2 |
| 8 | 3 | 1 | 1 | 4 | $`3.795\times 10^9 > 24`$ | 4 |
| 9 | 3 | 1 | 1 | 4 | $`> 72`$ | 12 |
| 10 | 4 | 2 | 4 | 2 | $`48 < 720`$ | 6 |
| 11 | 4 | 1 | 3 | 2 | $`28080 > 720`$ | 2 |
| 12 | 5 | 2 | 3 | 8 | $`\gg 1440`$ | 24 |
| 13 | 5 | 2 | 2 | 16 | $`\gg 1440`$ | 48 |
| 14 | 5 | 1 | 3 | 4 | $`> 10080`$ | 12 |

**Identity 6.4.** Conductor $`k`$ (Census 4.2) is the least exponent with $`S_n\mid V_k`$. Adic $`k`$ (Census 6.2) is the least exponent with $`\nu_2(V_k)\ge\nu_2(S_n)`$. They coincide at the three Brocard rows and at $`n=8`$. They differ elsewhere: at $`n=13`$ one has adic $`k=16`$ and cond $`k=48`$. From $`n=12`$ to $`n=13`$, $`S`$ is frozen ($`13`$ odd), both indices double, and the field changes $`\mathbb{Q}(\sqrt{231})\to\mathbb{Q}(\sqrt{3003})`$. Doubling is a computation in two sequences, not the cell offset $`12`$.

**Proposition 6.3.** 2-adic alignment $`\nu_2(V_k) \ge \nu_2(S_n)`$ is necessary for $`S_n \mid V_k`$. It does not imply $`\lvert V_k\rvert > S_n`$. Counterexample: $`n=10`$, first alignment at $`k=2`$, $`V_2=48 < 720 = S_{10}`$. The conductor index is $`k=6`$, where extra odd primes appear.

**Proposition 6.5 (adic lower bound).** Write $`\mu=\nu_2(S_n)`$ and $`\tau=\tau(2)`$. Under Proposition 6.1, the adic index $`k_2`$ satisfies
```math
k_2 \ge \tau\cdot 2^{\max(0,\,\mu-\nu_2(V_\tau))}
```
with equality for every $`n`$ (43.3; this said "with equality on $`4\le n\le 20`$"). Hence Type C ($`k\le n+1`$) forces
```math
\nu_2(V_\tau)\ge \mu-\log_2\bigl((n+1)/\tau\bigr).
```
If $`\nu_2(V_\tau)`$ is small relative to $`\mu\sim n/2`$, then $`k_2>n+1`$ and Type C is empty. This fires at $`n=13,17,18`$ ($`k_2=16,32,64`$). It does *not* fire when the kernel unit is already 2-adically aligned ($`\nu_2(V_\tau)\approx\mu`$): $`n=10,11,15,19`$. A 2-adic filter, not a lock.

---

## 7. Zsigmondy

A primitive prime divisor of $`V_k`$ is a prime $`p \mid V_k`$ that does not divide $`V_d`$ for any $`0 < d < k`$. For Lucas sequences, such a $`p`$ (when it exists) has rank of appearance $`k`$, hence $`k \mid (p \pm 1)`$ in the usual splitting, and therefore $`p \ge k-1`$. Bilu–Hanrot–Voutier: primitive prime divisors fail to exist only for a finite, classified list of indices, all $`\le 30`$, with $`k=1,2`$ in the exceptional range.

**Proposition 7.1.** If $`V_k`$ has a primitive prime divisor $`p`$ and $`k > n+1`$, then $`p \ge k-1 > n`$. Such a $`p`$ cannot divide $`S_n`$. Hence $`V_k \ne S_n`$.

**Census 7.2.** Automatic Zsigmondy ($`k > n+1`$) in the range:

| n | k | $`k > n+1`$ | $`k-1 > n`$ |
|--:|--:|:--:|:--:|
| 8 | 4 | no | no |
| 9 | 12 | yes | yes |
| 10 | 6 | no | no |
| 11 | 2 | no | no |
| 12 | 24 | yes | yes |
| 13 | 48 | yes | yes |
| 14 | 12 | no | no |

For $`n=8,10,11,14`$, Zsigmondy does not force $`p>n`$. Those rows are closed in the census by an explicit prime $`> n`$ in $`Y`$ (Census 4.2), not by Proposition 7.1.

**Remark 7.4 (Zsigmondy 1892 is not the statement used).** Zsigmondy’s theorem is for $`a^n-b^n`$ with $`a>b>0`$ coprime *integers*, exceptions $`n=1`$; $`n=2`$ and $`a+b`$ a 2-power; $`(a,b,n)=(2,1,6)`$. Bang is the case $`b=1`$. Our $`\alpha=u+v\sqrt{K_n}`$ is not an integer. The correct theorem is Bilu–Hanrot–Voutier (2001), completed by Abouzaid (2006): for a Lucas sequence $`U_m=(\alpha^m-\beta^m)/(\alpha-\beta)`$, $`U_m`$ has a primitive prime divisor for all $`m>30`$, and the finitely many defective pairs $`(m,\alpha,\beta)`$ with $`m\le 30`$ are listed. The defective *indices* (some sequence fails) are
```math
\{1,2,3,4,5,6,7,8,10,12,13,18,30\}
```
(OEIS A285314). In particular $`m=24`$ is not defective for any Lucas sequence, and $`m=48>30`$ is never defective.

Our $`L_k=V_k/v`$ is the Lucas sequence of $`\alpha=u+v\sqrt{K_n}`$, $`\beta=u-v\sqrt{K_n}`$, so $`P=2u`$, $`Q=N(\varepsilon_K)=\pm 1`$. A primitive prime divisor $`p`$ of $`L_k`$ satisfies $`p\nmid L_d`$ for $`d<k`$, hence $`k\mid(p\pm 1)`$ in the usual splitting and $`p\ge k-1`$. That is the content of Proposition 7.1, once $`k>n+1`$.

**Computation 7.5.** Against Census 4.2 / 7.2, using the field unit of $`\mathbb{Z}[\sqrt{K_n}]`$ (norm $`-1`$ allowed; at $`n=6`$ this is $`2+\sqrt5`$, not its square).

| n | $`k`$ | $`k>n+1`$ | $`k`$ defective index? | BHV forces a PPD? | PPD found in $`Y`$ (rank $`=k`$) |
|--:|--:|:--:|:--:|:--:|---|
| 8 | 4 | no | yes | no | $`126001`$ |
| 9 | 12 | yes | yes | not a priori (index listed) | $`47,\ 1351170383`$ |
| 10 | 6 | no | yes | no | $`11,\ 23`$ ($`17`$ has rank 3) |
| 11 | 2 | no | yes | no | $`3,\ 13`$ |
| 12 | 24 | yes | **no** | **yes** | $`47,\ 239,\ 25357273560097`$ |
| 13 | 48 | yes | no ($`>30`$) | **yes** | not identified ($`71\mid y`$, but the rank of 71 is 12, so 71 is not primitive; Correction 43.6) |
| 14 | 12 | no | yes | no | Census 4.2 (prime $`>14`$ in $`Y`$) |

At $`n=9`$ the parameters $`(P,Q)=(502,1)`$ are not among the six BHV $`12`$-defective pairs, so a PPD exists for that *sequence*; $`p\ge 11>9`$. That is a fact about this row, not a template for every $`n`$ with $`k=12`$.

**Corollary 7.6.** If the conductor index satisfies both $`k>30`$ and $`k>n+1`$, then BHV supplies a primitive prime divisor $`p\ge k-1>n`$, hence $`V_k\neq S_n`$. If $`k>30`$ but $`k\le n+1`$, a PPD exists with $`p\ge k-1\le n`$, so it may divide $`S_n`$; that does not kill Brocard. Proving $`k>n+1`$ for all large $`n`$ is still Open 7.3.

Classical applications of Zsigmondy/BHV that are *not* Brocard: primitive prime factors of $`2^n-1`$ (Bang; Mersenne numbers are a special case, not a classification); Carmichael’s theorem on Fibonacci ($`F_n`$ has a PPD for $`n\notin\{1,2,6,12\}`$); distinct orders of finite groups of Lie type; primitive prime divisors of repunits. None of these maps $`V_k`$ onto the 5040 Cayley table.

**Open 7.3.** Prove: for every $`n \ge 8`$, either $`k > n+1`$ and a primitive prime divisor of $`V_k`$ exists, or $`3 \le k \le n+1`$ and $`V_k`$ has a prime factor $`> n`$, or $`k=2`$ and $`2uv \ne S_n`$, or $`k=1`$ and $`v \ne S_n`$. (By Proposition 45.2 the second case may assume $`3\le k\le(n+2)/4`$, and by Theorem 46.3, for $`n\ge2\cdot10^6`$, $`k\in\{1,2,3,6\}`$. For $`n\ge29`$, Open 7.3 would follow from Open 45.8.)

This would prove Brocard–Ramanujan for $`n \ge 8`$. It is not proved here. Below $`10^{15}`$ the search already settles it; the open part is restated in 43.5.

**Proposition 7.7 (shape of a fourth solution).** Suppose $`n\ge 8`$ and $`n!+1=m^2`$. Write $`a_0=m-1`$. Then all of the following hold.

1. $`n>10^{15}`$ (Epstein–Glickman 2020). In particular $`8\le n\le 14`$ is already excluded by Corollary 4.3.
2. $`m`$ is odd and $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$, in particular $`m\equiv\pm1\pmod{64}`$; $`a_0=\lfloor\sqrt{n!}\rfloor`$, and $`\delta=n!-a_0^2=2a_0`$. (Correction 43.8(6): this said $`m\equiv\pm1,\pm7\pmod{16}`$, and $`\pm7`$ cannot occur.) Equivalently $`n!=(m-1)(m+1)`$ with $`\gcd(m-1,m+1)=2`$, and
   ```math
   \frac{n!}{4}=d(d+1),\qquad m=2d+1.
   ```
3. $`\sqrt{n!}=[a_0;\overline{1,2a_0}]`$ (Theorem 2.1). Not merely period 2 (Proposition 2.0).
4. The Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ has $`y=1`$, $`x=m`$.
5. $`Y=1`$ and $`V_k=S_n`$ (Theorem 4.1). No prime $`>n`$ divides $`V_k`$.
6. The conductor satisfies $`k\le n+1`$ (Proposition 7.1 together with Bilu–Hanrot–Voutier, since $`n>30`$; Correction 43.8(6)). Sharpened by Proposition 45.2: $`k\in\{1,2\}`$ or $`3\le k\le(n+2)/4`$; and for $`n\ge2\cdot10^6`$, by Theorem 46.3, $`k\in\{1,2,3,6\}`$.

The known solutions realise two types: $`k=1`$ ($`n=4,5`$) and $`k=2`$ ($`n=7`$; Lemma 5.1). A fourth solution is one of:

- **Type A.** $`k=1`$, $`N(\varepsilon_K)=+1`$, $`v=S_n`$. Same shape as $`n=4,5`$.
- **Type B.** $`k=2`$, $`2uv=S_n`$. Same shape as $`n=7`$. A Brocard solution by Theorem 4.1 (Lemma 5.1), not an obstruction; it needs $`d`$ or $`d+1`$ to be a square (43.9).
- **Type C.** $`3\le k\le n+1`$ and $`V_k=S_n`$ exactly. Not observed for any $`n\le 14`$. (Proposition 45.2 narrows it to $`3\le k\le(n+2)/4`$; there is no window on $`8\le n\le28`$, Computation 45.2.1. For $`n\ge2\cdot10^6`$, Theorem 46.3 leaves only $`k\in\{3,6\}`$.)

All three types are Brocard solutions (Theorem 4.1). The $`10^{15}`$ search excludes each of them below $`10^{15}`$, and none above (Correction 43.5).

**Proposition 7.8 (what a fourth solution is not).** Under the same hypothesis, none of the following can occur.

1. Period 2 with $`a_1\neq 1`$ (the $`n=3`$ form $`\overline{2,4}`$).
2. $`Y>1`$, or any prime $`p>n`$ in $`V_k`$.
3. $`k>n+1`$.
4. $`k=1`$ and $`N(\varepsilon_K)=-1`$ (that is $`n!-1=u^2`$, not Brocard).
5. (Withdrawn, 43.8(7). It read: "Adic index exceeding conductor index ... forcing extra odd primes". The adic index never exceeds the conductor index, so the item was vacuous; $`Y=1`$ is item 2.)
6. Identifications already refuted: digit length of $`y`$, $`\lambda(5040)=12`$ as cell offset, $`1440=10\cdot F_{12}`$, $`89!`$ as a Fibonacci copy of $`13!`$, radian substitution.

**Remainder 7.9.** After (7.7)–(7.8) the open set is: $`n>10^{15}`$, $`Y=1`$, $`k\le n+1`$, Type A, B, or C. Overholt (1993) under a weak abc conjecture says this set is finite; that does not describe an element. Naciri (2025) kills the case where $`m\pm 1`$ is 7-free (as reported on the Erdős problems page, #398). If that means both $`m-1`$ and $`m+1`$, the case is already empty for $`n\ge 10`$: one of $`m\pm1`$ carries $`2^{\nu_2(n!)-1}`$, and $`\nu_2(n!)\ge 8`$ exactly from $`n=10`$. (Correction 43.8(10): this said $`n\ge16`$, from $`\nu_2(n!)\ge7`$.) It does not constrain Type A–C at search scale.

What would close the remainder: show that no $`n>10^{15}`$ has $`V_k=S_n`$ for any $`1\le k\le n+1`$, Types A and B included. They are Brocard solutions exactly as Type C is, so they cannot be set aside (Correction 43.5; this paragraph said they could). No candidate $`n`$ is produced here.

**Remark 7.10 (Type C polynomials, not a proof).** For $`N(\varepsilon_K)=+1`$, $`V_k=v\,Q_k(u)`$ with $`Q_k\in\mathbb{Z}[u]`$. The identities
```math
Q_3=4u^2-1,\qquad Q_4=4u(2u^2-1)
```
are correct, and $`V_k=S_n`$ implies
```math
n!=(u^2-1)Q_k(u)^2
```
($`k=3`$: degree 6; $`k=4`$: degree 8). Two errors if this is offered as a lock:

1. $`S_n=vQ_k(u)`$, not $`S_n=Q_k(u)`$. Both $`v`$ and $`Q_k(u)`$ are $`(n/2)`$-smooth (Identity 1.1). The forced primes in $`(n/2,n]`$ divide $`u^2-1=K_nv^2`$, and cannot divide $`Q_k(u)`$ (else their exponent in $`n!`$ would be even, contradicting $`\nu_p(n!)=1`$). That constraint is real; it is not a contradiction.
2. The equation is $`n!=P_k(u)`$ with $`P_k`$ depending on $`k`$, and $`k=k(n)\in[3,n+1]`$. Luca’s finiteness for $`n!=P(x)`$ is for a *fixed* $`P`$ of degree $`\ge 2`$, and it assumes abc (the same hypothesis Overholt already used for Brocard). Finite per fixed $`k`$ is not empty Type C.

Norm $`-1`$ forces $`k`$ even (an odd power has norm $`-1`$, impossible in $`\mathbb Z[\sqrt{n!}]`$). Its forms are $`k=2`$: $`n!=4u^2(u^2+1)`$, and $`k=4`$: $`n!=16u^2(u^2+1)(2u^2+1)^2`$. (Correction 43.8(8): the example given here was $`k=3`$, which cannot occur.)

**Remark 7.11 (Berend–Harmse 2006, against $`P_k`$).** Berend–Harmse, *Trans. Amer. Math. Soc.* 358 (2006) 1741–1779, treat $`P(x)=H_n`$ for $`H_n\in\{n!,\ \mathrm{lcm}[1..n],\ p_1\cdots p_n,\ \binom{an}{n,\ldots,n}\}`$. Unconditional, for a **fixed** $`P\in\mathbb{Z}[x]`$:

1. **Irreducible, $`\deg\ge 2`$:** finitely many $`n`$ with $`P(x)=n!`$ (Thm 3.1). Brocard is $`n!=(x-1)(x+1)`$, reducible. $`P_3=(u-1)(u+1)(2u-1)^2(2u+1)^2`$, reducible. Does not apply.
2. **All exponents $`\ge 2`$:** finitely many (Thm 5.1). $`P_k`$ always has the simple factors $`u\pm 1`$ (norm $`+1`$). Does not apply.
3. **Power mass (Thm 5.2a):** if for some $`r\ge 2`$
   ```math
   \frac{1}{\deg P}\sum_{i:\,r\mid e_i} e_i\deg P_i > \lambda_r,
   ```
   with $`\lambda_2\approx 0.8431`$, $`\lambda_3\approx 0.7907`$, $`\lambda_4\approx 0.7642`$, $`\lambda_5\approx 0.7405`$, then finitely many $`n`$ with $`P(x)=n!`$. For $`N=+1`$, $`P_k=(u^2-1)Q_k^2`$ has degree $`2k`$ and even-exponent mass $`1-1/k`$. Then $`1-1/k>\lambda_2`$ iff $`k\ge 7`$. Explicitly:

   | $`k`$ | $`\deg P_k`$ | even mass $`1-1/k`$ | $`>\lambda_2`$? |
   |--:|--:|--:|:--:|
   | 2 | 4 | 0.500 | no |
   | 3 | 6 | 0.667 | no |
   | 4 | 8 | 0.750 | no |
   | 5 | 10 | 0.800 | no |
   | 6 | 12 | 0.833 | no |
   | 7 | 14 | 0.857 | **yes** |

   Their model example: $`x^r(x+1)=n!`$ is finite for $`r\ge 4`$, **open for $`r\le 3`$**. Brocard is the $`r=1`$ neighbour (two factors differing by 2). Type C at $`k=3,4,5,6`$ sits in that same open band.
4. **Large irreducible factor** (Thm 4.1 / Galois-density): needs an irr factor whose degree is a large fraction of $`\deg P`$. $`P_3`$ is a product of linears. $`P_4`$ has irr factor $`2u^2-1`$ of degree $`2/8`$. Not large.

For each **fixed** $`k\ge 7`$, Thm 5.2a gives finitely many Type C $`n`$ at that $`k`$. It does not bound those $`n`$ by $`10^{15}`$, it does not run over $`k=k(n)`$, and it leaves $`k=3,4,5,6`$ open — the whole undershoot that can fit in $`k\le n+1`$ for moderate $`n`$. Luca (abc) already gave finiteness for every fixed $`P`$ of degree $`\ge 2`$; BH is the unconditional substitute where the criteria fire.

**Computation 7.12 (Type C window, $`8\le n\le 28`$).** Type C requires conductor $`k\in[3,n+1]`$ and $`Y=1`$. Adic index $`\le n+1`$ is necessary (Prop 6.3) but not sufficient.

| n | $`\nu_2(S)`$ | $`\nu_2(v)`$ | adic $`k`$ | cond $`k`$ | $`k\le n+1`$? | $`Y=1`$? |
|--:|--:|--:|--:|--:|:--:|:--:|
| 8 | 3 | 1 | 4 | 4 | yes | no ($`126001`$) |
| 9 | 3 | 1 | 4 | 12 | no | no |
| 10 | 4 | 0 | 2 | 6 | yes | no ($`4301=11\cdot17\cdot23`$) |
| 11 | 4 | 3 | 2 | 2 | $`k=2`$ (Type B shape) | no |
| 12 | 5 | 0 | 8 | 24 | no | no |
| 13 | 5 | 0 | 16 | 48 | no | no |
| 14 | 5 | 3 | 4 | 12 | yes | no (prime $`>14`$) |
| 15 | 5 | 5 | 1 | 30 | no | no |
| 16–18 | | | | $`60,1440,2880`$ | no | no |
| 17 | 7 | 2 | 32 | 1440 | no | no |
| 19 | 8 | 5 | 8 | 1080 | no | no |
| 20 | 9 | 5 | 16 | 144 | no | no |
| 21–24 | | | $`\ge 128`$ | $`\ge 144`$ | no | no |
| 25–28 | | | $`\ge 512`$ | $`\ge`$ adic | no | — |

The only Type C *windows* in this range, using only $`k\in[3,n+1]`$, are $`n=8,10,14`$. All three have $`Y>1`$ (Census 4.2). After $`n=14`$, every computed conductor exceeds $`n+1`$ through $`n=20`$. That is a census, not a proof for $`n>20`$.

**Proposition 7.18 ($`v\mid S_n`$ is necessary).** Write $`\varepsilon_K=u+v\sqrt{K_n}`$ with $`v>0`$. Then $`V_k`$ is the coefficient of $`\sqrt{K_n}`$ in $`\varepsilon_K^k`$, so every binomial term contributing to $`V_k`$ has odd powers of $`v`$. In particular $`v\mid V_k`$ for all $`k\ge 1`$. Therefore $`V_k=S_n`$ (Type A, B, or C) implies $`v\mid S_n`$.

*Consequences.*

1. $`v`$ is $`n`$-smooth. Primes dividing $`S_n`$ have $`\nu_p(n!)\ge 2`$, hence $`p\le n/2`$. So $`v`$ is $`(n/2)`$-smooth.
2. If any prime factor of $`v`$ exceeds $`n`$, then $`n`$ is not Brocard and not Type C.
3. On $`8\le n\le 20`$, $`v\nmid S_n`$ at $`n=8,9,15,16,19,20`$. Those rows cannot be Type C, independently of the size of $`Y`$. In particular $`n=8`$ was a $`k\le n+1`$ window in Computation 7.12; it is **not** a Type C candidate ($`v=30\nmid 24=S_8`$).

**Computation 7.19 (tight Type C window).** Necessary: $`v\mid S_n`$ and $`3\le k\le n+1`$. On $`8\le n\le 20`$ the only survivors are $`n=10`$ ($`v=3\mid 720`$, $`k=6\le 11`$) and $`n=14`$ ($`v=24\mid 10080`$, $`k=12\le 15`$). Both have a prime $`>n`$ in $`Y`$ (Census 4.2). No other Type C candidate in this range.

**Proposition 7.13 (what Open 7.3 actually is; corrected in 43.5).** Type A ($`k=1`$, $`v=S_n`$, $`N=+1`$) is $`u^2-n!=1`$. Types B ($`k=2`$, $`V_2=S_n`$) and C ($`3\le k\le n+1`$, $`V_k=S_n`$) are Brocard solutions by Theorem 4.1, exactly as Type A is. Therefore:

1. On $`8\le n\le 10^{15}`$, no type occurs (Epstein–Glickman with Theorem 4.1).
2. A fourth solution has $`n>10^{15}`$ and is of Type A, B or C. None of the three is excluded there.
3. Every type satisfies $`k\le n+1`$ and $`v\mid S_n`$ with $`v`$ $`(n/2)`$-smooth (7.18), together with the congruences and the parity criterion of 43.5.

Open 7.3 is Brocard–Ramanujan for $`n>10^{15}`$. It is **not** reduced to Type C. (Correction 43.5: this proposition said Types A and B "are not a separate family to kill", and that Open 7.3 "is reduced to Type C with a smooth-$`v`$ constraint".) BH 5.2a leaves $`k=3,4,5,6`$ of Type C open, and nothing here addresses $`k=1,2`$. No $`n`$ is produced.

Norm $`+1`$ polynomials remain the algebraic form of Type C, not a lock:

```math
\begin{align*}
k=3&\colon& n!&=(u^2-1)(4u^2-1)^2,\\
k=4&\colon& n!&=16u^2(u^2-1)(2u^2-1)^2,\\
k=5&\colon& n!&=(u^2-1)(16u^4-12u^2+1)^2,\\
k=6&\colon& n!&=4u^2(u^2-1)(16u^4-16u^2+3)^2.
\end{align*}
```

**Proposition 7.23 ($`k=3`$, 3-adic and size).** Assume $`N=+1`$ and Type C at $`k=3`$, so $`n!=(u^2-1)(4u^2-1)^2`$. Then $`u`$ is odd ($`u`$ even makes $`n!`$ odd). Write $`\alpha=\nu_3(u^2-1)`$, $`\beta=\nu_3(4u^2-1)`$, $`\mu_3=\nu_3(n!)`$. For $`n\ge 3`$, $`3\nmid u`$ (else neither factor is divisible by $`3`$), hence $`\alpha\ge 1`$, and $`\mu_3=\alpha+2\beta`$. Also $`4u^2-1=4(u^2-1)+3`$, so $`\beta=1`$ whenever $`\alpha>1`$. Therefore:

- if $`\alpha=1`$ then $`\mu_3`$ is odd;
- if $`\alpha>1`$ then $`\mu_3=\alpha+2\ge 4`$.

In particular $`\mu_3=2`$ (even and $`<4`$) is impossible. That is $`n\in\{6,7,8\}`$. Independently, $`2u+1\le n`$ implies $`u\le\lfloor(n-1)/2\rfloor`$ and $`n!<16u^6\le 16\lfloor(n-1)/2\rfloor^6`$, which is false for every $`n\ge 8`$. Hence $`2u+1>n`$. Since $`2u+1\mid n!`$, every prime factor of $`2u+1`$ is $`\le n`$, so $`2u+1`$ is composite and $`n`$-smooth.

**Proposition 7.24 ($`k=4`$, size).** Assume $`N=+1`$ and Type C at $`k=4`$, so $`n!=16u^2(u^2-1)(2u^2-1)^2`$. If $`2u^2-1\le n`$ then $`n!<4n^2(n+1)^2`$, false for $`n\ge 8`$. Hence $`2u^2-1>n`$, and $`2u^2-1`$ is composite $`n`$-smooth.

**Proposition 7.25 ($`k=3`$, smoothness).** From $`S_n=v(4u^2-1)`$, the integer $`4u^2-1`$ divides $`S_n`$ (Correction 43.8(9): this said $`S_n\cdot 3^{O(1)}`$). Primes dividing $`S_n`$ satisfy $`\nu_p(n!)\ge 2`$, hence $`p\le n/2`$. Thus $`2u-1`$ and $`2u+1`$ are $`(n/2)`$-smooth. Combined with 7.23, they are a pair of $`(n/2)`$-smooth odd integers differing by $`2`$, both $`> n-2`$.

**Proposition 7.26 ($`k=5,6`$, size).** The same envelope as 7.23–7.24:

- $`k=5`$: $`n!=(u^2-1)(16u^4-12u^2+1)^2`$. If $`16u^4-12u^2+1\le n`$ then $`n!< n^{5/2}/4`$, false for $`n\ge 8`$.
- $`k=6`$: $`n!=4u^2(u^2-1)(16u^4-16u^2+3)^2`$. If $`16u^4-16u^2+3\le n`$ then $`n!< n^3/4`$, false for $`n\ge 8`$.

**Computation 7.28 ($`k=3`$, Størmer list, $`8\le n\le 32`$).** The $`(n/2)`$-smooth odd pairs differing by $`2`$ were enumerated up to $`2(n!)^{1/6}`$ (Størmer 1897; Lehmer, *Illinois J. Math.* 8 (1964)). None satisfy $`(u^2-1)(4u^2-1)^2=n!`$. For $`n\ge 16`$ the largest such pair in the list is already smaller than $`2(n!)^{1/6}`$ (245 through $`n=25`$; 1575 through $`n=32`$), so the polynomial cannot hold. At $`n=10,14`$ a pair exists in range ($`(25,27)`$, $`(243,245)`$) and fails equality.

**Proposition 7.29 ($`k=4`$, coprimeness).** Under Type C at $`k=4`$, $`S_n=4uv(2u^2-1)`$. Then $`\gcd(2u^2-1,u)=1`$ and, from $`u^2-Kv^2=1`$, $`\gcd(2u^2-1,v)=\gcd(2Kv^2+1,v)=1`$. Hence $`2u^2-1\mid S_n`$, so $`2u^2-1`$ is $`(n/2)`$-smooth, and $`>n`$ by 7.24.

**Computation 7.30 ($`k=4`$, $`8\le n\le 20`$).** Direct scan: no integer $`u`$ with $`2u^2-1`$ $`(n/2)`$-smooth and $`16u^2(u^2-1)(2u^2-1)^2=n!`$.

**Remark 7.27 (what Størmer does not close).** Størmer 1897: for each fixed smoothness bound the list of consecutive smooth pairs is finite and given by Pell equations. Shorey–Tijdeman 1976: $`P(f(m))\gg\log\log m`$ for a polynomial $`f`$ with at least two distinct roots. Applied to $`4x^2-1`$ that is only $`P(4u^2-1)\gg\log\log u`$, weaker than $`2u+1>n`$. Neither is a uniform proof that $`k=3`$ never occurs for all $`n\ge 8`$. Computations 7.28 and 7.30 are finite censuses.

**Proposition 7.32 (Lehmer 1964).** Let $`P=\{q_1<\cdots<q_t\}`$ be primes with $`q_1=2`$, and $`Q`$ the $`P`$-smooth positive integers. Write $`M=\max\bigl(3,(q_t+1)/2\bigr)`$.

1. (Algorithm.) Every consecutive pair in $`Q`$ is of the form $`\bigl((x_n-1)/2,(x_n+1)/2\bigr)`$ where $`(x_n,y_n)`$ is the $`n`$-th positive solution of $`x^2-2A y^2=1`$ for some square-free $`A\in Q\setminus\{2\}`$ and $`1\le n\le M`$, and $`y_n\in Q`$. There are $`2^t-1`$ such Pell equations. Størmer used $`3^t-2^t`$.
2. (Count.) The number of pairs is at most $`(2^t-1)M`$. This is OEIS [A002071](https://oeis.org/A002071) for $`q_t=p_t`$: $`1,4,10,23,40,68,108,167,241,345,482,653,869`$ through $`t=13`$ ($`q_t=41`$).
3. (Table.) Lehmer computed the complete list for $`q_t=41`$ ($`t=13`$, $`869`$ pairs). The explorer regenerates the list for $`q_t\le 11`$ and matches A002071; it does not recompute the $`869`$-row table.
4. (Gap $`2`$.) Consecutive *odd* $`P`$-smooth integers are the pairs $`(x-1,x+1)`$ from $`x^2-D y^2=1`$ with $`D`$ square-free in $`Q\setminus\{1\}`$, the same $`M`$. Type C at $`k=3`$ requires such a pair with $`P=`$ primes $`\le n/2`$.

Lehmer’s $`q_t=41`$ table would make the $`k=3`$ search finite for all $`n\le 82`$ ($`n/2\le 41`$). That table is not ingested here. The count bound is not a size bound: Hua’s estimate on the least Pell solution gives only a very large envelope on $`\log x`$.

Open 7.3 is not closed. The new constraints: $`v\mid S_n`$ with $`v`$ $`(n/2)`$-smooth (7.18); $`k=3`$ impossible at $`n=6,7,8`$ and, for $`n\ge 8`$, forces a composite $`n`$-smooth integer $`2u+1>n`$ (7.23); $`k=4`$ likewise (7.24). BH still leaves $`k=3,4,5,6`$ at large $`n`$.

**Proposition 7.14 ($`\lambda=12`$ does not give $`\lvert W(F_4)\rvert=\varphi(7!)`$).** $`\lambda(6!)=\lambda(7!)=12`$, but $`\varphi(6!)=192`$ and $`\varphi(7!)=1152`$. The F4 degrees $`2,6,8,12`$ multiply to $`1152`$, and $`\varphi(16)\varphi(9)\varphi(5)\varphi(7)=8\cdot6\cdot4\cdot6=1152`$, and the F4 exponents $`\{1,5,7,11\}=(\mathbb{Z}/12\mathbb{Z})^\times`$. Three writings of $`1152`$. The common Coxeter/Carmichael integer $`12`$ does not force the totient: it is the same at $`n=6`$. Registry 158 stayed Logged here; Correction 20.2 later closes it (the groups are not isomorphic).

**Theorem 7.15 (Registry 70, promoted).** For every odd prime $`p`$, the period spectrum of $`p`$ contains $`\{1,2\}`$, and the unique element of order $`2`$ in $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is $`-1`$.

*Proof.* $`(\mathbb{Z}/p\mathbb{Z})^\times`$ is cyclic of even order $`p-1`$. A cyclic group of even order has a unique element of order $`2`$, and in this group it is $`-1`$. The orders that occur are exactly the divisors of $`p-1`$ (Theorem, Registry 67). □

This is not special to the seven anchors. The through-line with the fibre involution of $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is the same $`-1`$; that identification is still Logged (two constructions).

**Refuted 7.16.** The claim that $`71\mid y`$ occurs only at $`n=13`$ (in $`4\le n\le 23`$). Computation 2.9: it holds at $`n=13`$ and at every $`n`$ with $`17\le n\le 23`$, and fails at $`14,15,16`$. The equivalence $`71\mid y\Leftrightarrow x\equiv \pm1\pmod{71}`$ (Proposition 2.5) stands; uniqueness does not. Proposition 43.7 explains the whole pattern: $`71\mid y`$ exactly when the rank of 71 divides the conductor index (Correction 43.8(3): the sign was given as $`+`$ only).

**Remark 7.17 (Open (2) of the master, restated).** The NMC flags on $`\{11,23,43,167\}`$ are $`(c)`$-only by evaluation of (a)(b)(c). The flags on $`41`$ are none of (a)(b)(c), by evaluation. Those are Computational Results (Registry 120), not open. What remains open is a *map* from $`\mathbb{Z}/5040\mathbb{Z}`$ to those flags. Direct evaluation is not that map.

---

---

## 8. Status

**Proved (infinite, elementary).** Proposition 2.0, 2.0.2, Theorem 2.1 ($`n\ge2`$), Proposition 3.1 and Theorem 4.1 ($`n\ge3`$; 43.2, 43.3), Lemma 5.1 as corrected (43.4), Propositions 1.7, 1.8, 2.5, 6.1 and 6.5 (every $`n`$; 43.3), 6.3, 7.1, 7.7, 7.8, 7.13 as corrected (43.5), 7.14, 7.15, 7.18, 7.23, 7.24, 7.25, 7.26, 7.29, 7.32, 9.1.1, 43.7, 43.9, 45.1, 45.2, 45.4, 45.6, 46.1, 46.2, 47.0, 47.2, 48.1, Theorem 46.3 (for $`n\ge2\cdot10^6`$ the exponent is $`1,2,3`$ or $`6`$; computer-assisted, constants recomputed independently in 48.6, human check pending, 46.7). Conditional: Theorem 45.5 (Baker's explicit abc implies $`n\in\{4,5,7\}`$).

**Proved (finite).** Corollary 4.3: no Brocard solution for $`8 \le n \le 14`$. Types A, B and C empty on $`8\le n\le 10^{15}`$ (7.13 with Epstein–Glickman; Correction 43.5: this listed A and B only). $`k=3`$ empty on $`8\le n\le 32`$ (7.28). $`k=4`$ empty on $`8\le n\le 20`$ (7.30). No Brocard solution for $`8\le n\le 10^9`$, nor for $`10^{15}-10^6\le n<10^{15}+10^8`$ (Computations 44.4, 44.5; with Epstein–Glickman, none for $`8\le n<10^{15}+10^8`$). No Brocard solution for $`8\le n\le 8000`$ by the kernel unit alone, without the sieve (Computation 45.4.1). The narrow class groups of $`\mathbb Z[\sqrt{K_n}]`$ for $`4\le n\le52`$ (Computation 47.1). The parity test excludes $`j=3`$ and $`j=6`$ at every $`n`$ in $`[10^3,10^7]`$ (Computation 48.2; decided again in exact integer arithmetic by a second program, Review 48.6). The refined test fails for $`j=2`$ at exactly 17 values of $`n`$ in $`[10^3,3\cdot10^4]`$ (48.2, 48.3; confirmed by a second method, 48.6). All rows of Censuses 2.2, 4.2, 5.3, 6.2, 7.2. Computation 9.1.5. $`\lambda(n!)=12`$ only at $`n=6,7`$ among $`n\le 12`$.

**Not proved.** Brocard–Ramanujan for $`n > 10^{15}`$: Open 7.3, restated in 43.5, with necessary conditions $`k\in\{1,2\}`$ or $`3\le k\le(n+2)/4`$ (45.2; 7.13 had $`k\le n+1`$), $`k\in\{1,2,3,6\}`$ for $`n\ge2\cdot10^6`$ (46.3), and $`v\mid S_n`$ (7.18); not reduced to Type C; implied for $`n\ge29`$ by Open 45.8, which for $`n\ge7`$ is the principal-genus bound $`g_n<G_n`$ (47.2). The refined test of 46.6 for all large $`n`$ (Open 46.6, split as Open 48.5; it fails for $`j=2`$ at 17 values of $`n\le10540`$, 48.3). A map from $`\lambda(5040)=12`$ to cell offset $`12`$. A map from Leech rank $`24`$ to conductor $`k`$. (The reason that $`x\equiv 1\pmod{71}`$ at $`n=13`$ is now Proposition 43.7.) A map from $`7!`$ to NMC flags (7.17). (Registry 158 is closed by Correction 20.2.)

**Refuted this pass.** $`71\mid y`$ unique to $`n=13`$ (7.16). $`\lambda=12`$ as the cause of $`\varphi(7!)=\lvert W(F_4)\rvert`$ (7.14).

**Not a proof ingredient.** Class numbers of $`\mathbb{Q}(\sqrt{K_n})`$ (Open 45.8 and Proposition 47.2 use them only to restate an open statement; Supplement 47 computes them as data). Dirichlet’s formula applied to $`D=n!`$. The incorrect lifting $`\nu_2(V_k)=\nu_2(k)+\nu_2(V_\tau)`$. The claim that Lemma 5.1 removes $`k=2`$ for $`n \ge 8`$. Degree/radian substitutions. Digit length of Pell $`y`$. Replacing $`1008`$ by $`1080`$. Identifying cond $`k`$ with adic $`k`$. Mapping Type C to Luca–Dabrowski or to Berend–Harmse for a $`k`$-dependent polynomial (Remarks 7.10–7.11).

---

## 9. Identities on 5040 used by the instrument

These are definitions or direct computations, not Brocard lemmas.

**Identity 9.1.** $`7! = 5040 = 2^4\cdot 3^2\cdot 5\cdot 7`$. $`\varphi(5040)=1152`$. $`\lambda(5040)=12`$. $`5040 = 16\cdot 9\cdot 5\cdot 7`$ (pairwise coprime). By CRT,

```math
\mathbb{Z}/5040\mathbb{Z} \cong \mathbb{Z}/16\mathbb{Z} \times \mathbb{Z}/9\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z} \times \mathbb{Z}/7\mathbb{Z}.
```

Carmichael $`\lambda`$ is the exponent of $`(\mathbb{Z}/n\mathbb{Z})^\times`$: $`\lambda(p^k)=\varphi(p^k)`$ except $`\lambda(2^k)=2^{k-2}`$ for $`k\ge 3`$, and $`\lambda`$ of a product is the lcm of the pieces. Thus

```math
\lambda(5040)=\mathrm{lcm}\bigl(\lambda(16),\lambda(9),\lambda(5),\lambda(7)\bigr)=\mathrm{lcm}(4,6,4,6)=12.
```

Every $`a`$ coprime to $`5040`$ satisfies $`a^{12}\equiv 1\pmod{5040}`$. Distinct from Carmichael *numbers* (composite $`n`$ with $`\lambda(n)\mid n-1`$).

**Proposition 9.1.1.** If $`n\mid 5040`$ then $`\lambda(n)\mid 12`$. If $`2^5\mid n`$ then $`8\mid\lambda(n)`$. If $`3^3\mid n`$ then $`18\mid\lambda(n)`$.

*Proof.* $`\lambda`$ of a divisor divides $`\lambda`$ of the integer for this prime-power shape, or directly: the prime-power parts of $`n`$ are among $`2^{\le 4},3^{\le 2},5,7`$, whose $`\lambda`$-values divide $`4`$ or $`6`$. For $`2^5`$, $`\lambda(32)=8`$. For $`3^3`$, $`\lambda(27)=18`$. □

Hence $`\lambda(720)=\lambda(1008)=\lambda(2520)=\lambda(5040)=12`$, while $`\lambda(1440)=24`$ ($`2^5\mid 1440=S_{12}`$) and $`\lambda(1080)=36`$ ($`3^3\mid 1080`$, and $`1080\nmid 5040`$).

**Computation 9.1.2.** $`\lambda(n!)=12`$ if and only if $`n=6`$ or $`n=7`$, among $`1\le n\le 12`$. At $`n=8`$, $`\nu_2(8!)=7`$, so $`\lambda(2^7)=32`$ and $`\lambda(8!)=96`$. The exponent $`12`$ on the torus is therefore last at $`7!`$.

**Correction 9.1.3.** Registry 157 of the master file states $`\lambda(720720)=5!=120`$. Directly: $`720720=2^4\cdot 3^2\cdot 5\cdot 7\cdot 11\cdot 13=7!\cdot 11\cdot 13`$, so $`\lambda(720720)=\mathrm{lcm}(12,10,12)=60`$. Also $`\lambda(9017)=\lambda(71\cdot 127)=\mathrm{lcm}(70,126)=630=7!/8`$, which is correct.

**Identity 9.1.4.** $`71^2\equiv 1\pmod{5040}`$, so the order of $`71`$ in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is $`2`$, which divides $`\lambda(5040)=12`$. The order of $`127`$ is $`4`$. The units $`11,13,17,19,23,29,37,43`$ have order $`12`$ (maximal).

**Identity 9.2.** $`71^2 = 5041 = 5040+1`$.

**Identity 9.3 (71-walk).** On any identification of $`\mathbb{Z}/5040\mathbb{Z}`$ with a $`w\times h`$ rectangle, $`wh=5040`$, the walk of 71 steps of residue-stride 71 has total displacement $`71^2 \equiv 1 \pmod{5040}`$.

**Identity 9.4 (sandwich).** $`p`$ is a sandwich prime of $`N`$ when $`p-1 \mid N`$ and $`p+1 \mid N`$. For $`N=5040`$:

```math
S(5040) = \{2,3,5,7,11,13,17,19,29,41,71\}.
```

Equivalently, odd $`p`$ is sandwich of $`N`$ iff $`(p^2-1)/2 \mid N`$ (since $`\gcd(p-1,p+1)=2`$). If $`d\mid N`$ then $`S(d)\subseteq S(N)`$.

**Computation 9.4.1 (sandwich × NMC × richness).** On $`S(5040)`$, with richness excluding partitions and base-10 kinds:

| $`p`$ | $`R`$ | NMC | job |
|--:|--:|---|---|
| 5 | 36 | abc | triple |
| 7 | 36 | abc | triple |
| 3 | 33 | abc | triple |
| 17 | 31 | abc | triple, only cell among the nine triples |
| 13 | 29 | abc | triple |
| 11 | 28 | c | W-only |
| 2 | 25 | ab | form+M |
| 19 | 24 | abc | triple |
| 29 | 20 | — | silent |
| 41 | 19 | — | silent, hub |
| 71 | 16 | — | silent, Brocard |

$`S(5040)\subseteq\{\text{supersingular primes}\}`$. The four supersingular primes missing from $`S(5040)`$ are $`23,31,47,59`$. Silent sandwich primes: $`\{29,41,71\}`$. NMC triples in $`S(5040)`$: $`\{3,5,7,13,17,19\}`$; the other triples $`31,61,127`$ fail $`(p^2-1)/2\mid 5040`$ (for $`31`$, $`(31^2-1)/2=480=2^5\cdot 3\cdot 5`$, and $`\nu_2(5040)=4`$). $`17\in S(5040)`$ and $`S(720)`$ but $`17\notin S(2520)`$, because $`144\mid 5040`$, $`144\mid 720`$, $`144\nmid 2520`$. New sandwich primes at $`11\cdot 7!=55440`$: $`23,43,89`$. At $`11\cdot 13\cdot 7!=720720`$: those plus $`79,131,181`$.

**Computation 9.4.2 ($`x^2-y^2=5040`$).** Write $`N=x^2-y^2=(x-y)(x+y)`$. For $`N=5040`$, both factors even (odd divisors pair with an odd cofactor of odd $`N`$ only). Eighteen solutions $`x>y\ge 0`$:

| $`x`$ | $`y`$ | $`d=x-y`$ | $`e=x+y`$ | class |
|--:|--:|--:|--:|---|
| 71 | 1 | 70 | 72 | unit-prime |
| 72 | 12 | 60 | 84 | composite |
| 73 | 17 | 56 | 90 | prime-prime |
| 81 | 39 | 42 | 120 | composite |
| 83 | 43 | 40 | 126 | prime-prime |
| 88 | 52 | 36 | 140 | composite |
| 99 | 69 | 30 | 168 | composite |
| 104 | 76 | 28 | 180 | composite |
| 117 | 93 | 24 | 210 | composite |
| 136 | 116 | 20 | 252 | composite |
| 149 | 131 | 18 | 280 | prime-prime |
| 187 | 173 | 14 | 360 | composite-prime |
| 216 | 204 | 12 | 420 | composite |
| 257 | 247 | 10 | 504 | prime-composite ($`257=F_3`$) |
| 319 | 311 | 8 | 630 | composite-prime |
| 423 | 417 | 6 | 840 | composite |
| 632 | 628 | 4 | 1260 | composite |
| 1261 | 1259 | 2 | 2520 | composite-prime |

Unique unit-prime: Brocard $`71^2-1=5040`$, so $`\times 71`$ is an involution on $`\mathbb{Z}/5040\mathbb{Z}`$. Prime-prime rows, three: $`(73,17)`$, $`(83,43)`$, $`(149,131)`$. The 73-cutoff note recorded only the first; $`73^2\equiv 17^2\pmod{5040}`$ (not an involution). $`83`$ is the Sophie Germain image of $`41`$; $`43`$ is the Heegner disc attached to $`11`$. $`x`$ prime also at $`257=2^8+1`$, with $`y=247=13\cdot 19`$. The even-even divisor count is $`36`$, hence $`18`$ pairs.

**Computation 9.24 (sum of first $`\varphi(5040)`$ primes).** $`\varphi(5040)=1152`$. The 1152nd prime is $`9311`$. The sum of the first 1152 primes is
```math
4994061 = 3\cdot 29\cdot 137\cdot 419.
```
Recorded in Plato_5040 (Drive `09`). Regenerated here.

**Computation 9.25 (factorial offset channels, $`7\le n\le 16`$).** For $`n\ge 7`$, $`n!\equiv 0\pmod{210}`$, so $`n!+k`$ is composite whenever $`\gcd(k,210)>1`$ and $`|n!+k|`$ exceeds that factor (Dec 28 Theorems 1 and 3: Wilson on the primorial). Coprime offsets with at least one prime in $`7\le n\le 16`$:

| $`k`$ | $`n`$ with $`n!+k`$ prime |
|--:|---|
| 181 | 9, 13 |
| 187 | 7, 8, 9, 10 |
| 191 | 7, 10, 11, 12 |
| 193 | 7, 12, 14 |
| 197 | 7, 12, 16 |
| 199 | 8, 13, 16 |
| 209 | 8 |
| 211 | 8, 11 |
| −199 | 11, 14 |

Digital root of $`n!+k`$ equals digital root of $`k`$ for $`n\ge 7`$ because $`7!\equiv 0\pmod 9`$. That is residue arithmetic, not a new lock. Drive listed further $`n`$ (e.g. $`96`$ for $`+199`$, $`74`$ for $`-199`$); those lie past this census.

**Correction 9.26 (53 in a 14-residue set).** Drive `09` (“Framework Findings”) isolates $`\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$ and notes that only $`53`$ satisfies $`\gcd(2r+1,210)=1`$. Thirteen of those fourteen residues are $`\equiv 1\pmod 6`$; for such $`r>3`$, $`2r+1\equiv 3\pmod 6`$ is divisible by $`3`$. The uniqueness is the selection of the set. Among all $`\varphi(210)=48`$ coprime residues, fifteen are Sophie-coprime: $`11,23,29,41,53,71,83,89,113,131,149,173,179,191,209`$. That list includes the cell $`\{41,53,71,83\}`$.

**Remark 9.27 (digital roots of primes).** Every prime $`p>3`$ has digital root in $`\{1,2,4,5,7,8\}`$. Equivalently $`p\not\equiv 0\pmod 3`$. Binary-insertion experiments in Drive `09` that report DR $`6`$ and $`9`$ “extinct” on 140598 primes are this fact; the uniform-12.5% null is the wrong baseline.

**Identity 9.5 (cells).** Offsets $`\{0,12,30,42\}`$ from the four Euler-polynomial corners give the quadruples

```math
\begin{align*}
(11,23,41,53),&\quad
(17,29,47,59),\\
(29,41,59,71),&\quad
(41,53,71,83).
\end{align*}
```

Hub $`41`$. These are prime by direct check. Heegner discs of class number 1 among them: $`11 \mapsto -43`$, $`17 \mapsto -67`$, $`41 \mapsto -163`$.

**Identity 9.6.** Operators used as CRT labels (not theorems): $`w=1361 \equiv (1,2,1,3) \pmod{(16,9,5,7)}`$, order 6 in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$.

```math
t_0=4159 \equiv (15,1,4,1)\pmod{(16,9,5,7)}.
```

Identities (direct):

```math
4159 = 2^{12}+2^6-1 = \frac{M_7+M_{13}}{2} = \frac{127+8191}{2} = 28\cdot144+127 = N(57,13).
```

$`4159 \equiv 127 \pmod{1008}`$. $`4159`$ is prime, twin with $`4157`$, triplet $`(4153,4157,4159)`$. $`4159 \equiv 3 \pmod 4`$ (inert in $`\mathbb{Z}[i]`$), $`4159 \equiv 1 \pmod 3`$ (not an Eisenstein prime). Not Mersenne: $`4159+1=2^6\cdot 65`$. Binary $`1\,0^6\,1^6`$. Cunningham type 2: $`2\cdot4159-1=8317`$ prime.

**Identity 9.7 (Cayley).** For any integers $`a,b,n`$ with $`n>0`$,

```math
(n-a)(n-b) \equiv ab \pmod n.
```

The multiplication table of $`\mathbb{Z}/n\mathbb{Z}`$ is invariant under $`180^\circ`$ rotation about the centre. This is the identity drawn as the “vortex” in the Matrices view. It holds for every $`n`$, independent of primality.

**Identity 9.8.** Euler polynomial $`n^2+n+41`$ is prime for $`0 \le n \le 39`$. Direct check; classical.

**Computation 9.1.5 (unit-order census).** On $`(\mathbb{Z}/5040\mathbb{Z})^\times`$, $`\varphi=1152`$ units, orders dividing $`12`$:

| order | 1 | 2 | 3 | 4 | 6 | 12 |
|--:|--:|--:|--:|--:|--:|--:|
| count | 1 | 31 | 8 | 96 | 248 | 768 |

The $`768`$ units of order $`12`$ include $`11,13,17,19,23,29,37,43`$ (Registry 157, verified). Order of $`71`$ is $`2`$; of $`127`$ is $`4`$.

**Identity 9.9 (CRT midpoint).** Let $`m`$ be even, $`M`$ odd, $`\gcd(m,M)=1`$, $`N=mM`$. The unique class with $`x\equiv m/2\pmod m`$ and $`x\equiv 0\pmod M`$ is $`x\equiv N/2\pmod N`$. Instance: $`m=16`$, $`M=315=9\cdot5\cdot7`$, $`N=5040`$, $`x=2520=7!/2`$.

**Identity 9.10 (Leech kissing, cited).** Conway: the Leech lattice has $`196560`$ minima, and $`196560=39\cdot 7!=3\cdot 13\cdot 5040`$ (master Registry 26 / 30). Rank $`24`$. This identity puts $`13`$ next to $`24`$ and $`7!`$. It does not identify adic $`k=16`$ or cond $`k=48`$ with Leech rank.

**Identity 9.11 ($`1001`$, two jobs).** $`F_{13}=7\cdot 11\cdot 13=1001`$ is A055773, algebraic (Proposition 1.8). Independently, $`1001\mid b^6-1`$ holds at $`b=10`$ and fails for $`b=2,\ldots,6`$ (master T7). Same integer, two rings. The second job is base $`10`$; the first is not.

**Identity 9.12.** In $`(\mathbb{Z}/71\mathbb{Z})^\times`$: $`\mathrm{ord}(16)=35=\varphi(71)/2`$, $`16^{-1}=40`$; $`\mathrm{ord}(70)=2`$ because $`70\equiv -1`$. These are order computations, not maps onto $`\lambda(5040)=12`$.

**Identity 9.13 (Goldberg).** $`T(m,n)=m^2+mn+n^2`$. $`T(12,6)=252`$, $`V=20T=5040`$. Direct.

**Identity 9.14 ($`12^2`$ and base 12).** $`\nu_{12}(7!)=2`$, so $`12^2\mid 5040`$ and $`12^3\nmid 5040`$. Hence $`5040=35\cdot 144`$ with $`35=6^2-1`$. For any $`N`$ divisible by 4,
```math
\bigl(\tfrac{N}{2}-1\bigr)^2\equiv 1\pmod N.
```
At $`N=144=12^2`$, this is $`71^2\equiv 1\pmod{144}`$, and $`71=12^2/2-1`$. Then $`71^2-1=35\cdot 144=5040`$, which is Brocard at $`n=7`$. Place notation in base 12 is the same statement:
```math
35=2\mathrm{B}_{12},\quad 71=5\mathrm{B}_{12},\quad 5040=2\mathrm{B}00_{12},\quad 5041=2\mathrm{B}01_{12},
```
because $`35\equiv 71\equiv -1\pmod{12}`$ (digit $`\mathrm{B}=11`$) and two trailing zeros are $`\nu_{12}=2`$. Binary-coded duodecimal is a 4-bit encoding of those digits (packed values $`91`$, $`11008`$, $`11009`$); it is not an element of $`\mathbb{Z}/5040\mathbb{Z}`$.

The same trailing zeros occur at $`n=6`$: $`\nu_{12}(6!)=2`$, $`720=500_{12}`$, but $`720+1=721`$ is not square. Trailing zeros in base 12 do not close Brocard. Digit $`\mathrm{B}=11=(2^5+1)/3`$ is Wagstaff because eleven is Wagstaff, and base 12 writes eleven as one digit. Euclid–Euler even perfect $`6`$ and $`28`$ divide $`7!`$ because $`p=2,3`$ Mersenne factors sit in $`7!`$; $`496=16\cdot 31`$ does not. None of these is a map from Mersenne/Wagstaff onto the unit $`71+\sqrt{5040}`$.

**Identity 9.15 (Wagstaff/Mersenne pair).** For odd $`p`$, $`W_p=(2^p+1)/3=J_p`$ (Jacobsthal) and $`M_p=2^p-1=j_p`$ (Jacobsthal–Lucas). Then $`3W_p-2=M_p`$ and $`\gcd(M_p,W_p)=1`$ except the improper $`3=M_2=W_3`$. Fermat $`F_n=2^{2^n}+1`$ has even exponent for $`n\ge 1`$ and is not this $`+1`$ track. Euclid–Euler: $`\frac{(3W_p-1)(3W_p-2)}{2}=2^{p-1}(2^p-1)`$, even perfect iff $`M_p`$ is prime.

**Identity 9.16 (four residues).** For every odd $`p`$, $`M_p\bmod 5040`$ depends only on $`p\bmod 12`$:
```math
\begin{align*}
p\equiv 1\pmod{12}&\colon& 3151,\\
p\equiv 5\pmod{12}&\colon& 31,\\
p\equiv 7\pmod{12}&\colon& 127,\\
p\equiv 11\pmod{12}&\colon& 2047.
\end{align*}
```
These are $`M_{13},M_5,M_7,M_{11}`$ as residues, prime or composite. Not a primality test. Only $`M_2=3`$ and $`M_3=7`$ divide $`5040`$.

**Census 9.17 (NMC, cited).** If-two-then-three (A107360): known triples $`3,5,7,13,17,19,31,61,127`$. $`17`$ is the only cell among them. $`11`$-ray is W-only; $`41,71`$ silent. $`89`$ is M-only. $`167=\mathrm{SG}^2(41)`$ is a Wagstaff exponent, not merged. $`31`$ is the only new sandwich prime at $`2\cdot 7!`$. Not a $`7!`$ theorem.

**Identity 9.18 (Pisano).** $`\pi(5040)=240`$. Fixed points $`\{24,120,600,3000\}=24\cdot 5^k`$ (Registry 41–42).

**Identity 9.19 (period spectrum).** For prime $`p`$, $`\{\mathrm{ord}_p(b):\gcd(b,p)=1\}=\{d:d\mid p-1\}`$ (Registry 67). Anchors $`\{11,17,29,41,53,71,83\}`$ all have $`p\equiv 2\pmod 3`$, so $`3\nmid(p-1)`$ (Registry 69).

**Identity 9.20 (admissible box / Carmichael 561).** Twin-admissible count at $`5040`$ is $`360=8\cdot 3\cdot 3\cdot 5`$ (Registry 14). $`5040/9+1=561=3\cdot 11\cdot 17`$ is the unique Carmichael number of the form $`d+1`$ among the $`60`$ divisors of $`5040`$ (Registry 98, Logged).

**Identity 9.21 (Goldberg $`\mathrm{GP}(12,6)`$).** Icosahedral Goldberg: $`T=m^2+mn+n^2`$, $`V=20T`$, $`E=30T`$, $`F=10T+2`$ ($`12`$ pentagons, $`10(T-1)`$ hexagons). Dual geodesic: $`V^*=F`$, $`F^*=V`$ triangles. At $`(m,n)=(12,6)`$:
```math
T=252,\quad V=5040,\quad E=7560,\quad F=2522=12+2510.
```
Euler $`V-E+F=2`$. The pair $`(12,6)`$ is the unique representation of $`252`$ as $`a^2+ab+b^2`$ with $`a\ge b\ge 0`$; $`\mathrm{GP}(6,12)`$ is the enantiomorph. It is the $`6`$-scale of $`\mathrm{GP}(2,1)`$, because $`T(2,1)=7`$ and $`T(km,kn)=k^2T(m,n)`$. Equivalently $`7!=6!\cdot 7=20\cdot 6^2\cdot T(2,1)`$. $`5!`$ is not an icosahedral Goldberg vertex count ($`T=6`$ is not an Eisenstein norm). Octahedral $`V=8T=5040`$ would need $`T=630`$, which has a prime $`5\equiv 2\pmod 3`$ to odd valuation, so no representation. Correction 129: $`F=2522`$, not $`5042`$. Companion norms (Registry 133–134), not maps: $`127=T(6,7)`$, $`1008=T(24,12)=4T(12,6)`$. The torus walk of Theorem 107 is $`\mathbb{Z}/W\times\mathbb{Z}/H`$ with $`WH=5040`$, independent of the pentagon/hexagon mesh.

**Identity 9.22 (geodesic dual).** The geodesic icosahedron $`\{3,5+\}_{m,n}`$ is the dual of $`\mathrm{GP}(m,n)=\{5+,3\}_{m,n}`$ (Goldberg 1937; Caspar–Klug $`T`$-number; Conway). Faces $`\leftrightarrow`$ vertices; edges shared, $`E=30T`$. All geodesic faces are triangles. Exactly $`12`$ geodesic vertices have valence $`5`$, the rest valence $`6`$. Class I ($`n=0`$) is Fuller’s $`\nu=m`$ frequency ($`T=m^2`$). Class II is $`m=n`$. Class III ($`m\neq n`$, $`n>0`$) is chiral. $`\mathrm{GP}(12,6)`$ is Class III, not a $`12`$-frequency dome ($`\{3,5+\}_{12,0}`$ has $`T=144`$).

At $`(12,6)`$: geodesic $`V^*=2522=12+2510`$, $`F^*=5040`$ triangles. Equivalently $`V^*=10T+2=7!/2+2=2520+2`$, where $`2520=7!/2`$ is Identity 9.9 and the $`+2`$ is Euler. Dual of dual returns $`\mathrm{GP}(12,6)`$. Truncation of the geodesic is the Goldberg; kis of the Goldberg is a geodesic (generally a different $`T`$). No map from the $`71`$-walk torus to this spherical mesh is claimed.

---

## 10. Classification instrument

The explorer attaches named prime families to an integer (91 families in `prime-kinds.ts`). Richness is the count of *intrinsic* families, excluding:

- residue partitions that split the odd primes evenly ($`4k\pm 1`$, $`3k+2`$);
- with an optional toggle, purely decimal properties (emirp, palindrome, truncatable), tagged base 10.

This is a lookup and a counting function. It is not a theorem about the distribution of primes and does not enter §§1–8.

Worked point: $`71`$ is prime, Brocard $`m`$, Chen, Eisenstein, Gaussian, lucky, Pillai, Ramanujan, safe (Sophie parent $`35`$ is not prime — $`71`$ is not Sophie Germain), sandwich of $`5040`$, supersingular, in cells $`29`$ and $`41`$. It is not a sexy prime ($`71\pm 6 = 65, 77`$, both composite).

---

## 11. What this document is not

- Not a substitute for the master reference `RECORD-PART-1-FOUNDATIONS.tex`.
- Not a proof of Brocard–Ramanujan for all $`n \ge 8`$.
- Not a derivation of physical constants.
- Not an assertion that high classification-richness detects a generative process.

Verified infinite statements are Theorems 2.1, 4.1 (with Proposition 3.1, proved in 43.2), Lemma 5.1 as corrected (43.4), Propositions 6.1 (every order, 43.3), 6.3, 7.1. Everything in §§1–8 that is labelled Census is a finite exact computation.

---

## 12. File map (kernel)

```
src/lib/framework/brocard-field.ts        CF, Pell, kernels, V_k, 2-adic, kernelStep
src/lib/framework/brocard-field.test.ts   Theorems 2.1, 4.1, Lemma 5.1, A055204, Prop 2.5
src/lib/framework/arith.ts                φ, λ, CRT, Legendre ν_p, sandwich
src/lib/framework/arith.test.ts           λ(5040)=12, λ(720720)=60, Legendre parity
src/lib/framework/lll.ts                  LLL / integer relations (dim 2 = Gauss)
src/lib/framework/catalog.ts              5040 constants
src/lib/framework/prime-kinds.ts          named families
src/lib/framework/inspect.ts              integer notes
src/components/explorer/brocard-lab.tsx   census UI
src/components/explorer/lab-bench.tsx     λ, Legendre, CRT, LLL, Goldberg, order
scripts/golay_standard.py                 Golay standard, four gates (Supplement 22)
scripts/octoleech_symmetry.py             H = 2·A8 on the octonionic Leech lattice (Supplement 23)
scripts/gross_zagier.py                   J(d1,d2)^2 factorization predictor (Supplement 24.A3)
scripts/archive_checks.py                 archive audit, every number in Supplement 24 Part B
scripts/gs_rotation.py                    GS+ and GS-, the half-turn, chain lanes (Supplement 25)
scripts/master11_checks.py                Master 11 theorems R3-R107 (Supplement 26.A)
scripts/supp26_checks.py                  log2 3 exact CF, Rabinowitsch, 1001 (Supplement 26)
scripts/octoleech_bars.py                 same bar gives E8^3, opposite bars give Leech (26.8)
scripts/octoleech_tensor.py               code-to-lattice map at length 3, Aut = 2.A7 (Supplement 27)
scripts/nebe72_counts.py                  Nebe structures no. 8 and no. 7 from s (Supplement 28)
scripts/nebe72_extremal.py                Nebe's extremal 72 as Wilson's rule applied twice (Supplement 29)
scripts/left_right_split.py               hand proof of sL in L; L_s vs R_s: Barnes / rank-18 split (Supplement 36)
scripts/s_to_monster.py                   w^2 = -7, the step cos -3/4; PSL2(7) x 2.A7 in Co0, 54 frame shapes, 39 Monster classes (Supplement 37)
scripts/s_twist.py                        the involution sigma swapping s and s-bar; (PSL2(7) x 2.A7):2 in Co0; 18 more frame shapes, 46 Monster classes (Supplement 38)
scripts/co1_maximal.py                    centralizers of 7A and 7B by exact counting; H/{+-1} is the maximal (A7 x L2(7)):2; SL2(25) and its twist sigma' on Lambda' (Supplement 39)
scripts/lab_certify.py                    Lab observations 37.8 certified: 1026 operators, Hamming code, norm-6 classes, code map at length 4 (Supplement 39)
scripts/twist_codes.py                    Lambda' and Lambda_O as D12+ (x) Z[alpha] glued by self-dual F_7 codes; sigma', sigma are complex conjugation; no. 9 from Paley (Supplement 40)
scripts/twisted_structures.py             the 64 self-dual [12,6] codes over F_7 (mass formula); the 8 twisted Hermitian Leech lattices: nos. 1,2,3,6,8,9 once, no. 7 twice (Supplement 41)
scripts/lab_observations.py               Lab observations 30.1-30.6, Correction 29.4.1 (Supplement 30)
scripts/code72.py                         QR family certified, Gleason at 72, A12 = 2982 (Supplement 31)
scripts/code72_order5.py                  order-5 automorphism: structure, congruences, search size (Supplement 32)
scripts/verify_pari.py                    the Appendix P census without PARI, twin of scripts/verify.gp (restored October 2026; Supplement 42)
scripts/brocard_audit.py                  the line-by-line audit of sections 1-7: units of orders, Lemma 5.1, ranks, parity of k (Supplement 43)
research/brocard/crosscheck_sympy.py      Supplement 43 recomputed with SymPy, independently of the certificate's helpers (43.13)
scripts/claims_index.py                   documents and certificates in step: every cited program exists and runs in CI (Supplement 42)
scripts/brocard_hunter.py                 the hunter: Wilson-reflection quadratic-residue sieve, routes F/N/D, certificates, resumable hunt logs (Supplement 44)
scripts/brocard_bounds.py                 local blindness, the bound k <= (n+2)/4, the kernel-unit test, explicit abc, what a search buys (Supplement 45)
scripts/brocard_j.py                      the exponent of a solution is 1, 2, 3 or 6 for n >= 2*10^6; survivors; the refined test (Supplement 46)
scripts/brocard_class.py                  exact narrow class groups of Z[sqrt K_n] by cycles of reduced forms, genera, Open 45.8 as g_n < G_n (Supplement 47)
research/brocard/class_pari_scan.py       class groups of Z[sqrt K_n] to n = 170 with PARI (conditional; needs cypari2; not in CI) (Supplement 47)
scripts/brocard_ledger.py                 the ledger for Open 46.6: pool split by interval parity, small-prime parity and sign; every-n scans; explicit-Dirichlet reach (Supplement 48)
research/brocard/hunts/                   hunt logs contig7.jsonl, contig9.jsonl ([1, 10^9]), probe15.jsonl (10^15 - 10^6 to 10^15 + 10^8), route N outputs (Supplement 44)
experiments/iterative-signal-decay/tests/test_core.py   fault injection, contraction modes, matched initialisation (Supplement 42)
experiments/iterative-signal-decay/ablation_norm.py     the controlled ablation of the Lattice SSIM effect (Supplement 42)
tools/atlas/atlas_layers.py               Atlas (formerly Formulate): lossless core/detail/filler layering, byte-exact manifest, block edits with history
tools/freehahn-lab/index.html             the Lab: 3D/4D/8D explorer, octonion and Leech workbenches, notebook
tools/s-structure-lab/index.html          s-Structure Lab: left/right by t, code map Lambda(C), structure finder vs Nebe's Table 1 (Supplements 26-36)
```

All factorial identities above are regenerated by `brocardRow(n)`, not stored as literals except class numbers.

---

## 13. Session record (2026-09-17/18)

Master file `RECORD-PART-1-FOUNDATIONS.tex` is a $`\mathbb{Z}/5040\mathbb{Z}`$ document. This lemma file is the $`n!`$ supplement. Reduce-mod-$`5040`$ sees only $`n=7`$. Until a generating map is written, they stay two documents.

**Theorems added this session (not in the master).** Pell dictionary (2.1). Kernel recurrence (1.7). Square-free part $`K_n=`$ A055204 (1.8). Legendre parity $`\Leftrightarrow p\mid K_n`$ (1.2). Wall $`V_k=S_n`$ (4.1). $`Z`$-quadratic (5.1), a tautology with Brocard. Divisibility lemma (2.5). $`\lambda`$-family (9.1.1). $`n=7`$ unit identity (3.2).

**Finite censuses.** No Brocard for $`8\le n\le 14`$. $`\lambda(n!)=12`$ only at $`n=6,7`$. Unit orders on $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ (9.1.5). Kernel $`F_n,L_n`$ through $`n=16`$. Adic versus conductor $`k`$ through $`n=14`$.

**Correction to the master.** Registry 157: $`\lambda(55440)=\lambda(720720)=60`$ is true; $`60=5!`$ is false ($`60=5!/2`$). $`\lambda(9017)=630=7!/8`$ stands. Brocard search bound in Registry 87 is $`10^9`$; literature is $`10^{15}`$ (briefing §2). Theorem 2.1’s earlier fourth equivalent (bare period 2) is Correction 2.1.1.

**Logged, not promoted** (same grade as the master). Digit length $`127`$ of $`y`$ at $`n=13`$. $`71\mid y`$ at $`n=13`$ as a special $`n`$ (the equivalence $`71\mid y\Leftrightarrow x\equiv 1\pmod{71}`$ is proved; the landing is not). Cell offset $`12`$ versus $`\lambda=12`$. Leech $`196560=3\cdot13\cdot 7!`$ versus cond $`k=48`$. $`\varphi(5040)=|W(F_4)|`$ (Registry 158). Coxeter $`h(F_4)=12`$ versus $`\lambda=12`$. $`1001\mid 10^6-1`$ (T7) versus $`F_{13}=1001`$ (1.8): two jobs.

**Refuted as identifications.** Degree/radian substitution for $`S_n`$. Replacing the hex torus $`1008`$ by $`1080`$. Equating adic $`k=16`$ with the cell $`12`$-step. Equating cond $`k`$ with adic $`k`$. Treating $`4159`$ as Mersenne (Correction 81 stands). Four routes to $`71`$ growing a fifth: $`71+\sqrt{5040}=(6+\sqrt{35})^2`$ *is* Registry 74 in $`\mathbb{Q}(\sqrt{35})`$.

**Open, reduced not closed.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. (2) A map from $`7!`$ to the NMC flags of the $`11`$-ray versus the silent $`41`$-hub (flags themselves are Registry 120). (3) Brocard for all $`n\ge 8`$: Open 7.3 is now Type C only (Proposition 7.13); Types A and B on $`8\le n\le 10^{15}`$ are empty. Not a proof for Type C.

**Instrument (this session, Lab / Brocard).** Carmichael $`\lambda`$ card with presets. Legendre $`\nu_p(n!)`$ table. Kernel sequence $`K,F,L`$ (A055204 / A055773). LLL integer-relation card (not a Brocard test). CRT reduced residues and the $`N/2`$ identity. Conductor versus adic column labels. Tests: `arith.test.ts` (λ, Legendre), `brocard-field.test.ts` (A055204, kernelStep, Prop 2.5). Independent check: `scripts/verify.gp` (PARI/GP) and `scripts/verify_pari.py` (stdlib Python).

---

## 14. Archive map (Master 10 and 11)

Master 10 (20 Aug 2026) is entries 1–105. Master 11 (11 Sep 2026) keeps those and adds 106–159. Statuses in those files are the record. This explorer regenerates the $`\mathbb{Z}`$ layer; it does not recompute Golay/Leech/octonion certificates.

| Cluster | Entries | Explorer | Grade |
|---|---|---|---|
| Cells, SG, totient, CRT, sandwich, 71-walk, Goldberg, $`t_0`$ | 3–5, 8–11, 71, 74–75, 106–113, 129–134 | Cells, Lattice, Lab, Ring | Theorem / Computational |
| Heegner split, Euler-11 spine | 17, 114, 127 | Cells, NMC, Lab | Computational |
| Mersenne / Wagstaff / NMC / Jacobsthal | 112, 118–121, 144–154 | NMC | Computational + Cited |
| Period spectrum, base 2 | 67–70 | Lab | Theorem (67) / Computational |
| Pisano | 41–43 | Lab | Computational |
| Twin-admissible 360; Carmichael 561 | 14–15, 98 | Lab | Theorem / Logged |
| Sandwich $`S(5040)`$; split vs NMC; $`x^2-y^2=5040`$ | 9.4, 9.4.1, 9.4.2 | NMC / Brocard / Lab | Identity / Census |
| $`\sum_{i\le 1152} p_i`$; $`n!+k`$ channels; DR of primes | 9.24–9.27 | Lab / Briefing Archive | Census / Correction |
| $`n!`$ Brocard–Pell | 74, 87, 90–91; Supplement 12 | Brocard | Theorem on $`4\le n\le 14`$; infinite case open |
| Named families, richness | — | Kinds | Instrument, not a theorem |
| $`\varphi(5040)=\lvert W(F_4)\rvert=1152`$ | 10, 158–159 | Ring / Lab | Integer identity; groups not isomorphic (Correction 20.2) |
| Golay, Steiner, Leech, octavian $`E_8`$, MOG, transfer | 18–32, 44–55, 63–66 | **not in explorer**; regenerated in Supplements 19–23 | Master 10 certificates; Golay standard 22.1; $`H\cong2{\cdot}A_8`$ 23.1 |
| Supersingular / Ogg / $`j(-163)`$ | 33–39, 48–50, 89, 122–123 | Inspector tags; not a moonshine proof; appearances explained by Gross–Zagier (24.A3–A5) | Cited / Logged |
| Refuted (kept on file) | 2, 6, 40, 50, 51, 65, 85, 93–96, 105, 124 | not promoted | Refuted |
| Logged, no map | 1, 36, 58, 70, 80, 87, 97–101, 122–125 | shown as Logged where they appear | Logged |

Correction to Registry 157: $`\lambda(720720)=60`$, not $`5!=120`$.

---

## Appendix P. PARI/GP verification

PARI/GP (Bordeaux, $`\ge 2.11`$) is the intended independent check. It is not installed in the explorer sandbox. Run locally:

```
gp -q scripts/verify.gp
```

A stdlib Python twin, `scripts/verify_pari.py`, regenerates the same census and exits 0. It was run 18 September 2026, 0 failures. Both files were missing from the working branch until October 2026, when they were restored; the twin now runs in CI (Supplement 42.7).

**Map (lemma $`\leftrightarrow`$ GP).**

| Lemma | GP | Notes |
|---|---|---|
| Brocard $`n!+1=m^2`$ | `issquare(n!+1)` | Exact. |
| $`K_n,S_n`$ | `core(n!, 1)` $`= [K,S]`$ | Square-free part, A055204. Not `rad`. |
| $`\nu_p(n!)`$ | `valuation(n!, p)` | Equals $`(n-s_p(n))/(p-1)`$. |
| Period of $`\sqrt{n!}`$ | integer $`(m,d,a)`$-loop | **Not** `contfrac(sqrt(n!))`. |
| Pell of $`\mathbb{Z}[\sqrt{N}]`$ | `u=quadunit(4*N); if(norm(u)<0,u=u^2)` | Disc of $`\mathbb{Z}[\sqrt{N}]`$ is $`4N`$ (Belabas, pari-users 18 Dec 2023). |
| $`\lambda(n)`$ | `lcm` of `znstar(n).cyc` | No built-in Carmichael. Not `eulerphi`. |
| $`\varphi(5040)`$ | `eulerphi(5040)` | 1152. |
| $`\mathrm{ord}_{5040}(71)`$ | `znorder(Mod(71,5040))` | 2. |
| CRT $`2520`$ | `chinese(Mod(8,16), Mod(0,315))` | Identity 9.9. |

**What not to call.**

1. `contfrac(sqrt(n!))` is a *floating* continued fraction. At $`n=13`$, $`y`$ has 127 digits; default precision is not a proof. Use `quadunit(4*n!)` or the integer CF in `verify.gp`.
2. `quadunit(K)` is the unit of the order of discriminant $`K`$ (or the maximal order when $`K`$ is a fundamental discriminant). For $`K=5\equiv 1\pmod 4`$ this is $`\varphi=(1+\sqrt5)/2`$, not the unit of $`\mathbb{Z}[\sqrt5]`$. The explorer uses $`\mathbb{Z}[\sqrt{K_n}]`$, discriminant $`4K_n`$: call `quadunit(4*K)`. Remark 3.3: `quadunit(20)` is $`2+\sqrt5=\varphi^3`$.
3. `bnfinit` / `quadclassunit` for class numbers assume GRH once $`D`$ is large. This document does not compute $`h(\mathbb{Q}(\sqrt{K}))`$ in-app; it cites OEIS A003649 for the small kernels. `qfbclassno` on a positive discriminant uses $`L(1,\chi)`$ and is the ordinary class number, not the narrow one.
4. `qfbsolve(Qfb(1,0,-N), 1)` solves a norm equation up to units; it is not simpler than `quadunit(4*N)` for Pell $`+1`$.

**Complexity.** `quadunit(D)` is $`\tilde O(\sqrt D)`$ via CF of the quadratic. For $`N=13!`$ one has $`D=4\cdot13!\approx 2.5\cdot 10^{10}`$, $`\sqrt D\sim 1.6\cdot 10^5`$, feasible. The Python twin computed the $`n=13`$ unit (127-digit $`y`$) in well under a second.

**Expected output (load-bearing).** `issquare` true only at $`n=4,5,7`$; those periods equal 2. `core(13!,1)=[3003,1440]`. `lambda(5040)=12`, `lambda(720720)=60`. Order counts on $`(\mathbb{Z}/5040\mathbb{Z})^\times`$: $`1,31,8,96,248,768`$. At $`n=13`$: $`y\equiv 0\pmod{71}`$, $`x\equiv 1\pmod{71}`$, $`x\equiv 1\pmod{1440}`$, $`\gcd(y,13!)=1`$, $`127\nmid y`$.

## 15. Supplement, 22 September 2026

Not a rewrite of Master 10 or Master 11. Those files stay the archive. The statements below are what the explorer now computes and Master 12 (18 September) did not record.

**Identity 15.1 (the exponent is already at $`7\#`$).** $`\lambda(210)=\lambda(720)=\lambda(5040)=12`$. Passing from $`7\#`$ to $`7!=7\#\times 24`$ raises the powers of $`2`$ and $`3`$ and does not raise the exponent:
```math
\lambda(5040)=\mathop{\mathrm{lcm}}\nolimits (\lambda(16),\lambda(9),\lambda(5),\lambda(7))=\mathop{\mathrm{lcm}}\nolimits (4,6)=4\cdot 3=12,
```
because $`\gcd(4,6)=2`$. The lane step $`12`$ and the exponent $`12`$ are the same integer. There is no map from units to cell offsets.

**Computation 15.2 (orders, extending 9.1.5).** The least unit of order $`12`$ is $`11`$. Also $`\mathop{\mathrm{ord}}\nolimits (83)=12`$. $`\mathop{\mathrm{ord}}\nolimits (41)=\mathop{\mathrm{ord}}\nolimits (1361)=6`$: both residues are $`1`$ on the $`C_4`$ gears (modulo $`16`$ and modulo $`5`$), so the factor $`4`$ in $`\mathop{\mathrm{lcm}}\nolimits (4,6)`$ is missing. $`\mathop{\mathrm{ord}}\nolimits (71)=2`$, hence $`71^2\equiv 1\pmod{5040}`$. A divisor of $`5040`$ satisfies $`\lambda=12`$ if and only if it is divisible by $`5`$ or $`16`$, and by $`7`$ or $`9`$: $`24`$ of the $`60`$ divisors.

**Identity 15.3 ($`w^3`$ and the fixed set).** $`w=1361`$ has order $`6`$. Then $`w^3=881\equiv -1\pmod 9`$, $`881\equiv -1\pmod 7`$, and $`881\equiv 1`$ modulo $`16`$ and modulo $`5`$. The fixed points of multiplication by $`w`$ on $`\mathbb{Z}/5040\mathbb{Z}`$ are exactly the multiples of $`63`$: $`80`$ residues. The nontrivial powers are $`1361,2641,881,4561,3281`$. The prime ones are $`1361,881,4561`$. Factorizations: $`2641=19\cdot 139`$, $`3281=17\cdot 193`$.

**Computation 15.4 (the gap $`12`$ is a diameter, not $`\lambda`$).** Gaps are unbounded: for $`n\ge 2`$ the integers $`n!+2,\ldots,n!+n`$ are composite. The liminf is a different claim. The left-to-right admissible fill of $`[0,12]`$ is exactly $`\{0,2,6,8,12\}`$, and $`H(5)=12`$. Maynard’s symmetric test function
```math
F=70\,P_1 P_2-49\,P_1^2-75\,P_2+83\,P_1-34
```
on the $`5`$-simplex has ratio $`\rho=1417255/708216=2+823/708216`$. The Elliott–Halberstam conjecture, at any level past $`1416432/1417255`$, puts two primes in this tuple for infinitely many $`n`$. Bombieri–Vinogradov, which is proved, reaches only levels below $`1/2`$, and that needs $`\rho>4`$, hence $`k=50`$ rather than $`k=5`$. $`\lambda`$ and $`w`$ do not evaluate $`\rho`$.

**Computation 15.5 (the cell does not beat $`240`$).** $`\{0,12,30,42\}`$ sits inside the greedy tuples of diameters $`42`$ ($`k=12`$), $`210`$ ($`k=44`$), and $`246`$ ($`k=50`$). At diameter $`240`$ that greedy set has $`48`$ points. It first reaches $`49`$ at diameter $`242`$. Keeping only the cell and appending after $`42`$ reaches $`49`$ at diameter $`284`$.

**Remark 15.6 ($`360`$ is not a sieve integral).** Twin-admissible residues modulo $`5040`$ number $`360=8\cdot 3\cdot 3\cdot 5`$, the product of the local counts modulo $`16,9,5,7`$. No Maynard weight is stored on those residues, and no integral is evaluated there. $`196560=39\cdot 7!`$ does not convert the Leech minima into sieve weights.

**Identity 15.7 (hexagonal, classical).** $`H_n=n(2n-1)`$ is never prime for $`n\ge 2`$. The centered hexagonal numbers $`3n(n-1)+1=n^3-(n-1)^3`$ sum to $`n^3`$; the prime values are the cuban primes. $`71`$ and $`83`$ are $`2\pmod 3`$, hence inert in the Eisenstein integers, and neither is centered hexagonal.

---

## 16. Supplement, 23 September 2026

Session ledger. Grades as in the master. Not merged into Master 11. The floor is restated at the end so the next pass does not start from the last picture.

**Refuted 16.1 (full-height lanes are the sieve).** On a grid whose width $`W`$ is divisible by $`6`$, a column $`x`$ is composite in every row once the entry exceeds $`3`$, if and only if $`\gcd(x,W)>1`$. For $`W=72`$ that is $`48`$ columns. The $`24`$ live columns are the residues coprime to $`6`$, and $`\varphi(72)=24`$. The repeating block dead, live, dead, dead, dead, live is the sieve of $`2`$ and $`3`$. A prime cannot fall inside a packed composite block, because the block is built only from composite cells. The eighteen $`5\times 5`$ squares seen before packing each crossed a $`3`$-wide lane; largest-first packing gives the lane the space, and those squares do not survive. Not a prime law.

**Computation 16.2 (pairs in the live classes, modulo $`72`$).** Up to $`10^6`$, $`\mathrm{li}(x)/24=3276`$ and the $`24`$ class counts run from $`3234`$ to $`3294`$ (mean $`3271`$). On the $`72\times 70`$ sheet the expectation is $`28.7`$ and the counts run from $`25`$ to $`32`$. Prime pairs at distance $`72g`$, to $`10^6`$, match the Hardy–Littlewood series $`\mathfrak{S}(\{0,72g\})`$:

| $`g`$ | distance | series | observed | predicted |
|---|---|---|---|---|
| $`1`$ | $`72`$ | $`2.641`$ | $`16443`$ | $`16490`$ |
| $`2`$ | $`144`$ | $`2.641`$ | $`16338`$ | $`16490`$ |
| $`3`$ | $`216`$ | $`2.641`$ | $`16431`$ | $`16490`$ |
| $`4`$ | $`288`$ | $`2.641`$ | $`16413`$ | $`16490`$ |
| $`5`$ | $`360`$ | $`3.521`$ | $`21838`$ | $`21987`$ |
| $`6`$ | $`432`$ | $`2.641`$ | $`16305`$ | $`16490`$ |

The jump at $`g=5`$ is $`(5-1)/(5-2)=4/3`$, because $`5\mid 360`$. A model that only uses $`3/\log n`$ misses it ($`18679`$ against $`16443`$ at $`g=1`$). The short vertical runs on the sheet are this series, read too low. Classical. Not a new bias.

**Logged 16.3 ($`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ under a square, then it stops).** For $`n\in\{8,16,24,32\}`$, $`\mathop{\mathrm{lcm}}\nolimits (1..n)=m^2-k^2`$ with $`k^2`$ the distance to the next square.

| $`n`$ | $`m`$ | $`k`$ | reading |
|---|---|---|---|
| $`8`$ | $`29`$ | $`1`$ | $`\mathop{\mathrm{lcm}}\nolimits (1..8)=840`$ |
| $`16`$ | $`849`$ | $`9`$ | $`849=840+9=3\cdot 283`$, and $`283`$ is prime |
| $`24`$ | $`73173`$ | $`243`$ | $`243=3^5`$, so the distance is $`3^{10}`$ |
| $`32`$ | $`12016803`$ | $`1203`$ | $`1203=3\cdot 401`$, and $`401`$ is prime |

The only step with a mechanism is $`8\to 16`$:
```math
(840+9)^2-9^2=840\cdot 858=\mathop{\mathrm{lcm}}\nolimits (1..16),\qquad 858=2\cdot 3\cdot 11\cdot 13.
```
At $`n=48`$ and $`n=64`$ the distance to the nearest square is not a square. Finite run. Not promoted. Why the pure power of $`3`$ breaks between $`24`$ and $`32`$ is open.

**Computation 16.4 (where $`849^2`$ sits).** $`849^2=720801=\mathop{\mathrm{lcm}}\nolimits (1..16)+81`$. Also $`720720=720\cdot 1001=72\cdot 10010`$ and $`10010=10\cdot 1001`$, so the row count $`10010`$ is the side $`1001`$ scaled by the choice of width $`72`$. On the $`720\times 1001`$ rectangle the block covers $`0`$ through $`720719`$; $`849^2`$ is the next row, column $`81`$. $`\gcd(81,720)=9`$, a dead column, because $`849^2=9\cdot 283^2`$. Same fact on width $`72`$: row $`10011`$, column $`9`$.

**Computation 16.5 (Registry 80, exact).** Primes below $`10^7`$ in the $`1152`$ classes coprime to $`5040`$: mean $`576.89`$, minimum $`537`$, maximum $`616`$, spread $`79`$. The seven anchors, off that mean:

| lane | count | off the mean | first prime |
|---|---|---|---|
| $`11`$ | $`603`$ | $`+26.1`$ | $`11`$ |
| $`71`$ | $`590`$ | $`+13.1`$ | $`71`$ |
| $`83`$ | $`584`$ | $`+7.1`$ | $`83`$ |
| $`41`$ | $`572`$ | $`-4.9`$ | $`41`$ |
| $`29`$ | $`567`$ | $`-9.9`$ | $`29`$ |
| $`53`$ | $`556`$ | $`-20.9`$ | $`53`$ |
| $`17`$ | $`552`$ | $`-24.9`$ | $`17`$ |

The lead group $`11,71,83`$ matches the master. The anchor spread is $`51`$, which is the master's "$`\sim 50`$". $`41`$ is only five under the mean. The latest class opens at $`75539`$ (residue $`4979`$). Counted here, a non-residue among $`\{3,5,7,16\}`$ (odd squares modulo $`16`$ are $`1`$ and $`9`$) averages $`1.98`$ on the top $`100`$ classes and $`1.83`$ on the bottom $`100`$. The master recorded $`2.08`$ and $`1.88`$; the direction agrees, and the figure depends on the character. Pearson correlation of that count with the class size is $`0.034`$ over all $`1152`$ classes and $`-0.09`$ on the seven anchors. The master's $`r=-0.49`$ was a different score and is not recomputed here.

$`83`$ is third and is not supersingular. $`11`$ is first and is not the Brown partner of $`7!`$. The race does not feed Open Problem 71. Logged census, sharpened. The open problem stays open.

**Correction 16.6 (the parenthetical in Computation 15.2).** $`41\equiv 9\pmod{16}`$, and $`9`$ has order $`2`$, not $`1`$. $`41\equiv 1\pmod 5`$ only. The idle order-$`4`$ clock is the mod-$`5`$ gear, not both. $`1361\equiv 1`$ modulo $`16`$ and modulo $`5`$. Both residues still have order $`6`$: an order-$`2`$ reading on the mod-$`16`$ clock adds no new prime to $`\mathop{\mathrm{lcm}}\nolimits (2,6,1,2)`$.

**Computation 16.7 (four clocks).** The order in $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ is the lcm of the orders on the four gears. Readings $`(\mathrm{mod}\,16,\mathrm{mod}\,9,\mathrm{mod}\,5,\mathrm{mod}\,7)`$, then the order:

| residue | gears | order |
|---|---|---|
| $`11`$ | $`11/4,\ 2/6,\ 1/1,\ 4/3`$ | $`12`$ |
| $`17`$ | $`1/1,\ 8/2,\ 2/4,\ 3/6`$ | $`12`$ |
| $`29`$ | $`13/4,\ 2/6,\ 4/2,\ 1/1`$ | $`12`$ |
| $`41`$ | $`9/2,\ 5/6,\ 1/1,\ 6/2`$ | $`6`$ |
| $`53`$ | $`5/4,\ 8/2,\ 3/4,\ 4/3`$ | $`12`$ |
| $`71`$ | $`7/2,\ 8/2,\ 1/1,\ 1/1`$ | $`2`$ |
| $`83`$ | $`3/4,\ 2/6,\ 3/4,\ 6/2`$ | $`12`$ |
| $`w=1361`$ | $`1/1,\ 2/6,\ 1/1,\ 3/6`$ | $`6`$ |
| $`w^3=881`$ | $`1/1,\ 8/2,\ 1/1,\ 6/2`$ | $`2`$ |
| $`t_0=4159`$ | $`15/2,\ 1/1,\ 4/2,\ 1/1`$ | $`2`$ |
| $`-1=5039`$ | $`15/2,\ 8/2,\ 4/2,\ 6/2`$ | $`2`$ |

$`71`$ squares to $`1`$ on every clock, so $`71^2\equiv 1\pmod{5040}`$. Up to $`10^6`$, after removing $`2,3,5,7`$, the remaining $`78494`$ primes are flat across the legal residues modulo $`9`$, $`5`$, and $`7`$. On modulo $`16`$ the tilt is the ordinary one: residue $`1`$ is $`51`$ short of $`9812`$, and residues $`3`$ and $`15`$ are $`25`$ long. Not a framework deviation.

**Already computed, now pointed at from this ledger.** Lemke Oliver–Soundararajan hour offsets live in the CF lab and in `arith.test.ts`: offset $`0`$ is suppressed, and the three odd offsets exceed the two even ones. Classical, 2016. Identity 15.3, Computation 15.4, Computation 15.5, and Correction 9.1.3 ($`\lambda(720720)=60`$) stand.

**Still open.** (1) Why the Brown partner of $`7!`$ is the largest supersingular prime. The race is not a mechanism. (2) Why the stabilizer is required to contain $`-I`$. Uniqueness given that criterion is already proved. (3) A generating set for $`\mathrm{Co}_0`$ from two-constant maps. (4) Which of the $`1344`$ Fano dictionaries carries Wilson's basis. *(Answered in 20.4: the $`192`$ in one coset.)* (5) A map from $`7!`$ to the NMC split between the $`11`$-ray and the silent $`41`$-hub. (6) Why the square distance in 16.3 stops being a pure power of $`3`$ between $`n=24`$ and $`n=32`$.

**Floor, for the next pass.** Four clocks, exponent $`12`$, $`1152`$ legal readings. Live columns are the sieve of $`2`$ and $`3`$. Pair counts are the Hardy–Littlewood series. Deviations still without a full reason: $`71^2=7!+1`$ as an Ogg fact; the cell offsets past Computation 15.5; the criterion $`-I`$; the lcm run in 16.3.

---

## 17. Supplement, 23 September 2026, floor ledger

Filed from the floor benches the same day. Each row was regenerated before it was written. Grades as in that ledger.

**Theorem 17.1 (seven-smooth neighbors, Størmer–Lehmer).** The primes $`p`$ with $`p^2-1`$ seven-smooth are exactly
```math
2,3,5,7,11,13,17,19,29,31,41,71,97,127,251,449,4801.
```
Lehmer’s form of Størmer’s theorem puts every consecutive $`\{2,3,5,7\}`$-smooth pair among the first $`M=4`$ solutions of the $`15`$ equations $`x^2-2qy^2=1`$, $`q`$ square-free and $`7`$-smooth, $`q\neq 2`$. An odd prime $`p`$ has $`p^2-1`$ seven-smooth exactly when $`p`$ equals such an $`x`$ and both $`(x\pm 1)/2`$ are $`7`$-smooth. That search, rerun here through `lehmerConsecutivePairs(7)`, returns these sixteen odd primes. The even prime is the check $`2^2-1=3`$.

**Identity 17.2.** $`S(5040)`$ is that list with prime powers capped by $`2^4\cdot 3^2\cdot 5\cdot 7`$:
```math
2,3,5,7,11,13,17,19,29,41,71.
```
The six that fail the cap are $`31`$ (excess $`2^5`$), $`97`$ (excess $`2^5\cdot 7^2`$), $`127`$ (excess $`2^7`$), $`251`$ (excess $`5^3`$), $`449`$ (excess $`2^6\cdot 5^2`$), $`4801`$ (excess $`2^6\cdot 5^2\cdot 7^4`$). Nothing outside the seventeen can be added by raising a power of $`2`$, $`3`$, $`5`$, or $`7`$: a higher power is still $`7`$-smooth, and every $`7`$-smooth neighbor is already on the list.

**Logged 17.3.** A named residue lies on the list only when the largest prime factor of $`p^2-1`$ allows it. Bound $`7`$ contains $`41`$ and $`71`$, and does not contain $`53`$, $`83`$, $`881`$, $`1361`$, or $`4159`$. Bound $`11`$ adds $`881`$. Bound $`13`$ adds $`53`$ and $`4159`$. The same factor sends $`83`$ to smoothness $`41`$ and $`1361`$ to smoothness $`227`$. No Pell search is required at those two bounds, and no map from the cell offsets is claimed.

**Correction 17.4 (of Computation 16.3).** The square distance from $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ up to the next square is not a pure power of $`3`$. The sample $`n=8,16,24,32`$ read $`k=1,9,243,1203`$. On the full jump list the pure powers of $`3`$ are only $`n=8`$ ($`k=1`$), $`n=9`$ ($`k=9`$), $`n=16`$ ($`k=9`$), and $`n=23`$ ($`k=243`$). Other jumps where the distance is nevertheless a square: $`n=4,5`$ ($`k=2`$); $`n=11`$ ($`k=13`$); $`n=13`$ ($`k=29`$); $`n=17`$ ($`k=69=3\cdot 23`$); $`n=25`$ ($`k=181`$); $`n=27`$ ($`k=653`$); $`n=29`$ ($`k=1236=2^2\cdot 3\cdot 103`$); $`n=31`$ ($`k=1613`$); $`n=32`$ ($`k=1203=3\cdot 401`$). The $`8\to 16`$ shift by $`9`$ stands. The $`3`$-power reading was the sample. Open item (6) of Supplement 16 is retired.

**Census 17.5.** The square distance stops at $`n=36`$, through the limit $`n=4000`$. From $`n=37`$ through $`4000`$ it is not a square. $`\mathop{\mathrm{lcm}}\nolimits `$ is constant between prime powers, so $`n=33,34,35,36`$ repeat the gap at $`n=32`$, and $`37`$ is the first prime that moves it. This does not say the gap never returns past $`4000`$.

**Open 17.6.** Why the square distance stops is not identified. The stop at $`37`$ is a computed fact inside the limit. No local rule at the prime $`37`$ is claimed. (Logged 49.1 gives a heuristic explanation: it is a Brocard-type problem, and no local rule is expected.)

**Theorem 17.7.** Two primes in $`(n/2,n]`$ make the kernel $`K_n`$ composite. Such a prime has valuation $`1`$ in $`n!`$, so it divides $`K_n`$. Two of them divide the square-free kernel. A prime kernel can occur only for those $`n`$ where $`(n/2,n]`$ contains at most one prime, and even then only if every smaller valuation is even.

**Theorem 17.8.** $`K_n`$ is prime if and only if $`n\in\{2,6,10\}`$, with $`K_2=2`$, $`K_6=5`$, $`K_{10}=7`$. For $`n\ge 50`$, Nagura (1952) gives a prime in $`(x,6x/5)`$ whenever $`x\ge 25`$; at $`x=n/2`$ and at $`x=3n/5`$ the two primes are distinct and both lie in $`(n/2,n]`$. Nagura is cited, not reproved. For $`11\le n\le 49`$ the same count was checked by sieve: every such $`n`$ has two primes in the half-interval. Among $`n\le 10`$ the half-interval is thin only at $`1,2,4,6,10`$, and the valuations leave a prime kernel only at $`2,6,10`$.

**Theorem 17.9.** A prime $`x`$-coordinate of $`x^2-5040 y^2=1`$ can occur only at a power-of-two index. Write $`x_k+y_k\sqrt{5040}=(71+\sqrt{5040})^k`$, so $`x_0=1`$, $`x_1=71`$, and $`x_{k+1}=142 x_k-x_{k-1}`$. Then $`x_d\mid x_n`$ whenever $`d\mid n`$ and $`n/d`$ is odd. If $`k=2^a\cdot m`$ with $`m>1`$ odd, $`d=2^a`$ gives $`1<x_d<x_k`$, so $`x_k`$ is composite. If $`k>1`$ is odd, $`71\mid x_k`$.

**Census 17.10.** The only prime $`x`$-coordinate through $`k=256`$ is $`x_1=71`$. Checked factors: $`k=2`$ is $`17\cdot 593`$; $`k=4`$ is $`97\cdot 383\cdot 5471`$; $`k=8`$ is $`641\cdot 32833\cdot 3925869377`$; $`k=32`$ is divisible by $`257`$ (cofactor $`67`$ digits); $`k=64`$ by $`348671`$ (cofactor $`132`$ digits); $`k=128`$ by $`73727`$ (cofactor $`271`$ digits). A base-$`2`$ Miller–Rabin witness proves $`x_{16}`$ and $`x_{256}`$ composite. These are Pell solutions with $`y_k>1`$ for $`k>1`$. They are not further solutions of $`7!+1=m^2`$, which is the case $`y=1`$, index $`k=1`$.

---

## 18. Supplement, 24 September 2026

The two counts were already in the explorer. The quotient was not. The square-distance census was already Census 17.5. The factor-pair form was not.

**Identity 18.1.** Let $`A(N)`$ be the number of residues modulo $`N`$ coprime to $`N`$ at both $`x`$ and $`x+2`$. For $`7\le n\le 10`$ the primes dividing $`n!`$ are exactly $`\{2,3,5,7\}`$, so the ratios do not depend on the exponents:
```math
\frac{\varphi(n!)}{n!}=\frac{8}{35},\qquad \frac{A(n!)}{n!}=\frac{1}{14}.
```
Hence $`n!\cdot 4!/\varphi(n!)=7\#/2=105`$ and $`10\bigl(\varphi(n!)+A(n!)\bigr)=3\cdot n!`$. On $`11\le n\le 12`$ the extra prime is $`11`$ and $`(\varphi+A)/n!=41/154`$. At $`n=13`$ the ratio is $`69/286`$.

**Identity 18.2.** $`72=3\times 4!`$. Then $`16\times 72=1152=\varphi(5040)`$ and $`5\times 72=360=A(5040)`$. Also $`7\times 71=497`$, $`7\times 72=504`$, $`7\times 73=511`$, and $`10\times 504=5040`$. And $`111=3\times 37`$, so $`7\times 111=777`$. These are products. No map is claimed.

**Identity 18.3.** Let $`L=\mathop{\mathrm{lcm}}\nolimits (1..n)`$ for $`n\ge 4`$, so $`4\mid L`$, and let $`c=\lceil\sqrt{L}\rceil`$. Write $`M=L/4`$. Then $`c^2-L`$ is a square if and only if some positive integers $`a,b`$ satisfy $`ab=M`$ and $`a+b=c`$. In that case $`c^2-L=(b-a)^2`$, and the $`k`$ of Census 17.5 is $`\lvert b-a\rvert`$.

*Proof.* If $`a+b=c`$ and $`ab=L/4`$, then $`(b-a)^2=(a+b)^2-4ab=c^2-L`$. Conversely if $`c^2-L=y^2`$, squares modulo $`4`$ force $`c`$ and $`y`$ both even or both odd, so $`a=(c-y)/2`$ and $`b=(c+y)/2`$ are integers, $`a+b=c`$, and $`ab=L/4`$.

**Computation 18.4.** On $`4\le n\le 40`$ the distance is a square exactly when the closest factor pair sums to $`c`$. At $`n=37`$, $`L=5342931457063200`$, $`c=73095359`$, and the closest pair is $`36538425+36556936=c+2`$. The miss is $`+2`$. The same $`L`$ runs through $`n=40`$. This is the factor-pair form of Open 17.6. It does not say why the miss is $`2`$, and it does not extend Census 17.5 past $`4000`$. Open 17.6 stays open.




---

## 19. Supplement, 29 September 2026

Independent regeneration of the Master 10 certificates that the explorer does not recompute (§14: "Golay, Steiner, Leech, octavian $`E_8`$, MOG, transfer"), and of Supplements 16–18. Everything below was rebuilt from definitions in Python (exact rational arithmetic for the octonions). No registry status is regraded; where a statement needs widening it is filed as a Correction.

**Correction 19.1 (front matter, PARI one-liners).** The front matter called `quadunit(4*core(n!))` a unit of the maximal order and recommended `contfrac(sqrt(n!))` for the period. Discriminant $`4K_n`$ gives the order $`\mathbb{Z}[\sqrt{K_n}]`$, which is not maximal when $`K_n\equiv 1\pmod 4`$ (Remark 3.3), and `contfrac(sqrt(n!))` is floating (Appendix P, item 1). The front matter now agrees with Appendix P.

**Computation 19.2 (Supplements 16 and 18, regenerated).** Lane race below $`10^7`$: mean $`576.89`$, minimum $`537`$, maximum $`616`$, anchors $`603,590,584,572,567,556,552`$, latest class opens at $`75539`$ (residue $`4979`$). Pairs at distance $`72g`$ below $`10^6`$: $`16443,16338,16431,16413,21838,16305`$. Identity 18.1: $`\varphi/n!=8/35`$, $`A/n!=1/14`$ and $`10(\varphi+A)=3\,n!`$ exactly on $`7\le n\le 10`$; $`41/154`$ at $`n=11,12`$; $`69/286`$ at $`n=13`$; $`A(5040)=360`$. Identity 18.3 matches the square-gap census at every $`4\le n\le 40`$; the miss at $`n=37`$ is $`+2`$. All exact.

**Remark 19.3 (Identity 18.3, "closest").** Any factor pair $`ab=L/4`$ has $`a+b\ge 2\sqrt{L/4}=\sqrt L`$, so $`a+b\ge c`$. A pair with $`a+b=c`$ is therefore automatically the closest pair. The word "closest" in Computation 18.4 needs no separate check.

**Computation 19.4 (octavian ring, Registry 18–20).** Basis $`1=i_\infty,i_0,\ldots,i_6`$, $`i_ti_{t+1}=i_{t+3}`$ (Wilson). $`L`$ spanned by the $`112`$ vectors $`\pm i_t\pm i_u`$ and the $`128`$ vectors $`\tfrac12(\pm1\pm i_0\pm\cdots\pm i_6)`$ with an odd number of minus signs; $`A=\tfrac12(1+i_0)L`$. Then $`A`$ has $`240`$ units, all of norm $`1`$, and all $`57600`$ products of units are units (zero closure failures). Unit orders: $`1`$ (one), $`2`$ (one, $`-1`$), $`3`$ ($`56`$), $`4`$ ($`126`$), $`6`$ ($`56`$). No order $`12`$: Registry 20 stands. Right multiplication by each of the $`56`$ order-$`6`$ units splits the $`240`$ units into forty $`6`$-cycles: Registry 19 stands.

Note for the record: the naive assignment of the $`240`$ $`E_8`$ roots as octonions, without the twist by $`\tfrac12(1+i_0)`$, is not closed (Kirmse's mistake, Coxeter 1946; Conway–Smith 2003). The registry's construction is the twisted one and is closed.

**Computation 19.5 (Registry 21).** Over all $`57600`$ pairs $`(a,b)`$ of units, $`x\mapsto (xa)b`$ has order $`1,2,3,4,6`$ with counts $`240,240,13440,30240,13440`$. Never $`12`$. Registry 21 stands.

**Correction 19.6 (Registry 22, widened).** Bimultiplication $`x\mapsto axb`$ reaches order $`12`$ on $`34272`$ of the $`57600`$ pairs (the same count for $`(ax)b`$ and $`a(xb)`$). The characteristic polynomials of the order-$`12`$ maps fall in five classes, not one:

| characteristic polynomial | pairs |
|---|--:|
| $`\Phi_4^2\Phi_{12}`$ | $`16128`$ |
| $`\Phi_3^2\Phi_{12}`$ | $`6048`$ |
| $`\Phi_6^2\Phi_{12}`$ | $`6048`$ |
| $`\Phi_1^2\Phi_4^2\Phi_3`$ | $`3024`$ |
| $`\Phi_2^2\Phi_4^2\Phi_6`$ | $`3024`$ |

The class named in Registry 22 is real. It is not the only one, and not the largest. The largest is $`\Phi_4^2\Phi_{12}`$.

**Computation 19.7 (Registry 23).** For all $`56`$ order-$`6`$ units $`h`$, $`R_h`$ has characteristic polynomial $`\Phi_6^4`$, the characteristic polynomial of $`c^5`$ for a Coxeter element $`c`$ of $`W(E_8)`$ ($`h=30`$, exponents $`1,7,11,13,17,19,23,29`$). Each $`R_h`$ has a $`\zeta_6`$-eigenvector orthogonal to none of the $`240`$ roots, so $`R_h`$ is $`\zeta_6`$-regular. $`R_h`$ preserves $`A`$, hence lies in $`\mathrm{Aut}(E_8)=W(E_8)`$. Springer: regular elements of the same order are conjugate. Registry 23 stands.

**Not regenerated.** Registry 24 (the title does not fix a checkable statement). Registry 32 (the invalid matrix is not in this file). Registry 63–66 (Wilson's dictionary and the $`1344`$ transfer count).

**Computation 19.8 (Registry 27–28, 45–46).** Hexacode $`\{(a,b,c,\varphi(1),\varphi(\omega),\varphi(\bar\omega))\}`$ with $`\varphi(x)=ax^2+bx+c`$ over $`\mathbb{F}_4`$: $`64`$ words, linear, weights $`0^1\,4^{45}\,6^{18}`$, minimum weight $`4`$. MOG: $`4\times 6`$ array, rows labelled $`0,1,\omega,\bar\omega`$; a set is a Golay word iff every column and the top row have one common parity and the column scores form a hexacode word. That rule gives $`4096`$ words, $`\mathrm{GF}(2)`$-rank $`12`$, weight enumerator $`1+759x^8+2576x^{12}+759x^{16}+x^{24}`$. The cyclic construction (generator $`x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$, extended by parity) gives the same enumerator. The $`759`$ octads cover each of the $`\binom{24}{5}=42504`$ five-sets exactly once: $`S(5,8,24)`$.

**Computation 19.9 (Registry 44).** In the Hurwitz order, $`0,1,\omega,\bar\omega`$ with $`\omega=\tfrac12(-1+i+j+k)`$ are distinct modulo $`(1+i)`$. $`\omega^2\equiv\bar\omega`$, $`\omega\bar\omega\equiv 1`$, $`\omega+\bar\omega\equiv 1`$, $`\omega^3\equiv 1`$. The $`24`$ Hurwitz units fall $`8,8,8`$ on $`1,\omega,\bar\omega`$. So $`H/(1+i)H\cong\mathbb{F}_4`$ with generator $`\omega`$.

**Computation 19.10 (Registry 30, 47).** Minimal vectors of the Leech lattice (scaled by $`\sqrt8`$, norm $`32`$), built from the MOG code: $`97152`$ of shape $`(\pm2^8,0^{16})`$, $`98304`$ of shape $`(\mp3,\pm1^{23})`$, $`1104`$ of shape $`(\pm4^2,0^{22})`$. Total $`196560=39\cdot 7!`$, all distinct, all norm $`32`$, all pass the Conway–Sloane membership test. Sampled inner products lie in $`\{0,\pm8,\pm16\}`$; sampled sums lie in the lattice. On $`20000`$ random pairs, two minimal vectors are congruent modulo $`2\Lambda`$ only when $`w=\pm v`$, consistent with the $`98280`$ classes of $`\Lambda/2\Lambda`$ that carry minimal vectors.

**Computation 19.11 (Registry 25, 26, 31).** Direct count of $`E_8`$ vectors of norm $`2,4,6`$: $`240,2160,6720=240\sigma_3(n)`$. $`D_4`$ vectors of norm $`2n`$, $`n=1..5`$: $`24,24,96,24,144=24\,\sigma(\text{odd part of }n)`$. $`E_4^3-720\Delta=1+0q+196560q^2+16773120q^3+398034000q^4`$. $`j=E_4^3/\Delta=q^{-1}+744+196884q+21493760q^2`$, and $`196884=196560+324=196883+1`$. Registry 29, $`\lvert M_{24}\rvert=2^{10}3^3\cdot5\cdot7\cdot11\cdot23`$, is cited, not computed.

**Floor, for the next pass.** The Master 10 certificates 18–23, 25–31, 44–47 regenerate. One widening (19.6). Still not regenerated: 24, 32, 63–66.
---

## 20. Supplement, 29 September 2026, second pass

Continuation of Supplement 19. Every row below was rebuilt from definitions. Master 11 statuses in §R are copied, not regraded; the new column in §R points each tested entry to the row here or in Supplement 19.

**Correction 20.1 (Registry 32, scope; superseded by 22.1.2).** A pure double circulant $`[I_{12}\mid C]`$, with $`C`$ the $`12\times 12`$ circulant of one row, *can* generate the Golay code. Among all $`12`$-bit first rows, $`24`$ give minimum weight $`8`$ and hence the Golay code (all of row weight $`7`$; for example $`000101111011`$). The bordered circulant $`\left(\begin{smallmatrix}0&\mathbf 1^T\\ \mathbf 1&A\end{smallmatrix}\right)`$, $`A`$ the $`11\times 11`$ circulant of $`\{0\}\cup\mathrm{QR}(11)`$ (row $`11011100010`$), gives the Golay enumerator; the same border on $`J-A`$ does not (minimum weight $`7`$). Registry 32 holds for the specific matrix it names. It does not hold as a claim that no circulating systematic form exists. The matrix behind "(179)" is not in this file and was not regenerated.

**Correction 20.2 (Registry 10, 24, 158: the $`1152`$ coincidence).** $`W(F_4)`$ was generated from the $`48`$ root reflections: $`1152`$ elements, non-abelian. Element orders:

| order | 1 | 2 | 3 | 4 | 6 | 8 | 12 |
|---|--:|--:|--:|--:|--:|--:|--:|
| $`W(F_4)`$ | 1 | 139 | 80 | 228 | 464 | 144 | 96 |
| $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ | 1 | 31 | 8 | 96 | 248 | — | 768 |

The integer equality $`\varphi(5040)=\lvert W(F_4)\rvert=1152`$ is a theorem (Registry 10 stands as an identity of integers). The groups are not isomorphic: one is abelian of exponent $`12`$, the other is non-abelian with elements of order $`8`$. Registry 158's "equality open" is closed in the negative for any group isomorphism; what could remain open is a non-isomorphic map, and none is proposed. Registry 24 ("does not lift to $`E_8`$") is moot at the group level, since the identification already fails at $`F_4`$.

**Computation 20.3 (Registry 12).** Right multiplication by $`q_H=\tfrac12(1+i+j+k)`$ has order $`6`$, lies in the generated $`W(F_4)`$, maps the $`48`$ $`F_4`$ roots to themselves, and splits them into eight $`6`$-cycles. Stands.

**Computation 20.4 (Registry 54, 63–65; Open item (4) of Supplement 16).** The Cayley–Dickson table $`(a,b)(c,d)=(ac-\bar d b,\ da+b\bar c)`$ has triples $`\{123,145,167,246,257,347,356\}`$. Signed permutations of the seven imaginary units carrying it onto Wilson's $`i_ti_{t+1}=i_{t+3}`$: exactly $`1344=2^6\cdot 21=8\cdot 168`$ (Registry 63, 64 stand). Wilson's table has the same number of signed-permutation automorphisms, so the dictionaries form one coset of a group of order $`1344`$. All $`1344`$ preserve the lattice $`L`$. Only $`192`$ preserve the ring $`A=\tfrac12(1+i_0)L`$. The $`1344`$ carry $`A`$ to exactly $`7`$ distinct images, each a closed ring: the seven maximal integral octonion orders. So a dictionary picked at random carries the ring, and anything defined through it, with probability $`1/7`$. That is the content of Registry 65, now quantified, and it answers Open item (4): the dictionaries that carry Wilson's basis *as a ring* are one coset of $`192`$, not one dictionary. Registry 54: $`(x\bar u)u=x`$ holds for all $`240`$ units $`u`$ against a random sample of $`x`$.

**Computation 20.5 (Registry 52, 53).** Octonionic Leech lattice, $`N(x,y,z)=\tfrac12(x\bar x+y\bar y+z\bar z)`$, $`x,y,z\in L`$. The conjugation bars matter:

| pair sums $`x+y,\ldots`$ in | triple $`x+y+z`$ in | norm 2 | norm 3 | norm 4 | norm 6 |
|---|---|--:|--:|--:|--:|
| $`Ls`$ | $`L\bar s`$ | 0 | 0 | 196560 | 16773120 |
| $`L\bar s`$ | $`Ls`$ | 0 | 0 | 196560 | 16773120 |
| $`Ls`$ | $`Ls`$ | 720 | 0 | 179280 | 16954560 |
| $`L\bar s`$ | $`L\bar s`$ | 720 | 0 | 179280 | 16954560 |

Only opposite conjugates on the two conditions give the Leech lattice (theta $`1+196560q^2+16773120q^3`$, Computation 19.11). A transcription with the same bar on both is $`E_8\oplus E_8\oplus E_8`$, with $`720`$ vectors of norm $`2`$ (Proposition 26.8). The $`196560`$ minimal vectors were materialized. Diagonal maps $`(x,y,z)\mapsto(xu,yu,zu)`$ and $`(ux,uy,uz)`$, over all $`1136`$ integral unit candidates ($`\pm1,\pm i_t`$, and every $`\tfrac12(\pm e_a\pm e_b\pm e_c\pm e_d)`$): only $`u=\pm1`$ preserves $`\Lambda_{\mathbb O}`$, on either side. Registry 53 stands. Registry 66 (native generators) was not regenerated: the generators are not in this file.

**Computation 20.6 (Registry 55).** Icosian ring: $`120`$ units, $`\mathbb{Z}`$-rank $`8`$. Write $`N(x)=a+b\varphi`$. The forms $`a+b`$ (which is $`x+y`$ for $`N=x+y\sqrt5`$, the standard golden form) and its Galois twin $`a`$ ($`=x-y`$) are both positive definite, even and unimodular on the icosian ring, hence $`E_8`$. The field trace $`2a+b`$ is even and positive definite but has determinant $`625`$: not $`E_8`$. The forms $`b`$ and $`a-b`$ are unimodular but indefinite. Registry 55 stands.

**Computation 20.7 (Registry 41–43, 57, 62).** $`\pi(5040)=240`$. On $`2\le n\le 3100`$, $`\pi(n)=n`$ exactly at $`24,120,600,3000`$, and $`\pi(15000)=15000`$. No Wall–Sun–Sun prime below $`10^6`$ ($`F_{p-(p/5)}\bmod p^2`$ by fast doubling). $`\varphi(720720)=138240`$. $`196884=2^2\cdot 3^3\cdot 1823`$, $`1823`$ prime. All stand.

**Computation 20.8 (Registry 17, 33, 38, 48–50, 89).** Genus of $`X_0(p)^+`$ from $`g=\tfrac12(g_0+1)-\tfrac14\nu`$, $`\nu=h(-4p)`$ (plus $`h(-p)`$ when $`p\equiv 3\pmod 4`$), class numbers by reduced forms. Genus $`0`$ on $`p<300`$: exactly the $`15`$ supersingular primes. Genus $`1`$: $`37,43,53,61,79,83,89,101,131`$, so $`53`$ and $`83`$ have genus $`1`$ (Registry 49). Genus $`2`$: $`67,73,103,107,167,191`$. $`X_0(97)^+`$ has genus $`3`$ (Registry 50's refutation stands). Euler-lucky primes $`x^2+x+p`$, $`0\le x\le p-2`$: exactly $`2,3,5,11,17,41`$ below $`200`$; $`4p-1`$ runs through the Heegner numbers $`7,11,19,43,67,163`$, and the three largest belong to $`11,17,41`$ (Registry 38). $`196883=47\cdot 59\cdot 71`$; $`e^{\pi\sqrt{163}}=640320^3+744-7.4999\ldots\times10^{-13}`$ to $`50`$ digits.

**Still not regenerated at this pass.** Registry 16, 60, 61, 35, 37 and the scope of 32 and 66: all taken up in Supplement 21 once the working notes were supplied.

**Floor, for the next pass.** Of the Master 10 certificates, every entry whose statement can be read off its title now regenerates, with two widenings (19.6, 20.1) and one closure (20.2: $`1152`$ is an integer coincidence, not a group identification).

## 21. Supplement, 29 September 2026, third pass

Rows 16, 32, 34–35, 37–38, 60, 61, 66, from the working notes supplied after Supplement 20, regenerated.

**Computation 21.1 (Registry 16, with base rate).** $`3991=13\cdot307`$, a unit modulo $`5040`$. The quadratic characters of $`(\mathbb{Z}/5040\mathbb{Z})^\times`$ form $`\mathbb{F}_2^5`$ (two from modulo $`16`$, one each from $`9,5,7`$). Exactly $`4`$ of the $`32`$ are constant on $`\{41,53,71,83,3991\}`$: a Klein four-group, so the five residues lie in one coset of an index-$`4`$ subgroup. The statement stands. Base rate, $`20000`$ random $`5`$-sets of units: $`2`$ constant characters $`60.0\%`$, $`4`$ constant $`37.2\%`$, $`8`$ constant $`2.8\%`$, $`16`$ constant $`0.02\%`$. About $`40\%`$ of random $`5`$-sets localize at least this far. Grade as Logged with that base rate, not as a signal.

**Remark 21.2 (Registry 32, arithmetic of the note).** The matrix $`A`$ is not in the file, so the $`179`$ is not regenerated. The note's other figures are internally consistent: $`179\cdot 128=22912`$, and $`759\cdot 128=97152`$ is exactly the count of Leech minimal vectors of shape $`(\pm2^8,0^{16})`$ (Computation 19.10). Correction 20.1 (pure circulants can work) still applies to the general wording.

**Computation 21.3 (Registry 34–35).** Largest prime dividing the order: $`\lvert W(F_4)\rvert=2^7 3^2`$ gives $`3`$; $`\lvert W(E_8)\rvert=2\cdot8\cdot12\cdot14\cdot18\cdot20\cdot24\cdot30=696729600=2^{14}3^5 5^2 7`$ gives $`7`$; $`\lvert M_{24}\rvert`$ and $`\lvert\mathrm{Co}_0\rvert=2^{22}3^9 5^4 7^2\cdot11\cdot13\cdot23`$ give $`23`$; $`\lvert\mathbb{M}\rvert`$ gives $`71`$. $`196883=47\cdot59\cdot71`$, the three largest supersingular primes. The ladder $`3\to7\to23\to71`$ stands as stated. It is a list of four orders, not a chain of maps.

**Computation 21.4 (Registry 37–38).** To $`60`$ digits, $`j\bigl(\tfrac{1+\sqrt{-163}}{2}\bigr)=-640320^3`$, $`j\bigl(\tfrac{1+\sqrt{-67}}{2}\bigr)=-5280^3`$, $`j\bigl(\tfrac{1+\sqrt{-43}}{2}\bigr)=-960^3`$ (imaginary parts below $`10^{-46}`$). Rabinowitsch as in 20.8. The cited chain stands. "Connects to the Monster through $`j`$" is the cited theorem (Borcherds 1992); no new map is claimed.

**Computation 21.5 (Registry 60).** Of the $`360`$ twin-admissible residues modulo $`5040`$, all are $`\equiv 5\pmod 6`$, all have digital root in $`\{1,2,4,5,7,8\}`$, and exactly $`120`$ have digital root in $`\{1,4,7,8\}`$, all of them $`\equiv 8\pmod 9`$. Lemma stands.

**Computation 21.6 (Registry 61).** Residues of $`41,53,71,83,3991`$ modulo $`23`$: $`18,7,2,14,12`$. Signed Legendre symbols $`+1,-1,+1,-1,+1`$, sum $`+1`$. Euler's criterion unsigned gives $`1,22,1,22,1`$, sum $`47`$: the reported defect, reproduced exactly. Correction stands; null standard deviation $`\sqrt5`$.

**Correction 21.7 (Registry 66, not reproduced; superseded by 23.3).** On $`\Lambda_{\mathbb O}`$ as built in 20.5 (pair sums in $`Ls`$, triple in $`L\bar s`$), with all $`196560`$ minimal vectors checked (they span the lattice, so this decides preservation):

| map | preserves $`\Lambda_{\mathbb O}`$ |
|---|---|
| $`(x,y,z)\mapsto(y,z,x)`$, $`(y,x,z)`$ | yes |
| sign changes on any slots | yes |
| one slot $`\mapsto`$ $`xu`$ or $`ux`$, $`1136`$ integral units $`u`$ | only $`u=\pm1`$ |
| $`(xu,yv,zw)`$, $`(ux,vy,wz)`$, $`u,v,w\in J=\{\pm1,\pm i_t\}`$ | only sign changes |
| $`x\mapsto uxu`$ on one slot or all three; $`x\mapsto ux\bar u`$ on all three | only $`u=\pm1`$ |

So the 3-cycle holds, and permutations with sign changes give a monomial group of order $`48`$. "One-slot right multiplication by suitable units yields further symmetries" is not reproduced for any integral unit. The native construction may use other units or non-monomial maps; those are not in this file. A relabelling by any of the $`1344`$ dictionaries (20.4) carries this result across, so a different Fano table does not change it; a lattice with the same bar on both conditions (20.5) would.

**Computation 21.8 (Registry 32, journal code recovered, 29 September).** The construction recovered from the working journals: $`C`$ the $`11\times11`$ circulant with $`C_{ij}=1`$ iff $`i=j`$ or $`j-i\bmod 11\in\{1,3,4,5,9\}`$; $`A`$ the $`12\times12`$ matrix of ones with $`A_{00}=0`$ and $`A_{[1..11],[1..11]}=C`$; $`G=[I_{12}\mid A]`$. Its rows:

    011111111111
    111011100010
    101101110001
    110110111000
    101011011100
    100101101110
    100010110111
    110001011011
    111000101101
    111100010110
    101110001011
    110111000101

Run exactly as written, it gives $`4096`$ codewords with enumerator $`1+759x^8+2576x^{12}+759x^{16}+x^{24}`$: the Golay code. $`AA^{T}\equiv I\pmod 2`$, so $`GG^T\equiv 0`$ and the code is self-dual, as it must be. This is the bordered double circulant of Correction 20.1. Nearby variants were checked: dropping the diagonal of $`C`$, or setting $`A_{00}=1`$, gives minimum weight $`7`$ and $`506`$ weight-$`8`$ words; using non-residues $`\{2,6,7,8,10\}`$ with the diagonal also gives the Golay code; transposing $`C`$ changes nothing. None of the $`32`$ variants gives $`179`$. Truncated enumeration of the correct code does not give $`179`$ either (messages of weight $`\le k`$ give $`11,77,242,517,682,748,759`$).

Consequence for Registry 32. The generator in the journal code is correct. The statement "the defect is in the block $`A`$" does not match the recovered code, so the $`179`$ came from a different matrix or a different routine, not from this one. The Correction's operative conclusion stands: anything computed over the $`179`$-word object is void, and the recomputation runs over $`759\cdot128=97152`$. The matrix above is now in the file and can serve as the repaired standard alongside the cyclic construction.

**Floor.** From the Master 10 block, not regenerated: the units of 66. (The $`179`$ is resolved in Supplement 22.)

---

## 22. Supplement, 30 September 2026: the Golay standard, and corrections cleanup

The original Registry 32 matrix could not be recovered. This supplement replaces it with a certified standard and records why the lost object behaved as it did. It then applies the corrections that were still outstanding across the companion files and indexes every correction in this file.

**Theorem 22.0 (where a weight-8 count of 179 can come from).** Let $`C`$ be a binary self-dual $`[24,12]`$ code with every weight $`\equiv 0\pmod 4`$. Gleason's theorem gives
```math
W_C=(x^8+14x^4y^4+y^8)^3+a\,x^4y^4(x^4-y^4)^4,
```
so $`A_4=a+42`$, $`A_8=591-4a`$, and therefore
```math
A_8 = 759 - 4A_4 .
```
Checked on $`e_8^3`$ ($`A_4=42`$, $`A_8=591`$) and on $`d_{24}^+`$ ($`A_4=66`$, $`A_8=495`$), both built here. The nine such codes at length $`24`$ (Pless–Sloane, *J. Combin. Theory A* **18** (1975)) have $`A_4\le 66`$, attained by $`d_{24}^+`$. Hence $`A_8\ge 495`$ for every self-dual doubly-even $`[24,12]`$ code, and $`A_8=179`$ (which would need $`A_4=145`$) is impossible. The lost matrix did not satisfy $`AA^T\equiv I\pmod 2`$.

**Computation 22.0.1 (forensics on the lost object).**

| object | weight-8 words |
|---|---|
| standard $`A`$ below | $`759`$ |
| any single bit of $`A`$ flipped (all $`144`$) | $`506`$ |
| any two bits flipped (all $`10296`$ pairs) | $`362`$, $`407`$ or $`618`$ |
| random $`12\times 12`$ matrix, $`4000`$ samples | mean $`179.65`$, median $`179`$, s.d. $`12.7`$ |
| random, exact expectation $`\sum_{k\ge1}\binom{12}{k}\binom{12}{8-k}/2^{12}`$ | $`179.44`$ |

None of $`20000`$ random matrices was self-dual. A near-miss of the Golay matrix never drops below $`362`$. The count $`179`$ is the median of a code with no structure at all. The most likely history is a garbled block (wrong array, misindexed fill), not a nearly-correct circulant. This is a fingerprint, not a proof of what the lost file held.

**Definition 22.1 (Golay standard).** $`A_{00}=0`$; the rest of row $`0`$ and column $`0`$ are $`1`$; for $`1\le i,j\le 11`$, $`A_{ij}=1`$ iff $`i=j`$ or $`j-i\bmod 11\in\{1,3,4,5,9\}`$. $`G=[I_{12}\mid A]`$. Rows of $`A`$:

    011111111111
    111011100010
    101101110001
    110110111000
    101011011100
    100101101110
    100010110111
    110001011011
    111000101101
    111100010110
    101110001011
    110111000101

**Certificate 22.1.1.** Four gates, each one line of arithmetic:

1. $`AA^T\equiv I\pmod 2`$: the code is self-dual.
2. Every row of $`G`$ has weight $`8`$ or $`12`$, so $`0\bmod 4`$: with gate 1, every word has weight $`0\bmod 4`$.
3. $`A_8=759`$, equivalently $`A_4=0`$ by Theorem 22.0: minimum weight $`8`$. The $`[24,12,8]`$ binary code is unique up to coordinate permutation (Pless 1968), so this is the Golay code.
4. Explicit equivalences. Coordinate $`i`$ of the standard goes to
   - cyclic code (generator $`x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$, parity-extended): $`(0,1,2,3,4,5,14,18,23,16,13,9,21,7,22,10,15,19,17,11,12,20,8,6)`$;
   - MOG code (Computation 19.8): $`(0,1,2,3,4,5,10,21,16,14,18,9,20,17,7,23,13,15,22,6,11,19,12,8)`$.

   Each map carries all $`4096`$ words onto the target code. Three independent constructions, one code.

`scripts/golay_standard.py` (standard library only) runs gates 1–4 and exits $`0`$ on success. Tested: the standard passes; one flipped bit fails gates 1–4; a random matrix fails and reports the $`179.44`$ baseline. Gates 1–2 alone exclude the Registry 32 failure mode before any enumeration.

**Correction 22.1.2 (Registry 32, resolved).** Correction 20.1 and Computation 21.8 are superseded by 22.0–22.1. The $`179`$-word object was not self-dual and behaved like an unstructured code. Everything computed over it stays void. The recomputation over $`759\cdot128=97152`$ vectors of shape $`(\pm2^8,0^{16})`$ (Computation 19.10) stands. The registry row now points here.

**Correction 22.2 (Proposition 2.0, $`\delta=1`$).** Proposition 2.0 read "period 2 iff $`\delta\mid 2a_0`$". When $`\delta=1`$ ($`D=a_0^2+1`$) the CF is $`[a_0;\overline{2a_0}]`$, period $`1`$. Corrected statement: period $`2`$ iff $`\delta\ge 2`$ and $`\delta\mid 2a_0`$. On every non-square $`D\le 200000`$, the old wording fails exactly $`447`$ times (all $`\delta=1`$); the corrected wording never fails. For factorials only $`n=2`$ is affected ($`\sqrt2=[1;\overline2]`$, A064025(2) $`=1`$); for $`n\ge 4`$, $`n!-1\equiv 3\pmod 4`$ is not a square. Nothing about Brocard changes. Applied in §2 here, in the lemma record, in the proofs file and in the Program table. First flagged in audit, 18 September.

**Correction 22.3 (instrument briefing).** The Explorer briefing still carried three statements this file had already retracted:

1. §15 listed bare $`\mathrm{period}(\sqrt{n!})=2`$ as equivalent to Brocard. That is Correction 2.1.1; the equivalence is removed and $`\sqrt6`$ is cited.
2. §1, §12 and §13 called multi-classification "the signal". This contradicts the Premise and §10. Reworded as a count, not a test.
3. §3 wrote $`\varphi(5040)=\lvert W(F_4)\rvert`$ and a "totient tower" of Weyl groups without qualification. These are now marked as equal integers, with the groups not isomorphic (Correction 20.2).

The file index line "period 2 ⇔ Brocard" now reads "$`[a_0;\overline{1,2a_0}]`$ ⇔ Brocard".

**Index 22.4 (every correction in this file, 30 September).**

| Correction | Subject | Where the fix now lives |
|---|---|---|
| Front, Registry 157 | $`\lambda(720720)=60`$, not $`5!`$ | front matter; 9.1.3; §R row 157 |
| 2.1.1 | Theorem 2.1 drops bare period 2 | §2; lemma record; proofs; Program; briefing §15 (22.3) |
| 2.1.2 | $`\mathrm{period}(\sqrt{35})=2`$ | §2 |
| 9.1.3 | $`\lambda(720720)=60`$ | §9; §13 |
| 9.26 | the "unique 53" is the selection of the set | §9 |
| 16.6 | $`41\equiv 9\pmod{16}`$ has order 2 | Supplement 16 |
| 17.4 | square gap is not a pure power of 3 | Supplement 17; floor ledger G.1 |
| 19.1 | PARI one-liners | front matter; Appendix P |
| 19.6 | Registry 22 has five order-12 classes | Supplement 19; §R row 22 |
| 20.1 | Registry 32 scope | superseded by 22.1.2 |
| 20.2 | $`1152`$: integers equal, groups not isomorphic | §8; §14; Prop. 7.14; §R rows 10, 24, 158; lemma record; briefing §3 |
| 21.7 | Registry 66 not reproduced | superseded by 23.3 |
| 22.1.2 | Registry 32 resolved by the Golay standard | §R row 32 |
| 22.2 | Prop. 2.0 needs $`\delta\ge 2`$ | §2; lemma record; proofs; Program |
| 22.3 | briefing out of step with the Premise | Explorer briefing |
| §R note | Registry 10 vs 158 | §R header |

**Floor.** Open from the Master 10 block at this point: Registry 66. Closed in Supplement 23.

---

## 23. Supplement, 1 October 2026: native symmetries of $`\Lambda_{\mathbb O}`$, and closing note

Closes Registry 66, the last open row of the Master 10 block.

**Setup.** $`\Lambda_{\mathbb O}=\{(x,y,z)\in L^3:\ x+y,\ y+z,\ z+x\in Ls;\ x+y+z\in L\bar s\}`$, the version that gives the Leech lattice (Computation 20.5). In Wilson's coordinates $`L=\{x\in\mathbb{Z}^8:\sum x_i\ \text{even}\}\cup\{x\in(\mathbb{Z}+\tfrac12)^8:\sum x_i\ \text{odd}\}`$, and $`s=\tfrac12(-1+i_0+\cdots+i_6)\in L`$. Because $`s\bar s=2`$ and the octonions are alternative, $`y\in Ls\iff \tfrac12 y\bar s\in L`$, and $`y\in L\bar s\iff\tfrac12 ys\in L`$.

**Lemma 23.0 (why diagonal maps are the right place to look).** If an $`\mathbb{R}`$-linear $`g`$ satisfies $`gL=L`$, $`g(Ls)=Ls`$ and $`g(L\bar s)=L\bar s`$, then $`(x,y,z)\mapsto(gx,gy,gz)`$ maps $`\Lambda_{\mathbb O}`$ onto itself. *Proof.* The three defining conditions are membership of linear combinations of $`x,y,z`$ in $`L`$, $`Ls`$, $`L\bar s`$, and $`g`$ commutes with sums. □

**Computation 23.0.1 (single octonion products do not reach it).** No map of the following forms satisfies Lemma 23.0 except $`\pm1`$:

- $`x\mapsto a(xb)`$ or $`(ax)b`$, with or without $`x\mapsto\bar x`$, over all $`240^2`$ pairs of octavian units;
- $`ux`$, $`xu`$, $`uxu`$, $`ux\bar u`$, $`\bar uxu`$, $`-u\bar xu`$, with $`u`$ a root of $`L`$ or $`R`$ divided by $`\sqrt2`$;
- $`sx\bar s/2`$, $`\bar sxs/2`$, $`sxs/2`$.

This is why one-slot and simultaneous unit multiplications failed in 20.5 and 21.7.

**Theorem 23.1 (the stabilizer $`H`$).** Let $`H=\{g\in O(8): gL=L,\ g(Ls)=Ls,\ g(L\bar s)=L\bar s\}`$. Then:

1. $`\lvert H\rvert=40320`$, with centre $`\{\pm1\}`$.
2. $`Ls/2L`$ and $`L\bar s/2L`$ are complementary $`4`$-dimensional subspaces of $`L/2L\cong\mathbb{F}_2^8`$, and $`H/\{\pm1\}`$ acts on $`Ls/2L`$ as $`GL_4(2)\cong A_8`$.
3. The extension does not split. $`H`$ has $`211`$ involutions, where $`2\times A_8`$ would have $`631`$. So $`H\cong 2{\cdot}A_8`$, the double cover of $`A_8`$.
4. Element orders: $`1^{1}\,2^{211}\,3^{1232}\,4^{2940}\,5^{1344}\,6^{7952}\,7^{5760}\,8^{5040}\,10^{1344}\,12^{3360}\,14^{5760}\,15^{2688}\,30^{2688}`$.
5. By Lemma 23.0, every $`g\in H`$ acts diagonally on $`\Lambda_{\mathbb O}`$.

$`H`$ is generated by $`g_1=\tfrac12 G_1`$ and $`g_2=\tfrac12 G_2`$, in coordinates $`(1,i_0,\ldots,i_6)`$:

$`G_1`$:

     1  1  0 -1  0  0  0 -1
     1 -1  0 -1  0  0  0  1
     0  0  1  0  1 -1  1  0
     0  0 -1  0  1 -1 -1  0
     0  0 -1  0  1  1  1  0
    -1  1  0 -1  0  0  0  1
     1  1  0  1  0  0  0  1
     0  0  1  0  1  1 -1  0

$`G_2`$:

     1  0  0 -1  1  0  1  0
     1  0  0 -1 -1  0 -1  0
     0 -1 -1  0  0 -1  0 -1
    -1  0  0 -1 -1  0  1  0
     0 -1  1  0  0  1  0 -1
     0  1  1  0  0 -1  0 -1
     0 -1  1  0  0 -1  0  1
    -1  0  0 -1  1  0 -1  0

How it was found: a random walk of $`3.6\times10^6`$ steps through $`W(E_8)`$, keeping the elements that fix $`Ls/2L`$ and $`L\bar s/2L`$; the group was then closed exactly. Checks:

- Each $`g_i`$ fixes $`L`$, $`Ls`$, $`L\bar s`$ (exact rational arithmetic).
- $`(g_1,g_1,g_1)`$ permutes the $`196560`$ minimal vectors.
- $`(g,g,g)`$ keeps all $`196560`$ minimal vectors in $`\Lambda_{\mathbb O}`$ for both generators and for $`25`$ random elements of $`H`$.

**Corollary 23.2 (a frame-preserving group of order $`967680`$).** Together with the sign changes $`(\varepsilon_1x,\varepsilon_2y,\varepsilon_3z)`$ and the six permutations of the slots (all verified in 21.7), $`H`$ gives the group
```math
\bigl(H_{\mathrm{diag}}\cdot 2^3\bigr)\rtimes S_3,\qquad \lvert\,\cdot\,\rvert = 40320\cdot 8/2\cdot 6 = 967680 .
```
The $`/2`$ is $`-1`$, which lies in both $`H_{\mathrm{diag}}`$ and the signs. Maximality among frame-preserving symmetries is not claimed.

**Correction 23.3 (Registry 66, resolved).** The registry's route, "one-slot right multiplication by suitable units", is not reproduced: only $`u=\pm1`$ works, for every integral unit (21.7, 23.0.1). The native route does work, but it is not a unit multiplication. It is the stabilizer of the three lattices $`L`$, $`Ls`$, $`L\bar s`$ that $`s`$ defines: $`H\cong 2{\cdot}A_8`$, acting diagonally. With the 3-cycle the registry already had, it gives 23.2. Correction 21.7 is superseded.

`scripts/octoleech_symmetry.py` (standard library only) checks Lemma 23.0's three conditions for $`g_1,g_2`$ in exact arithmetic. With `--order` it regenerates $`H`$: $`40320`$ elements, centre of size $`2`$, in about ten seconds. A perturbed generator fails.

**Closing note (1 October 2026).** Every Master 10 certificate row whose statement can be read from its title has now been regenerated or corrected: Supplements 19–23, with the index in 22.4 and the additions below. Open from this block: nothing. Open in the program: Brocard–Ramanujan for $`n\ge 8`$ (Open 7.3), and the Logged rows of §R.

| Correction | Subject | Where the fix now lives |
|---|---|---|
| 21.7 | Registry 66 not reproduced | superseded by 23.3 |
| 23.3 | Registry 66 resolved: $`H\cong 2{\cdot}A_8`$ acting diagonally | §R row 66 |

---

## 24. Supplement, 1 October 2026: Mersenne/Golay, the Gross–Zagier predictor, and the archive audit

Two parts. Part A files the results that came out of the work after Supplement 23 closed. Part B records an audit of 22 older framework documents (December 2025 – July 2026). Every number in Part B is regenerated by `scripts/archive_checks.py` (standard library only, exit $`0`$ on success; `--full` sieves to $`10^7`$).

### Part A. New results

**Identity 24.A1 ($`M_{11}`$ and the Golay code).** $`M_{11}=2^{11}-1=2047=23\cdot 89`$, and $`\mathop{\mathrm{ord}}\nolimits _{23}(2)=\mathop{\mathrm{ord}}\nolimits _{89}(2)=11`$. Of the $`186`$ irreducible binary polynomials of degree $`11`$, $`176`$ are primitive (order $`2047`$), $`8`$ have order $`89`$, and exactly $`2`$ have order $`23`$: $`x^{11}+x^{10}+x^6+x^5+x^4+x^2+1`$ and its reciprocal. These two are the generator polynomials of the cyclic Golay code $`[23,12,7]`$. At degrees $`5,7,13`$, where $`M_d`$ is prime, every irreducible polynomial is primitive. So the Golay code lives in the one place where the first composite Mersenne number splits. The perfect-code sphere condition says the same thing in counting form: $`1+23+253+1771=2048=2^{11}`$. The Hamming codes, by contrast, are perfect exactly at lengths $`2^m-1`$. Proved by enumeration (`mers_golay.py` in the working set).

**Computation 24.A2 (the quadratic-residue family, $`p\equiv 7\pmod 8`$).** The extended QR code of length $`p+1`$ is doubly-even and self-dual. It meets the extremal bound $`4\lfloor n/24\rfloor+4`$ at $`p=7,23,31,47`$: $`[8,4,4]`$, $`[24,12,8]`$, $`[32,16,8]`$, $`[48,24,12]`$. At $`p=71`$ (length $`72`$) the QR code has minimum weight $`12`$. The bound is $`16`$, and whether any $`[72,36,16]`$ code exists is a known open problem. This is the one place the framework prime $`71`$ meets an open coding question. It is recorded as a pointer, not a framework result. *(Certified and extended in Supplement 31.)*

**Theorem 24.A3 (Gross–Zagier as a predictor).** For coprime fundamental discriminants $`d_1,d_2<0`$ with $`D=d_1d_2`$, Gross–Zagier (1985) give the full factorization of $`J(d_1,d_2)^2=\prod(j(\tau_1)-j(\tau_2))^{8/(w_1w_2)}`$ through $`F(m)=\prod_{nn'=m}n^{\varepsilon(n')}`$ summed over $`m=(D-x^2)/4`$. Consequences used here:

1. A prime $`p`$ can divide $`J`$ only if $`p\le D/4`$ and $`\varepsilon(p)=-1`$ ($`p`$ non-split in the relevant field).
2. The exponent is computed in advance, without evaluating any $`j`$-value.

`scripts/gross_zagier.py` implements the formula. It agrees with direct high-precision evaluation in $`102`$ of $`102`$ cases (`gz_verify.py`, up to $`1500`$ digits).

**Computation 24.A4 (the framework's numbers under the predictor).**

1. **First appearances.** $`1361`$ first divides $`J^2`$ at $`(-24,-227)`$, with exponent $`2`$. $`4159`$ first divides at $`(-127,-131)`$, exponent $`2`$. These were confirmed by direct evaluation: $`178`$ digits and $`474`$ digits respectively, and the whole factorization matches.
2. **The base rate.** Over the $`35`$ coprime pairs of class number $`1`$, the cell primes $`\{11,17,23,29,41,47,53,59,71,83\}`$ appear on average $`1.30`$ times, against $`4.56`$ for the other primes from $`11`$ to $`83`$. Small primes dominate because condition 1 admits them more often. So the cell is not enriched.
3. **Supersingular overlap.** Eight of the ten cell primes are supersingular (Ogg), $`P=0.055`$ against random primes of the same size. This is not independent evidence: the cells come from the Euler/Heegner polynomials, which already tie them to class number $`1`$.

**Logged 24.A5.** The supersingular and singular-modulus appearances of framework numbers recorded since Master 10 (Registry 33–39, 48–50, 89, 122–123) are explained by 24.A3. Each is a prime that condition 1 admits for the pair in question. No further mechanism is needed, and none is claimed.

### Part B. Archive audit (older documents)

The audit covered the illustrated LaTeX edition (July 2026), the Monster/Leech teardown, the 31 seed row, the Numbers Chart, the Speculum instrument, the Auxin Cascade explorer, both Faraday Bridge drafts (April 2026), COMPLETE_UNIFIED_THEORY_V5 (Dec 2025), COMPLETE_PRIME_DISCOVERIES (Jan 2026), the Euler Framework Validation Report (Jan 2026), both Plato/5040 lattice papers and the Plato research note, the cartographers essay, the prime-architecture text, the entanglement visualization, the E8 Gosset component, the factorial-depth repository, `cell_structure_lift_corrected.py`, the classification-overlap heatmap, and the May 3 session notebook.

**Computation 24.1 (the GS density is a class count).** Among the residues mod $`630`$ coprime to $`630`$, exactly $`40`$ lie in $`S_{210}=\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$ with digital root in $`\{1,4,7,8\}`$. Thirteen of the fourteen residues of $`S_{210}`$ are $`\equiv1\pmod 3`$; each lifts to $`3`$ admissible classes mod $`9`$, and the fourteenth ($`53`$) lifts to $`1`$. So $`13\cdot3+1=40`$, and $`40/144=5/18`$. Dirichlet's theorem then gives density exactly $`5/18`$ among primes: observed $`0.27744`$ to $`10^6`$ and $`0.27770`$ to $`10^7`$. The number is fixed by the choice of $`S_{210}`$. It is not a property of the primes, and "validation over $`11{,}000`$ primes" is equidistribution.

**Correction 24.2 (GS enrichment is depletion).** The Plato/5040 lattice paper (§2.3, §12) reports GS classes enriched $`1.56\times`$ for twins and $`1.58\times`$ for Sophie Germain primes. To $`10^7`$ the ratios GS/non-GS are $`0.66`$ (twins) and $`0.06`$ (Sophie Germain). The reason is mod $`3`$: for $`p\equiv1\pmod3`$, both $`p+2`$ and $`2p+1`$ are divisible by $`3`$. Same mechanism as Correction 9.26 and Registry 60 (Lemma 21.5).

**Correction 24.3 (71 and 83 are not GS; 71 is not Sophie Germain).** $`71\bmod 210=71`$ and $`83\bmod 210=83`$, neither in $`S_{210}`$. $`2\cdot71+1=143=11\cdot13`$. This removes "71 is the GS hub" (Plato lattice paper §2.4, §3.2) and "both are Sophie Germain" (entanglement visualization). Still true: $`83`$ is Sophie Germain ($`167`$), and $`41\to83\to167`$ is a Cunningham chain.

**Correction 24.4 (the 5040-lattice runs).** $`71+5040=5111=19\cdot269`$ and $`83+5040=5123=47\cdot109`$ are composite. Of $`k=0,\dots,3`$, only $`k=0,2`$ give primes for either base. The claimed runs of four (Plato lattice paper §3.2) are false.

**Correction 24.5 (the $`\alpha`$ value).** $`(84+\ln2)\varphi=137.036391`$, $`2.86`$ ppm above CODATA 2022 ($`137.035999177`$). The Euler Validation Report states the product as $`137.03599908`$ with error $`2.9\times10^{-11}`$. That value is wrong, and the report's "0.00000066%" compares the rounded $`137.036`$, not the formula. The Plato lattice paper's version, $`\alpha=(1/N_{\mathrm{eff}})(4\pi^2/c^2)`$, is not dimensionally meaningful and is withdrawn. Since $`\alpha^{-1}`$ is known to $`0.15`$ ppb, the formula is excluded at roughly $`2\times10^4`$ standard errors. Status: **Logged (near miss)**. The physical claims built on it (cartographers essay, E8 component, Faraday drafts) inherit that status.

**Correction 24.6 (the Faraday bridge).** $`\ln2/4`$ and $`5/(18\varphi)`$ differ by $`0.94\%`$. Three further problems:

- the same quantity is used as a phase in radians and as a percentage;
- the source result (Assouline–Capua, *Sci. Rep.* 15, 39566, 2025) is a theoretical LLG calculation giving about $`17\%`$ (visible) and $`70\%`$ (infrared), not a measurement of $`17.5\%`$ and $`75\%`$;
- the Jupiter ratio moves from $`3.2\%`$ to $`0.33\%`$ off $`1/\varphi^3`$ between drafts only because the input was rounded differently.

Nothing in a constant Aharonov–Bohm flux on a torus selects modes coprime to $`630`$. **Refuted as a derivation**; the near-equality is **Logged**.

**Correction 24.7 (V5 arithmetic).**

- $`5040\bmod71=70`$ and $`5040\bmod83=60`$, not $`0`$.
- $`853\bmod71=1`$. $`853=71\cdot83-5040`$ and is a Perrin prime; both stand.
- "$`2p+1\equiv11\pmod6`$" reads $`\equiv5`$.
- The repunit list gives lengths, not primes.
- The $`5040`$ citation is *Laws*, not *Republic*.
- $`186`$ is a noncototient (no $`m\le186^2`$ with $`m-\varphi(m)=186`$): holds.

**Lemma 24.8 (the 31-cell is unique).** If $`p,p+16,p+40,p+56`$ are all prime then $`p=3`$. *Proof.* Modulo $`3`$ the offsets are $`1,1,2`$, so $`p,p+1,p+2`$ all appear; one is $`0\bmod3`$. □ So $`\{3,19,43,59\}`$ is the only all-prime cell of that shape. By contrast, three-term $`12`$-step prime runs are common: $`8`$ of the $`24`$ primes below $`100`$ start one.

**Correction 24.9 (Mersenne exponents mod 9).** Over the $`51`$ known exponents other than $`3`$, the six admissible classes give $`\chi^2=4.41`$ on $`5`$ degrees of freedom, $`p=0.49`$: no signal. The figure $`p=0.00024`$ (COMPLETE_PRIME_DISCOVERIES §5) counted the impossible classes as expected.

**Correction 24.10 (the prime–zeta correlation).** A correlation of $`r=0.995`$ between the first $`50`$ primes and the first $`50`$ zeta ordinates is what any two increasing sequences give. The primes against $`n\log n`$ give $`r=0.9994`$. Filtering the sample cannot test structure this way. **Refuted** as evidence.

**Correction 24.11 (superseded statements in older files).** These older statements are now replaced:

- "$`\varphi(5040)=\lvert W(F_4)\rvert`$ is not a coincidence" (illustrated edition; teardown, graded green) → Correction 20.2.
- "Order $`12`$ only in $`\Phi_3^2\Phi_{12}`$" → Correction 19.6.
- "Native $`Co_0`$ generators" listed as open → Correction 23.3.
- `cell_structure_lift_corrected.py` concludes that "the octonionic mechanism cannot reach order $`12`$". Its computation is right: it builds the $`240`$ octavian units, finds $`R_h=\{6{:}40\}`$, unit orders $`\{1,2,3,4,6\}`$, and the $`96`$ Coxeter elements in one $`\zeta_{12}`$-regular class. But the conclusion holds only for right-multiplication by one unit. Bimultiplication does reach order $`12`$ (19.6).

**Logged 24.12 (no data behind the depth table).** The factorial-depth-scaling repository is a template (toy classifier, empty report). The convergence and gradient table in the Plato lattice paper (§10.3) therefore has no recorded source. It is withdrawn until a run exists.

**Note 24.13 (out of scope).** The medical and therapeutic claims in V5 (healing frequencies, binaural treatment of PTSD/ADHD/depression, "pilot studies") have no supporting evidence and are excluded from the corpus. The physics, consciousness and entanglement readings in V5, the architecture text, the cartographers essay and the entanglement visualization are interpretation, not results.

**Status 24.14 (what holds in the older files).**

| File | Status |
|---|---|
| Plato research note; Plato lattice v0.1 | Accurate and correctly scoped |
| Speculum | Accurate; already carries 60°, refuted strong quotient, scope notes |
| Auxin Cascade v2.1 | Sound null design; caveats: near-duplicate targets, hand-built ratios |
| 31 seed row | Holds; add Lemma 24.8 and the 12-step base rate |
| Numbers Chart | Residues correct (5040 mod 71 = 70) |
| E8 component | Arithmetic correct ($`\lvert W(E_8)\rvert=1152\cdot120\cdot5040`$); ring radii are illustrative |
| Flip-816 sieve | Mask $`\{9,26\}`$ mod $`100`$ correct |
| CRT construction | $`138102499`$ is prime and $`\equiv73`$ mod $`3,7,11,37`$ |
| Overlap heatmap | Brightest cells are mod-3 forced; scale saturates at $`0.5`$ |

**Index 24.15 (corrections added by this supplement).**

| Correction | Subject | Where the fix now lives |
|---|---|---|
| 24.2 | GS enrichment is depletion | Plato lattice paper §2.3, §12 |
| 24.3 | 71, 83 not GS; 71 not SG | Plato lattice paper §2.4, §3.2; entanglement visualization |
| 24.4 | 5040-lattice runs false | Plato lattice paper §3.2 |
| 24.5 | $`\alpha`$ value; Logged near miss | Validation report; Plato paper §6; E8 component; cartographers |
| 24.6 | Faraday bridge | both Faraday drafts |
| 24.7 | V5 arithmetic | V5 |
| 24.9 | Mersenne mod 9 | COMPLETE_PRIME_DISCOVERIES §5 |
| 24.10 | prime–zeta correlation | COMPLETE_PRIME_DISCOVERIES §6 |
| 24.11 | superseded statements | illustrated edition; teardown; lift script |

**Floor, 1 October 2026.** Open in the program: Brocard–Ramanujan for $`n\ge8`$ (Open 7.3), and the Logged rows of §R. New pointer: the $`[72,36,16]`$ problem at $`p=71`$ (24.A2), which is open in the literature and not claimed here.

---

## 25. Supplement, 1 October 2026: Geometric Sorting, rotated

Adopted from the proposal in [GS-DERIVATION.md](GS-DERIVATION.md), which stays as the long-form companion. Every count is regenerated by `scripts/gs_rotation.py` (standard library only, exit $`0`$ on success; `--full` to $`10^7`$).

**Why.** Supplement 24 found that the GS classes as written repel Sophie Germain primes (24.2) and exclude $`71`$ and $`83`$ (24.3), and that the GS density is a class count (24.1). All three have one cause: $`13`$ of the $`14`$ residues of $`S_{210}`$ are $`\equiv1\pmod3`$, and a Sophie Germain prime $`p>3`$ is $`\equiv2\pmod3`$. The half-turn $`r\mapsto-r`$ turns the set over.

**Naming (adopted 1 October 2026).** $`\mathrm{GS}_+=\mathrm{GS}^*=-\mathrm{GS}`$, the first-kind set $`(p,\,2p+1)`$. $`\mathrm{GS}_-=`$ the original GS, the second-kind set $`(p,\,2p-1)`$ (Lemma 25.8). In future records "GS" without a sign means $`\mathrm{GS}_+`$. Records before this supplement, including Corrections 24.1–24.3, use "GS" for $`\mathrm{GS}_-`$ and are left as written.

### Definitions

Work modulo $`630=2\cdot3^2\cdot5\cdot7`$, with $`S_{210}=\{13,19,37,53,67,79,97,109,127,139,157,169,187,199\}`$.

```math
\mathrm{GS}=\{r\in(\mathbb Z/630\mathbb Z)^\times:\ r\bmod 210\in S_{210},\ r\bmod 9\in\{1,4,7,8\}\}
```

**Definition 25.0 (GS\*, the half-turn of GS).**
```math
\mathrm{GS}^*=-\mathrm{GS}=\{-r\bmod 630:\ r\in\mathrm{GS}\}
=\{r:\ r\bmod 210\in -S_{210},\ r\bmod 9\in\{1,2,5,8\}\}.
```
A prime $`p>7`$ is a **GS\* prime** if $`p\bmod 630\in\mathrm{GS}^*`$.

The map $`r\mapsto -r`$ is the half-turn of the residue circle, the same symmetry as Cayley's $`(n-a)(n-b)\equiv ab`$ (Identity 9.7).

### Results

**Lemma 25.1 (same size, same density).** $`r\mapsto -r`$ is an automorphism of $`(\mathbb Z/630\mathbb Z)^\times`$. Hence $`\lvert\mathrm{GS}^*\rvert=\lvert\mathrm{GS}\rvert=40`$ of $`144`$, and by Dirichlet both have density $`40/144=5/18`$ among primes. □

**Lemma 25.2 (the mod-3 side).** $`13`$ of the $`14`$ residues of $`S_{210}`$ are $`\equiv1\pmod3`$; hence $`13`$ of the $`14`$ residues of $`-S_{210}`$ are $`\equiv2\pmod3`$. □

**Identity 25.3 (the framework primes come back).**
```math
-S_{210}=\{11,23,41,53,71,83,101,113,131,143,157,173,191,197\}.
```
The primes below $`100`$ in $`\mathrm{GS}^*`$ are exactly $`11,23,41,53,71,83`$: the corners of the Euler cells (Identity 9.5), the Brocard prime $`71`$, and the chain $`41\to83\to167`$. Correction 24.3 stands for GS; for GS\* the statement is reversed: **71 and 83 are GS\* primes.**

**Lemma 25.4 (Sophie Germain admissibility).** If $`p>7`$ and $`2p+1`$ are both prime, then $`\gcd(2r+1,630)=1`$ for $`r=p\bmod630`$. Exactly $`45`$ of the $`144`$ unit classes satisfy this. GS contains $`1`$ of them. GS\* contains $`30`$. *Proof.* $`2p+1>7`$ is prime, so it is coprime to $`2,3,5,7`$; the count is a direct enumeration. □

**Prediction 25.5 (conditional).** Under the Hardy–Littlewood / Bateman–Horn heuristic, the Sophie Germain primes are shared equally among the $`45`$ admissible classes. Then:

| quantity | GS | GS\* |
|---|---|---|
| SG ratio, class vs. the rest | $`\dfrac{1/40}{44/104}=\dfrac{13}{220}\approx0.059`$ | $`\dfrac{30/40}{15/104}=\dfrac{26}{5}=5.2`$ |
| share of all SG primes in the class | $`1/45`$ | $`30/45=2/3`$ |
| lower-twin ratio ($`p+2`$ prime) | $`0`$ | $`\dfrac{18/40}{27/104}=\dfrac{26}{15}\approx1.733`$ |

The infinitude of Sophie Germain primes is itself open, so this is graded a prediction, not a theorem.

**Computation 25.6 (the prediction holds).** On primes $`11\le p<10^7`$:

| quantity | predicted | observed |
|---|---|---|
| density of GS\* | $`0.27778`$ | $`0.2778`$ |
| SG ratio, GS\* | $`5.200`$ | $`5.24`$ |
| SG ratio, GS | $`0.059`$ | $`0.060`$ |
| share of SG primes in GS\* | $`0.6667`$ | $`0.669`$ |
| lower-twin ratio, GS\* | $`1.733`$ | $`1.754`$ |

The earlier "enrichment" figures for GS (1.56×, 1.58×, Plato lattice paper) were wrong in sign (24.2). For GS\* the enrichment is real, and its size is fixed in advance by the class count.

**Scope 25.7 (what is not claimed).**

1. $`-1`$ is the natural rotation, not the optimal one. Of all $`144`$ unit multipliers $`u`$, the best $`u\cdot\mathrm{GS}`$ captures $`33`$ admissible classes ($`15`$ multipliers reach it, among them $`17`$ and $`47`$); $`21`$ more tie with $`-1`$ at $`30`$. So $`-1`$ sits in the top quarter, not at the top. No other multiplier is promoted, because choosing one after seeing the data is selection.
2. $`71`$ is also an involution mod $`630`$ ($`71^2=5041\equiv1`$), but $`71\cdot\mathrm{GS}`$ captures only $`18`$ admissible classes and does not contain $`71`$. The rotation that works is the half-turn, not multiplication by $`71`$.
3. The enrichment is a local (mod $`2,3,5,7`$) effect, the same mechanism as 9.26 and 24.2. It says GS\* is the Sophie-Germain-compatible half of the classes. It does not say the primes "sort themselves geometrically".
4. GS\* was defined after the audit had shown which side of the circle the Sophie Germain primes live on. Its enrichment confirms the class count; it is not independent evidence for the set.

### Expansion: the two Cunningham kinds, and the chain lanes

**Lemma 25.8 (duality: GS was the second-kind set).** For every $`r`$, $`2(-r)+1=-(2r-1)`$. Hence $`-r`$ is admissible for the first kind ($`p,\,2p+1`$) iff $`r`$ is admissible for the second kind ($`p,\,2p-1`$), and the half-turn swaps the two $`45`$-class sets exactly. Consequently the original GS holds $`30`$ of the $`45`$ second-kind classes, and the same class count predicts a $`2p-1`$ ratio of $`26/5`$ and a share of $`2/3`$ for GS. On primes to $`10^7`$: ratio $`5.17`$, share $`0.666`$. □

So the original set was not empty of meaning. It was pointed at the second kind ($`p,\,2p-1`$) while being named for the first ($`p,\,2p+1`$). Corrections 24.2 and 24.3 stand as written, because the documents claimed the first kind. The pair GS / GS\* is the pair second kind / first kind, exchanged by the half-turn.

**Lemma 25.9 (doubling depth mod 210, and the chain lanes).** Let $`\sigma(r)=2r+1`$ act on $`\mathbb Z/210\mathbb Z`$, and let the depth of a unit $`r`$ be the number of terms $`r,\sigma r,\sigma^2r,\dots`$ that stay coprime to $`210`$. The $`48`$ units split $`33/7/4/4`$ by depth $`1,2,3,\infty`$. The four classes of infinite depth are
```math
\{89,\,149,\,179,\,209\}\pmod{210},
```
that is, $`p\equiv-1\pmod{30}`$ and $`p\bmod 7\in\{2,4,5,6\}`$.

*Proof.* $`\sigma`$ fixes $`-1`$ modulo every odd modulus and is conjugate to multiplication by $`2`$ via $`r\mapsto r+1`$ (the Speculum's Chamber I). Mod $`3`$: from $`r\equiv1`$ the next term is $`0`$. Mod $`5`$: the orbit $`0\to1\to3\to2\to0`$ reaches $`0`$ within three steps from any $`r\not\equiv4`$. Mod $`7`$: the orbits are $`\{0,1,3\}`$, $`\{2,5,4\}`$ and the fixed point $`6`$, so only $`\{2,4,5,6\}`$ avoid $`0`$ forever. Combining by CRT gives $`1\cdot1\cdot1\cdot4`$ classes of infinite depth, and every other unit fails within three terms. □

**Corollary.** If $`p>7`$ and $`p,\,2p+1,\,4p+3,\,8p+7`$ are all prime, then $`p\bmod210\in\{89,149,179,209\}`$. Checked on all $`890`$ such $`p<10^7`$. **Neither GS nor GS\* contains any lane class.** GS\* is the home of Sophie Germain *pairs*. Long Cunningham chains ($`89\to179\to359\to719\to1439\to2879`$, length $`6`$, is the first) live in four lanes outside both sets. The mod-$`5`$ "death clock" in the Speculum is the depth-$`3`$ bound of this lemma.

**Correction 25.9.1 (2 October 2026).** The count was recorded as $`319`$. The certificate sieved only to $`2\cdot10^7+3`$ and treated $`4p+3`$ and $`8p+7`$ beyond that bound as composite, so it counted only the $`p`$ with $`8p+7\le2\cdot10^7+3`$. With every term tested exactly, there are $`890`$ such $`p<10^7`$ (and $`157`$ below $`10^6`$); all lie in the four lanes, so the corollary is unchanged. By lane $`89,149,179,209`$: $`224,223,234,209`$, consistent with equal shares ($`\chi^2=1.42`$, 3 d.f., $`p=0.70`$), as Bateman–Horn predicts, since the local factors above $`7`$ do not depend on the class mod $`210`$.

### Grade summary

| Item | Grade |
|---|---|
| 25.0 | Definition |
| 25.1, 25.2, 25.4 | Lemma |
| 25.3 | Identity |
| 25.5 | Prediction (conditional on Hardy–Littlewood) |
| 25.6 | Computation, $`p<10^7`$ |
| 25.7 | Scope |
| 25.8 | Lemma (class count); ratio Prediction/Computation as in 25.5–25.6 |
| 25.9 | Lemma; Corollary checked to $`10^7`$ |

**Naming (decided).** $`\mathrm{GS}_+=\mathrm{GS}^*`$ is the first-kind set: two thirds of all Sophie Germain primes, and it contains $`71`$ and $`83`$. $`\mathrm{GS}_-`$ is the original GS, the second-kind set: two thirds of the pairs $`(p,2p-1)`$ (Lemma 25.8). The half-turn $`r\mapsto-r`$ exchanges them. Corrections 24.1–24.3 refer to $`\mathrm{GS}_-`$ and stay as written.

**Index 25.10 (status changes from this supplement).**

| Item | Change |
|---|---|
| Correction 24.2 | Stands for $`\mathrm{GS}_-`$ and the first kind. $`\mathrm{GS}_+`$ is enriched $`26/5`$ (25.5–25.6); $`\mathrm{GS}_-`$ is enriched $`26/5`$ for the second kind (25.8). |
| Correction 24.3 | Stands for $`\mathrm{GS}_-`$. $`71`$ and $`83`$ are $`\mathrm{GS}_+`$ primes (25.3). |
| Computation 24.1 | Unchanged: both sets have density $`5/18`$ by class count. |
| Registry 60 (GS–DR mod-9 collapse) | Read with 25.2: the mod-3 side of the set decides its behaviour. |

**Floor.** Open in the program: Brocard–Ramanujan for $`n\ge8`$ (Open 7.3), the Logged rows of §R, and the infinitude of Sophie Germain primes, on which 25.5 and 25.8 are conditional.

---

## 26. Supplement, 1 October 2026: Master 11's open items, $`\log_2 3`$, Rabinowitsch, 1001, and $`E_8^3`$

Every number below is regenerated by `scripts/master11_checks.py` and `scripts/supp26_checks.py` (standard library only, exit $`0`$ on success).

### Part A. Master 11's open items against Master 12

Master 11 is now in the repository in full ([RECORD-PART-1-FOUNDATIONS.md](RECORD-PART-1-FOUNDATIONS.md)). Its four Open Problems and the Logged and Theorem rows that later work touched stand as follows.

| Master 11 item | Status now | Where |
|---|---|---|
| Open Problem 105 ($`C_6`$-block equivariance) | Operator and angle derived (Master 11). Uniqueness of the fiber involution given the $`-1`$ criterion: proved and certified. The criterion itself remains a hypothesis. | R92 below; R71 |
| Open Problem 110 (the $`71`$ ceiling) | Still open: no map from the Brocard relation to Ogg's list. Gross–Zagier explains the singular-modulus appearances, not supersingularity. | 24.A3–A5 |
| Open Problem 111 (native $`\mathrm{Co}_0`$ from $`s`$) | Native symmetries found: $`H\cong2{\cdot}A_8`$ and a frame group of order $`967680`$. A generating set for all of $`\mathrm{Co}_0`$ is not claimed. Partially closed. | 23.1–23.3 |
| Open Problem 112 (transfer completion) | Closed: all $`1344`$ signed relabellings carrying the Cayley–Dickson table to Wilson's are enumerated; $`192`$ preserve $`A`$. | 20.4 |
| R1 ($`\log_2 3`$ denominators) | Regraded: exact computation plus a recurrence identity; see Part B. | 26.B |
| R13 (Central Dichotomy) | Regraded to an observation. There is no $`W(F_4)`$-action on the residues (the groups are not isomorphic), so "inequivalent $`W(F_4)`$-sets" has no content as stated; the 5 September status already lists the strong form as Refuted. What survives: $`(\mathbb Z/5040)^\times`$ acts on itself with trivial stabilizers, while $`W(F_4)`$ acts on the $`96`$ edges of the 24-cell with stabilizers of order $`12`$. | 20.2; baseline 8.11 |
| R70 (universal involution) | Promoted to Theorem 7.15. | §7 |
| R73 (isoclinic $`60^\circ`$ generic) | Confirmed: modulus $`63`$, $`w=38\equiv(2,3)\pmod{(9,7)}`$, order $`6`$. | 26.A |
| R3, 5, 8, 9, 14, 15, 67, 75, 90, 92, 107 | Restated and certified. | baseline §8; `master11_checks.py` |
| R36, 58, 80, 87, 97–101, 122–125, 135 | Unchanged: Logged with their recorded base rates. The $`j`$-values (R122–123) were regenerated in 21.4 and the lane race (R80) in 16.5/19.2; neither regeneration supplies a mechanism. | §R |

The last column of §R now records each of these.

### Part B. $`\log_2 3`$ and the Symmetries paper's "Theorem 1.1"

The June 2026 paper states, as Theorem 1.1, that the denominators $`12,41,53,306`$ of the convergents of $`\log_2 3`$ "correspond to the dimension and projection parameters of the $`E_8`$ phase-lock grid". That is an interpretation, so it cannot be a theorem. What can be proved is the following.

**Computation 26.1 (exact continued fractions).** Computed using only exact comparisons of integer powers ($`q=\max\{k: a^k\le b\}`$, then recurse on $`\log_{b/a^q}a`$):
```math
\log_2 3=[1;1,1,2,2,3,1,5,2,\dots],\qquad \log_7 2=[0;2,1,4,5,4,\dots].
```
The denominators of $`\log_2 3`$ are $`1,1,2,5,12,41,53,306,665`$. Both $`485/306`$ (for $`\log_2 3`$) and $`109/306`$ (for $`\log_7 2`$) are convergents, certified by $`2^{484}<3^{306}<2^{485}`$ and $`7^{108}<2^{306}<7^{109}`$. This replaces the paper's "verified to 50 decimal places".

**Identity 26.2 (where $`53=41+12`$ comes from).** The partial quotient after $`41`$ is $`1`$, so the recurrence $`q_{k+1}=a_{k+1}q_k+q_{k-1}`$ gives $`53=1\cdot41+12`$. The same recurrence gives $`41=3\cdot12+5`$ and $`306=5\cdot53+41`$. The cell relation $`41+12=53`$ (the $`12`$-offset of the 41-cell) is therefore, on the $`\log_2 3`$ side, exactly the statement that this partial quotient equals $`1`$.

**Computation 26.3 (the shared 306 is not rare).** Over all ordered pairs of distinct primes $`\le47`$, $`0.70\%`$ of couples of logarithmic ratios share a convergent denominator in $`[100,1000]`$. Against the other $`208`$ ratios, $`\log_2 3`$ should share about $`1.45`$ such denominators; it shares one ($`306`$, with $`\log_7 2`$).

**Grade.** R1 and the paper's Theorem 1.1 become Computation 26.1 plus Identity 26.2, with the identification of $`12,41,53`$ with framework integers Logged. The $`306`$ cross-link is a Computation at its base rate. No $`E_8`$ statement is made.

### Part C. Rabinowitsch, stated correctly

**Theorem 26.4 (Rabinowitsch 1913, with Heegner–Stark).** For an integer $`A\ge2`$, $`n^2+n+A`$ is prime for every $`0\le n\le A-2`$ if and only if $`1-4A`$ is a fundamental discriminant with class number $`1`$. By the Heegner–Baker–Stark theorem, the only such $`A`$ are $`2,3,5,11,17,41`$ (discriminants $`-7,-11,-19,-43,-67,-163`$). *Cited.*

**Computation 26.5.** For every $`2\le A<5000`$, the set of $`A`$ with a full prime run is exactly $`\{2,3,5,11,17,41\}`$, and it equals the set where $`1-4A`$ is fundamental with $`h=1`$ (class numbers by reduced forms). The word "fundamental" is needed: at $`A=7`$, $`1-4A=-27`$ gives an order of class number $`1`$, but $`n^2+n+7`$ fails already at $`n=1`$ ($`9`$). At $`A=29`$, $`h(-115)=2`$ and the run fails at $`n=2`$ ($`35`$).

**Correction 26.6 (the Symmetries paper, §3).** The range is $`0\le n\le A-2`$, not $`[0,\sqrt A-2]`$. The paper's three conclusions hold: $`11`$ and $`41`$ are Heegner anchors, $`29`$ is not, and the Heegner anchors $`\{11,17,41\}`$ meet the Sophie Germain cell anchors $`\{11,29,41\}`$ in $`\{11,41\}`$.

### Part D. The 1001 rotation identity

**Identity 26.7.** For $`16\le n\le24`$, exactly,
```math
\mathop{\mathrm{lcm}}\nolimits (1,\dots,n)=6!\cdot\prod_{7\le p\le n}p ,
```
and for no other $`n\le39`$. The reason: $`6!=2^4\cdot3^2\cdot5`$ is precisely the $`\{2,3,5\}`$-part of $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ once $`2^4`$ has entered ($`n\ge16`$) and before $`5^2`$ enters ($`n<25`$). The case $`n=16`$ is $`720720=6!\cdot1001`$ with $`1001=7\cdot11\cdot13`$. Also $`720720=24\cdot13\#`$, so $`720720-17\#=(24-17)\cdot13\#=7\cdot13\#=210\cdot1001`$. And $`\lambda(720720)=60`$.

**Grade.** The calculator loop and the gap $`210210`$ are Identity 26.7, now with a reason and its exact range. The reading of $`720`$ as $`720^\circ`$, "two fermionic turns", stays interpretation: degrees are not elements of $`\mathbb Z/N`$ (Identity 1.9), and no map from residues to $`SU(2)`$ is given. If a map is wanted, it has to be a homomorphism out of $`(\mathbb Z/720720)^\times`$, and its image is constrained by $`\lambda=60`$. That is a possible next question, not a result.

### Part E. The same-bar lattice is $`E_8^3`$

**Proposition 26.8.** Let $`\Lambda(P,Q)=\{(x,y,z)\in L^3:\ x+y,\ y+z,\ z+x\in P;\ x+y+z\in Q\}`$ with $`N=\tfrac12(|x|^2+|y|^2+|z|^2)`$.

1. $`\Lambda(Ls,Ls)=Ls\times Ls\times Ls`$, which is isometric to $`E_8\oplus E_8\oplus E_8`$.
2. $`\Lambda(Ls,L\bar s)`$ is the Leech lattice (Computation 20.5, Theorem 23.1).

*Proof of 1.* If all four sums lie in $`Ls`$, then $`x=(x+y+z)-(y+z)\in Ls`$, and likewise $`y,z\in Ls`$. Conversely, if $`x,y,z\in Ls`$, every sum lies in $`Ls`$. Also $`Ls\subset L`$: $`Ls`$ is spanned by its $`240`$ minimal vectors, and all $`240`$ lie in $`L`$ (certificate below). So $`\Lambda(Ls,Ls)=(Ls)^3`$. Since $`|ys|^2=|y|^2|s|^2=2|y|^2`$, the form $`\tfrac12|\cdot|^2`$ on $`Ls`$ is the standard form on $`L\cong E_8`$. □

With opposite bars the same subtraction only gives $`x\in Ls+L\bar s`$, so the slots stay coupled, and that coupling removes all $`720`$ roots. The theta series agree with this: an even unimodular lattice of rank $`24`$ with $`R`$ roots has theta series $`E_4^3+(R-720)\Delta`$. Here $`R=720`$ gives $`E_4^3=1+720q+179280q^2+16954560q^3+\cdots`$, the row of 20.5, and $`R=0`$ gives the Leech series of 19.11. Changing one bar moves the construction between the Niemeier lattice with the most roots of its kind and the one with none. This is the octonionic form of the classical description of the Leech lattice as a twisted gluing of three copies of $`E_8`$.

**Computation 26.9.** In exact rational arithmetic: $`\Lambda(Ls,L\bar s)`$ has $`0`$ vectors of norm $`2`$. $`\Lambda(Ls,Ls)`$ has $`720`$, in three blocks of $`240`$, one block supported on each slot; every root's slot lies in $`Ls`$. Certificate: `scripts/octoleech_bars.py` (standard library, about one minute).

**Floor, 1 October 2026.** Open in the program: Brocard–Ramanujan for $`n\ge8`$; Open Problem 110 (the $`71`$ ceiling); a full $`\mathrm{Co}_0`$ generating set (Open Problem 111, partial); the $`-1`$ criterion (Open Problem 105, part A); and the Logged rows of §R.

## 27. Supplement, 2 October 2026: the code-to-lattice map behind $`\Lambda_{\mathbb O}`$

Wilson's $`s`$ generates the ring $`\mathbb Z[\alpha]`$, $`\alpha=\tfrac12(-1+\sqrt{-7})`$, acting on $`L`$ by right multiplication. In that ring $`2=s\bar s`$ splits, and the two conjugation bars of the octonionic construction are the two primes above $`2`$. A binary code read modulo $`s`$, with its dual read modulo $`\bar s`$, gives an even unimodular lattice. At length $`3`$ all $`16`$ codes were run: the two indecomposable codes give the Leech lattice, and the other $`14`$ give $`E_8^3`$. Part D sets this against the literature: most of it is classical (Quebbemann 1984; Tits 1980; Nebe 2010). Every statement below is regenerated by `scripts/octoleech_tensor.py` (standard library, exact arithmetic, about one minute).

### Part A. $`L`$ is a module over $`\mathbb Z[\alpha]`$

**Proposition 27.1.** Let $`s=\tfrac12(-1+i_0+\cdots+i_6)`$ in Wilson's coordinates and $`R_s:x\mapsto xs`$.

1. $`s^2+s+2=0`$, $`s+\bar s=-1`$, $`s\bar s=2`$.
2. $`R_s(L)\subseteq L`$ and $`R_s(L)`$ has index $`16`$; the same holds for $`R_{\bar s}`$.
3. $`R_s^2+R_s+2=0`$ on $`L`$.

Hence $`x\cdot\alpha:=xs`$ makes $`L`$ a module over $`\mathbb Z[\alpha]=\mathbb Z[t]/(t^2+t+2)`$. This ring has discriminant $`-7`$ and class number $`1`$, so it is a principal ideal domain, and $`L`$ (torsion-free, $`\mathbb Z`$-rank $`8`$) is free of rank $`4`$ over it.

*Proof.* (1) is direct multiplication. (3): octonions are alternative, so $`(xs)s=x(ss)=x(-s-2)`$. (2): $`L`$ is spanned by its $`240`$ roots and $`R_s`$ maps an explicit $`\mathbb Z`$-basis of $`L`$ into $`L`$ (certificate). The index is $`|N(\alpha)|^4=2^4`$. □

### Part B. The bars are the primes above 2

**Proposition 27.2.** $`2L\subseteq Ls\cap L\bar s`$, and $`L/2L=Ls/2L\oplus L\bar s/2L`$ with both summands of dimension $`4`$ over $`\mathbb F_2`$. So $`L/Ls\cong L/L\bar s\cong\mathbb F_2^4`$, $`Ls\cap L\bar s=2L`$ and $`Ls+L\bar s=L`$.

*Proof.* $`(x\bar s)s=x(\bar s s)=2x`$, so $`2x\in Ls`$; likewise $`2x\in L\bar s`$. The ideals $`(\alpha)`$ and $`(\bar\alpha)`$ are coprime with product $`(2)`$, so the Chinese remainder theorem splits $`L/2L`$. The dimensions $`4,4`$ and the sum $`8`$ are computed from the integer matrices of $`R_s`$ and $`R_{\bar s}`$. □

**Definition 27.3 (the map).** For a binary code $`C\subseteq\mathbb F_2^n`$ put
```math
\Lambda(C)=\{(x_1,\dots,x_n)\in L^n:\ (x_i\bmod s)_i\in C\otimes\mathbb F_2^4,\ \ (x_i\bmod \bar s)_i\in C^\perp\otimes\mathbb F_2^4\},\qquad N=\tfrac12\textstyle\sum_i|x_i|^2 .
```
Because $`L\cong\mathbb Z[\alpha]^4`$, this is $`L\otimes_{\mathbb Z[\alpha]}M(C)`$ as a $`\mathbb Z[\alpha]`$-module, where $`M(C)=\{a\in\mathbb Z[\alpha]^n:\ a\bmod\alpha\in C,\ a\bmod\bar\alpha\in C^\perp\}`$.

**Proposition 27.4 (Wilson's lattice and the same-bar lattice are two values of the map).** Wilson's conditions ($`x+y,\,y+z,\,z+x\in Ls`$; $`x+y+z\in L\bar s`$) say exactly that $`(x,y,z)\bmod s`$ lies in the repetition code and $`(x,y,z)\bmod\bar s`$ lies in the even-weight code, its dual. So $`\Lambda_{\mathbb O}=\Lambda(\text{repetition})`$. The same-bar lattice of Proposition 26.8 is $`\Lambda(0)`$: every slot is $`0\bmod s`$ and nothing is imposed mod $`\bar s`$.

*Proof.* $`x+y\in Ls`$ iff $`x\equiv y\pmod s`$, since $`L/Ls`$ has exponent $`2`$. Hence the pair conditions say $`x\equiv y\equiv z\pmod s`$. The triple condition is the parity check of the even-weight code mod $`\bar s`$. Same bar: $`x\equiv y\equiv z`$ and $`x+y+z\equiv x\equiv0\pmod s`$. The certificate also compares the two definitions on $`19575`$ triples. □

### Part C. All 16 codes of length 3

**Computation 27.5.** For each of the $`16`$ binary codes $`C`$ of length $`3`$, the certificate builds a $`\mathbb Z`$-basis of $`\Lambda(C)`$ (as $`(2L)^3`$ plus lifts of its image in $`(L/2L)^3`$). The Gram matrix of $`N`$ is integral with even diagonal and determinant $`1`$, so every $`\Lambda(C)`$ is even unimodular of rank $`24`$. Its vectors of norm $`2`$:

| $`C`$ (mod $`s`$) | $`C^\perp`$ (mod $`\bar s`$) | codes | roots | lattice |
|---|---|--:|--:|---|
| repetition $`\{000,111\}`$ | even-weight | 1 | 0 | Leech ($`\Lambda_{\mathbb O}`$, Wilson) |
| even-weight | repetition | 1 | 0 | Leech (bars swapped) |
| $`0`$ | $`\mathbb F_2^3`$ | 1 | 720 | $`E_8^3`$ (same bar, 26.8) |
| $`\mathbb F_2^3`$ | $`0`$ | 1 | 720 | $`E_8^3`$ |
| one word of weight 1 or 2 | its dual | 6 | 720 | $`E_8^3`$ |
| two-dimensional, not even-weight | its dual | 6 | 720 | $`E_8^3`$ |

In every $`E_8^3`$ case the $`720`$ roots fall into three mutually orthogonal blocks of $`240`$. The identifications are cited: an even unimodular lattice of rank $`24`$ with no roots is the Leech lattice (Conway 1969), and one is determined by its root system (Niemeier 1973).

**Proposition 27.6 (Leech iff indecomposable, length 3).** At length $`3`$, $`\Lambda(C)`$ is the Leech lattice exactly when $`C`$ does not split as $`C|_S\oplus C|_T`$ over a partition of the coordinates. If $`C`$ splits, so does $`C^\perp`$, and $`\Lambda(C)`$ is the orthogonal sum of the lattices of the pieces. At length $`1`$ or $`2`$ those pieces have rank $`8`$ or $`16`$ and contain roots. The two codes that do not split are the repetition and even-weight codes, and the certificate checks this list against the table. □

### Part D. The automorphism group, and what the literature already has

**Computation 27.8 (the structure from $`s`$ is the $`2{\cdot}A_7`$ structure).** The adjoint of $`R_s`$ is $`R_{\bar s}`$, since $`\langle xs,y\rangle=\langle x,y\bar s\rangle`$. So $`R_s`$ is a Hermitian $`\mathbb Z[\alpha]`$-structure on $`L`$. The isometries of $`L`$ that commute with $`R_s`$ form a group of order $`5040`$. Its element orders are those of $`2{\cdot}A_7`$, class by class:

| order | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 14 |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| elements | 1 | 1 | 350 | 210 | 504 | 350 | 720 | 1260 | 504 | 420 | 720 |

Every class of $`A_7`$ lifts as expected: the elements of odd order $`n`$ give $`n`$ and $`2n`$, the $`105`$ double transpositions give $`210`$ elements of order $`4`$, and so on. The only involution is $`-1`$. Enumerated by `scripts/octoleech_tensor.py` (frames on four roots, then checked to preserve $`L`$).

**Literature (checked 2 October 2026).** Almost everything in this supplement is in print, in other language.

| Here | Already in the literature |
|---|---|
| $`Ls\cap L\bar s=2L`$, $`Ls+L\bar s=L`$ (27.2) | Wilson 2009 (stated and proved). In lattice language this is a *polarisation* of $`E_8`$ (Griess 2010, Def. 2.2). |
| $`\Lambda(C)`$: $`C`$ on one half, $`C^\perp`$ on the other (27.3) | Quebbemann, *Mathematika* **31** (1984) 137–140, "Construction I": the preimage of $`T_1\otimes C\oplus T_2\otimes C^\perp`$ in $`L^d`$, even unimodular for **every** binary code $`C`$. |
| Polarisations from a Hermitian $`\mathbb Z[\alpha]`$-structure, $`M=\alpha L`$, $`N=\bar\alpha L`$ | Bachoc–Nebe, *J. reine angew. Math.* **494** (1998); Nebe 2010 (arXiv:1008.2862) §2.2, inspired by Elkies–Gross 1996. |
| $`\Lambda(\text{rep})=L\otimes_{\mathbb Z[\alpha]}M(\text{rep})`$, and Leech from $`E_8`$ | Nebe 2010, Remark 2.7: $`L(M,N,3)\cong P_b\otimes_{\mathbb Z[\alpha]}L`$ with $`P_b`$ the Barnes lattice. With $`L=E_8`$ this is the Leech lattice (Tits 1980, "Four presentations"; Lepowsky–Meurman 1982; Griess 2010, Cor. 2.11). |
| The $`16`$-code table (27.5, 27.6) | Not tabulated, but immediate: unimodularity is Quebbemann's; a split code gives an orthogonal sum; the two indecomposable codes are the Leech case. |
| Hermitian $`\mathbb Z[\alpha]`$-structures on Leech | Classified by Hentschel (thesis, RWTH Aachen 2009): exactly nine (Nebe 2010, Table 1). |

**What may not be written down.** None of the sources above says that Wilson's own $`s`$ *is* the $`\mathbb Z[\alpha]`$-structure. Wilson 2009 proves the polarisation facts but gives no minimal polynomial for $`s`$ and does not mention $`\sqrt{-7}`$. Putting 27.1, 27.4 and 27.8 together:

> Wilson's octonionic Leech lattice $`\Lambda_{\mathbb O}`$, with $`s`$ acting diagonally, is $`P_b\otimes_{\mathbb Z[\alpha]}(E_8,R_s)`$. Its $`\mathbb Z[\alpha]`$-automorphism group contains $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$, of order $`846720`$. Of Hentschel's nine structures, only no. 8 has a group order divisible by $`846720`$; its order is exactly that. So this is Hermitian Leech structure no. 8.

Diagonal $`R_s`$ preserves $`\Lambda_{\mathbb O}`$, since $`Ls\cdot s\subseteq Ls`$ and $`L\bar s\cdot s=2L\subseteq L\bar s`$. The identification depends on Hentschel's classification being complete, which Nebe checks by the mass formula.

This is a dictionary between two literatures, not a new theorem. Its honest grade is a **Remark**: true and certified, at the level a specialist would call folklore. It is worth stating because it puts Wilson's construction on Nebe's map.

**Where the open problem is.** Nebe's extremal $`72`$-dimensional lattice is the same construction one level up: $`\Gamma=P_b\otimes_{\mathbb Z[\alpha]}\Lambda`$ with Leech structure no. 1, the one with group $`\mathrm{SL}_2(25)`$. For structure no. 8, which is ours, Nebe's Table 1 lists $`2\cdot504000`$ vectors of norm $`6`$, so $`P_b\otimes\Lambda_{\mathbb O}`$ has minimum $`6`$, not $`8`$. That figure is *cited, not yet certified here*. Certifying it from the octonionic side would be a substantial computation and a genuine contribution: an independent check of a published table. The rank-72 problem is the lattice analogue of the open $`[72,36,16]`$ code question in Pointer 5.10: $`72`$ is a jump dimension for both.

- **Grade.** 27.1, 27.4 and 27.6 are Propositions; 27.2 is Wilson's, restated; 27.5 and 27.8 are Computations. The Leech/$`E_8^3`$ identification cites Conway and Niemeier; Quebbemann, Tits, Lepowsky–Meurman, Griess and Nebe are cited for the constructions.
- **Logged 27.7.** $`s`$ is a root of $`n^2+n+2`$, the $`A=2`$ member of the Rabinowitsch list (Theorem 26.4, discriminant $`-7`$). Also $`\lvert2{\cdot}A_7\rvert=7!=5040`$. That is automatic, since $`\lvert2{\cdot}A_n\rvert=n!`$ for every $`n`$. Both are Logged, and no mechanism is claimed.
- **Not this.** The withdrawn "tensor-overlap amplification" of the Speculum drafts is unrelated. The tensor product here is one of $`\mathbb Z[\alpha]`$-modules.

**Next.**
1. Certify the $`2\cdot504000`$ norm-6 vectors of $`P_b\otimes\Lambda_{\mathbb O}`$, using Nebe's reduction to the minimal vectors of Leech.
2. Run the map at lengths $`n=1,2,4`$, where Quebbemann guarantees unimodularity and the question is which codes give no roots.

**Floor, 2 October 2026.** Unchanged from 26: Brocard–Ramanujan for $`n\ge8`$; Open Problem 110; Open Problem 111 (partial); Open Problem 105 (part A); the Logged rows of §R, now with 27.7.

## 28. Supplement, 2 October 2026: Wilson's $`s`$ in the classification of Hermitian Leech lattices

Left and right multiplication by Wilson's $`s`$, applied in every slot, are Hermitian $`\mathbb Z[\alpha]`$-structures on the octonionic Leech lattice $`\Lambda_{\mathbb O}`$. Each one gives an even unimodular $`72`$-dimensional lattice by Nebe's Barnes-tensor construction. We count the norm-$`6`$ vectors of both lattices exactly, and the counts match two rows of Nebe's published table. So Wilson's single element $`s`$ realises two of the nine Hermitian structures of the Leech lattice: **right multiplication is structure no. 8, left multiplication is structure no. 7.** As far as we can find, this link is not in the literature. The counts are also an independent confirmation, from octonions, of two published table entries. Certificate: `scripts/nebe72_counts.py` (standard library, exact, about two minutes). Exploration code: `research/nebe72/`.

### Part A. The setting

Hentschel classified the Hermitian $`\mathbb Z[\alpha]`$-structures on the Leech lattice, $`\alpha=\tfrac12(-1+\sqrt{-7})`$. There are nine (thesis, RWTH Aachen 2009). For each structure $`A`$, Nebe forms the Hermitian tensor product of the Barnes lattice $`P_b`$ with $`(\Lambda,A)`$. This is an even unimodular lattice of rank $`72`$, and in the coordinates of Definition 27.3 it is
```math
\Gamma(A)=\{(a,b,c)\in\Lambda^3:\ a\equiv b\equiv c \pmod{\Lambda A},\ \ a+b+c\equiv0 \pmod{\Lambda\bar A}\},\qquad \tfrac12(N(a)+N(b)+N(c))
```
(Nebe 2010, Definition 2.6 and Remark 2.7; Quebbemann 1984). Nebe's Table 1 lists the number of norm-$`6`$ vectors of $`\Gamma`$ for each of the nine structures:

| no. | $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ | norm-6 vectors |
|--:|---|--:|
| 1 | $`\mathrm{SL}_2(25)`$ | **0**: the extremal lattice |
| 2 | $`2.A_6\times D_8`$ | $`2\cdot20160`$ |
| 3 | $`\mathrm{SL}_2(13).2`$ | $`2\cdot52416`$ |
| 4, 5 | $`(\mathrm{SL}_2(5)\times A_5).2`$ | $`2\cdot100800`$ |
| 6 | soluble | $`2\cdot177408`$ |
| 7 | $`\pm\mathrm{PSL}_2(7)\times(C_7{:}C_3)`$ | $`2\cdot306432`$ |
| 8 | $`\mathrm{PSL}_2(7)\times2.A_7`$ | $`2\cdot504000`$ |
| 9 | $`2.J_2.2`$ | $`2\cdot1209600`$ |

The counts are distinct except for nos. 4 and 5, which are Galois conjugates. So a count identifies the structure.

**Lemma 28.1 (the norm-6 vectors).** If $`A`$ is a Hermitian structure on the Leech lattice, every norm-$`6`$ vector of $`\Gamma(A)`$ is a triple $`(a,b,c)`$ of minimal vectors ($`N=4`$) satisfying the two congruences.

*Proof.* $`\Lambda A`$ is $`\sqrt2\Lambda`$, of minimum $`8`$. If $`c=0`$, then $`a\equiv b\equiv0`$ and $`a,b\in\Lambda A`$, so the norm is at least $`8`$. If no entry is $`0`$, each has $`N\ge4`$ and the three norms sum to $`12`$. □

### Part B. Results

**Proposition 28.2.** Write $`R_s:x\mapsto xs`$ and $`L_s:x\mapsto sx`$, applied in every slot. Both preserve $`\Lambda_{\mathbb O}`$, satisfy $`A^2+A+2=0`$, and scale the form by $`2`$ ($`AGA^{\mathsf T}=2G`$). So each is a Hermitian $`\mathbb Z[\alpha]`$-structure. *Certified on a $`\mathbb Z`$-basis of $`\Lambda_{\mathbb O}`$.* □

**Computation 28.3.** For both structures, $`\Lambda_{\mathbb O}/\Lambda_{\mathbb O}A\cong\mathbb F_2^{12}`$. The $`196560`$ minimal vectors fall exactly $`48`$ to each of the $`4095`$ non-zero classes, and none lie in the zero class, as Griess's Lemma 4.4 requires. Counting class by class:

| structure on $`\Lambda_{\mathbb O}`$ | norm-6 vectors of $`P_b\otimes\Lambda_{\mathbb O}`$ | Nebe's row |
|---|--:|---|
| $`R_s`$ (right multiplication) | $`1008000=2\cdot504000`$ | **no. 8**, $`\mathrm{PSL}_2(7)\times2.A_7`$ |
| $`L_s`$ (left multiplication) | $`612864=2\cdot306432`$ | **no. 7**, $`\pm\mathrm{PSL}_2(7)\times(C_7{:}C_3)`$ |

Both agree with the published table. The first also agrees with Computation 27.8 ($`\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8,R_s)=2.A_7`$). Two cross-checks: the class labels were compared with direct membership tests in both directions (`research/nebe72/crosscheck_labels.py`), and the $`196560`$ is recounted in the certificate.

**Computation 28.4 (slot-wise search).** Let $`t`$ range over the $`128`$ octonions $`\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$, so $`\mathop{\mathrm{Re}}\nolimits t=-\tfrac12`$ and $`N(t)=2`$. Choose left or right multiplication by some $`t`$ separately in each slot, giving $`256^3`$ operators. Exactly $`1026`$ of them preserve $`\Lambda_{\mathbb O}`$: $`2`$ give structure no. 8 and $`1024`$ give no. 7. None gives the extremal structure no. 1. (numpy exploration; not in CI.)

### Part C. Grade and scope

- **Grade.** 28.1 and 28.2 are Propositions. 28.3 is a Computation, certified. The identification of rows rests on Hentschel's classification and Nebe's table, which are cited.
- **New, as far as we can find:** that Wilson's $`s`$, by right and by left multiplication, realises Hermitian Leech structures no. 8 and no. 7, and an independent octonionic verification of those two entries of Nebe's Table 1. Nebe computed her table with lattice reduction, super-offender counts and an orthogonal decomposition (her §4). The count here uses only the octonion multiplication table and $`\mathbb F_2`$ classes.
- **Not new:** the classification (Hentschel), the construction and the table (Nebe), and the existence of the extremal lattice (Nebe 2010; minimum confirmed by Watkins).

**Open 28.5 (the extremal structure in octonions; closed by Theorem 29.4).** Find Hermitian structure no. 1 on $`\Lambda_{\mathbb O}`$ in octonionic terms. That would give Nebe's extremal $`72`$-dimensional lattice from Wilson's construction. By 28.4 it is not a slot-wise left or right multiplication by such a $`t`$, so it must mix the slots. A published lead: structure no. 1 commutes with a structure of the Leech lattice over $`\mathbb Z[\tfrac12(1+\sqrt5)]`$ (Nebe–Sloane catalogue, entry "ext72"), which points toward the icosians.

**Floor, 2 October 2026.** As in 27, with Open 28.5 added.

## 29. Supplement, 2 October 2026: Nebe's extremal lattice from Wilson's octonions

This answers Open 28.5. **Wilson's rule, applied twice with the same octonion $`s`$, builds Nebe's extremal 72-dimensional lattice.** Applied to $`E_8`$, the rule gives the Leech lattice (Wilson 2009). Applied to a second Leech lattice of octonion triples, one explicit step away from Wilson's, it gives an extremal even unimodular lattice of rank 72. Certificate: `scripts/nebe72_extremal.py` (standard library, exact, about one minute). Exploration code: `research/nebe72/walk/`.

### Part A. Wilson's rule

For a lattice $`M`$ of octonion triples that is stable under $`x\mapsto xs`$, put
```math
W(M)=\{(a,b,c)\in M^3:\ a+b,\ b+c,\ c+a\in Ms;\ \ a+b+c\in M\bar s\},\qquad \tfrac12\textstyle\sum N .
```
Wilson's lattice is $`\Lambda_{\mathbb O}=W(L)`$. For a Leech lattice $`M`$, $`W(M)`$ is the Barnes tensor product of Part 28.A, with the structure "right multiplication by $`s`$".

### Part B. Why the search of Supplement 28 had to fail

**Proposition 29.1 (obstruction).** Let $`A`$ be a Hermitian $`\mathbb Z[\alpha]`$-structure on a Leech lattice $`\Lambda`$ of type no. 1, so that $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\Lambda,A)\cong\mathrm{SL}_2(25)`$ (Nebe 2010, Table 1). Then:

1. no automorphism of $`\Lambda`$ that commutes with $`A`$ has order $`7`$;
2. the only involution of $`\Lambda`$ that commutes with $`A`$ is $`-1`$.

*Proof.* $`7\nmid|\mathrm{SL}_2(25)|=15600`$, and $`\mathrm{SL}_2(q)`$ has a unique involution. □

**Corollary 29.2.**

- On $`\Lambda_{\mathbb O}`$, negating one slot is an automorphism, and it commutes with every slot-wise operator. So **no slot-wise structure is of type no. 1**; this accounts for Computation 28.4.
- The cycle $`i_t\mapsto i_{t+1}`$ preserves the multiplication table, $`L`$ and $`s`$. So no structure invariant under it is of type no. 1.
- The same sign argument applies to the icosian form of the construction. With the icosian ring $`I`$, there are $`480`$ polarising elements $`h`$ of reduced norm $`2`$, and every one gives a rootless lattice, so the Leech lattice. Some of these $`h`$ satisfy $`h^2+h+2=0`$, just like $`s`$. Slot-wise icosian structures are still excluded, so icosians alone do not reach no. 1 (`research/nebe72/icosian/`).
- Every lattice between $`2L^3`$ and $`L^3`$ is defined by conditions mod $`2`$, so it is invariant under single-slot negation. So **no lattice between $`2L^3`$ and $`L^3`$ carries no. 1 with $`A=R_s`$.** That fits a random search of 3000+ subspaces $`U\subset(L/Ls)^3`$: it found nos. 2, 4/5, 6, 7, 8 and 9 there, but never no. 1 or no. 3.

### Part C. The neighbour walk

Keep the action $`x\mapsto xs`$ fixed and walk through the lattices it preserves, by Kneser $`2`$-neighbours that are stable under $`s`$:

- At a lattice with roots, the step class $`w`$ is chosen to have odd product with every root, solved over $`\mathbb F_2`$, so that all roots disappear at once.
- Each Leech lattice reached is classified by the norm-$`6`$ count of $`W(\cdot)`$.

**Computation 29.3 (all nine rows of Nebe's table).** The walk and the subspace search reached Leech lattices with norm-6 counts $`0,\ 40320,\ 104832,\ 201600,\ 354816,\ 612864,\ 1008000,\ 2419200`$. These are exactly the nine entries of Nebe's Table 1 (nos. 4 and 5 share a count), so every row is reproduced from octonions. Sampled distances from $`\Lambda_{\mathbb O}`$: at distance $`2`$, only nos. 3, 4/5, 6, 7, 8 appeared, in 200 samples; no. 1 first appeared at distance $`4`$.

### Part D. The construction

**Theorem 29.4.** Let $`y_1,y_2`$ be the octonion triples (real part first, then $`i_0,\dots,i_6`$)
```math
\begin{aligned}
y_1&=\big(\tfrac18(-5,5,-5,5,-3,-1,-5,-5),\ \tfrac18(-3,-3,-7,5,7,-3,-5,7),\ \tfrac14(1,0,3,0,-3,3,0,2)\big),\\
y_2&=\big(\tfrac14(-1,0,-1,0,3,-1,2,0),\ \tfrac18(3,5,7,-7,-7,7,7,3),\ \tfrac18(-3,-3,-7,-7,3,1,-5,3)\big),
\end{aligned}
```
and put
```math
\Lambda'=\{x\in\Lambda_{\mathbb O}:\ \langle x,y_1\rangle,\ \langle x,y_2\rangle\in\mathbb Z\}+\mathbb Z y_1+\mathbb Z y_2 .
```
Then:

1. $`\Lambda'`$ is an even unimodular lattice of rank $`24`$ with no roots and $`196560`$ minimal vectors, so it is a Leech lattice. It is stable under $`x\mapsto xs`$, and $`\Lambda'\bar s^{\,2}\subseteq\Lambda_{\mathbb O}`$. The quotient $`\Lambda_{\mathbb O}/(\Lambda_{\mathbb O}\cap\Lambda')`$ is $`(\mathbb Z/4)^2`$, so the two Leech lattices differ only at the prime $`\bar s`$. *(Gloss corrected in 29.4.1, Supplement 30: $`\Lambda'/M`$ is killed by $`\bar s^{\,2}`$, $`\Lambda_{\mathbb O}/M`$ by $`s^2`$.)*
2. $`W(\Lambda')`$ has **no vectors of norm 6**. It is even unimodular (Quebbemann 1984; Griess 2010, Prop. 2.8), and its minimum is at least $`6`$ because $`\Lambda'`$ is Leech (Griess 2010, Cor. 3.2(iii)). So its minimum is $`8`$: **$`W(\Lambda')`$ is an extremal even unimodular lattice of rank 72.**
3. By Hentschel's classification and Nebe's Table 1, where count $`0`$ occurs only for structure no. 1, $`W(\Lambda')`$ is isometric to Nebe's $`\Gamma`$.

*Proof.* 1 and the count in 2 are certified in exact arithmetic. The certificate builds $`\Lambda'`$ from $`\Lambda_{\mathbb O}`$, $`y_1`$ and $`y_2`$ alone, enumerates its minimal vectors ($`48`$ in each of the $`4095`$ classes mod $`\Lambda's`$), and counts the norm-$`6`$ vectors of $`W(\Lambda')`$ by Lemma 28.1. The rest is cited. □

Consistent with Corollary 29.2: negating one slot preserves $`\Lambda_{\mathbb O}`$ but not $`\Lambda'`$ (certified).

### Part E. Grade and scope

- **Grade.**
    - 29.1 and 29.2: Propositions.
    - 29.3: Computation.
    - 29.4: certified Computation, except that extremality is proved from cited theorems (Quebbemann, Griess); the identification with Nebe's $`\Gamma`$ rests on Hentschel's classification.
- **New here, as far as we can find:**
    - a construction of Nebe's extremal lattice from Wilson's octonions: the $`\mathbb Z[\alpha]`$-action is right multiplication by Wilson's $`s`$, and the lattice is Wilson's rule applied to an explicit Leech lattice of octonion triples;
    - the obstruction 29.1–29.2;
    - a reproduction of all nine rows of Nebe's Table 1 from one octonionic action.
- **Not new:** the lattice $`\Gamma`$ and its extremality (Nebe 2010; minimal vectors confirmed by Watkins), the polarisation construction (Quebbemann 1984; Griess 2010), and the classification (Hentschel 2009).
- **Open 29.5.**
    - Find a more symmetric choice of $`\Lambda'`$. The generators here have coordinates in eighths, and the $`\mathrm{SL}_2(25)`$ symmetry is not visible.
    - Describe $`\Lambda'`$ as Wilson's rule applied to a sublattice of $`L^3`$, or as a code over $`\mathbb Z[\alpha]/\bar\alpha^4`$.
    - The next step up, $`W(\Gamma)`$ in rank $`216`$, is not addressed.

**Floor, 2 October 2026.** Open 28.5 is closed by 29.4; Open 29.5 is added. The rest is as in 27.

---

## 30. Supplement, 3 October 2026: what the Lab showed, and Correction 29.4.1

The Freehahn Lab (`tools/freehahn-lab/`, a single HTML page) is an explorer for the objects of Supplements 22–29: polytopes, $`E_8`$ in three coordinate systems, Wilson's octonions, and the two Leech lattices $`\Lambda_{\mathbb O}`$ and $`\Lambda'`$. Using it raised the observations below. Each is certified here in exact arithmetic by `scripts/lab_observations.py` (standard library, about one minute). One of them corrects the wording of Theorem 29.4.

Notation: $`L`$ is $`E_8`$ in Wilson's coordinates, $`s=\tfrac12(-1+i_0+\dots+i_6)`$, and $`D_8=L\cap\mathbb Z^8`$, the integer vectors with even sum, which has index $`2`$ in $`L`$. On triples, $`\langle x,y\rangle=\tfrac12\sum x\cdot y`$. Put $`M=\Lambda_{\mathbb O}\cap\Lambda'`$.

### Part A. How the sublattices of $`L`$ multiply

**Computation 30.1.**

1. $`L\cdot L\subseteq L`$. So Wilson's $`L`$ is closed under multiplication, although $`1\notin L`$. The inclusion $`Ls\subseteq L`$ used in 27.1 is the special case $`s\in L`$.
2. $`L\cdot(L\bar s)\subseteq L\bar s`$ and $`L\cdot D_8\subseteq L\bar s`$.
3. $`(L\bar s)\cdot L\subseteq 2L`$ and $`D_8\cdot L\subseteq D_8`$.
4. $`L\cdot L`$ is contained in neither $`Ls`$ nor $`L\bar s`$, and $`L\cdot(Ls)\not\subseteq Ls`$.

*Proof.* The products are bilinear, so spanning sets suffice; all are checked exactly. □

**Computation 30.2 (the 7 : 1 split in the Lab).** For roots $`a,b`$ of $`L`$:

- $`ab\in L`$ always;
- $`ab\in L\bar s`$ **exactly when $`b\in D_8`$**, that is, for the $`112`$ integer roots $`b`$, whatever $`a`$ is;
- $`ab\in Ls`$ for exactly $`16`$ roots $`b`$, for every $`a`$.

So of the $`57600`$ ordered products, $`26880=\tfrac{7}{15}`$ lie in $`L\bar s`$ and $`3840=\tfrac1{15}`$ in $`Ls`$. The "if" direction of the second bullet is 30.1(2). The "only if" direction and the third bullet are certified over all pairs.

### Part B. $`\Lambda_{\mathbb O}`$ and $`\Lambda'`$ side by side

The certificate carries LLL-reduced bases of both lattices. It proves they are the right lattices without trusting where they came from. Every row of the first satisfies Wilson's conditions; every row of the second lies in $`M+\mathbb Zy_1+\mathbb Zy_2`$. Both Gram matrices are even and integral with determinant $`1`$. A unimodular sublattice of a unimodular lattice is the whole lattice.

**Computation 30.3 (shared vectors and slot shapes).**

1. Both lattices have $`196560`$ minimal vectors. Exactly $`12240`$ are shared.
2. Slot shapes. For each minimal vector, record the three slot norms $`\tfrac12N(x),\tfrac12N(y),\tfrac12N(z)`$, sorted. $`\Lambda_{\mathbb O}`$ has three shapes:

| shape | $`(4,0,0)`$ | $`(2,2,0)`$ | $`(2,1,1)`$ |
|---|---:|---:|---:|
| $`\Lambda_{\mathbb O}`$ | $`720`$ | $`11520`$ | $`184320`$ |

   $`\Lambda'`$ has $`23`$ shapes. The largest is $`(2,1,1)`$ with $`29536`$ vectors; $`(4,0,0)`$ occurs $`36`$ times and $`(2,2,0)`$ $`748`$ times. The full list is printed by the certificate.
3. Coordinate denominators of minimal vectors: $`\Lambda_{\mathbb O}`$ has $`49104`$ integral and $`147456`$ half-integral. $`\Lambda'`$ has $`3004,\ 9236,\ 36864,\ 147456`$ with denominators $`1,2,4,8`$.

Shapes and denominators depend on the octonionic frame, not only on the lattice. They are fingerprints of how $`\Lambda'`$ sits in Wilson's coordinates, not isometry invariants.

**Computation 30.4 (characters).** The map $`\chi(x)=(\langle x,y_1\rangle,\langle x,y_2\rangle)\bmod\mathbb Z`$ sends $`\Lambda_{\mathbb O}`$ onto $`(\tfrac14\mathbb Z/\mathbb Z)^2\cong(\mathbb Z/4)^2`$, with kernel $`M`$. The minimal vectors of $`\Lambda_{\mathbb O}`$ are spread evenly off the kernel:

- $`12240`$ lie in $`M`$;
- **exactly $`12288=(196560-12240)/15`$** lie in each of the other $`15`$ classes.

### Part C. How $`s`$ acts on the two quotients, and a correction

**Computation 30.5.**

- On $`\Lambda_{\mathbb O}/M\cong(\mathbb Z/4)^2`$: $`xs=-2x`$ and $`x\bar s=x`$. So $`\Lambda_{\mathbb O}s^2\subseteq M`$, but $`\Lambda_{\mathbb O}\bar s^{\,2}\not\subseteq M`$.
- On $`\Lambda'/M\cong(\mathbb Z/4)^2`$: $`xs=x`$ and $`x\bar s=-2x`$. So $`\Lambda'\bar s^{\,2}\subseteq M`$, but $`\Lambda's^2\not\subseteq\Lambda_{\mathbb O}`$.

The two descriptions are dual to each other. The pairing $`\Lambda_{\mathbb O}/M\times\Lambda'/M\to\mathbb Q/\mathbb Z`$ is perfect, and the adjoint of $`x\mapsto xs`$ is $`x\mapsto x\bar s`$ (27.8).

**Correction 29.4.1.** Theorem 29.4(1) ends: "The quotient $`\Lambda_{\mathbb O}/(\Lambda_{\mathbb O}\cap\Lambda')`$ is $`(\mathbb Z/4)^2`$, so the two Leech lattices differ only at the prime $`\bar s`$." The certified statement, $`\Lambda'\bar s^{\,2}\subseteq\Lambda_{\mathbb O}`$, is correct and unchanged. The gloss is not. Read instead: *both quotients $`\Lambda_{\mathbb O}/M`$ and $`\Lambda'/M`$ are $`(\mathbb Z/4)^2`$. The first is killed by $`s^2`$, the second by $`\bar s^{\,2}`$. So the two lattices differ only above $`2`$, at both primes $`s`$ and $`\bar s`$, which Hermitian duality pairs.* The docstring of `scripts/nebe72_extremal.py` is corrected the same way. Nothing else in Supplement 29 depends on the gloss.

### Part D. 168 copies of the extremal construction

**Proposition 30.6.** Let $`G`$ be the group of $`336`$ maps of triples generated by:

- permutations of the three slots;
- sign changes of single slots;
- the index cycle $`i_t\mapsto i_{t+1}`$, applied in every slot.

Each $`g\in G`$ preserves $`\Lambda_{\mathbb O}`$ and commutes with $`x\mapsto xs`$ (certified). Each also commutes with Wilson's rule, $`W(gN)=g\,W(N)`$ for every $`s`$-stable $`N`$:

- Slot permutations permute the conditions of $`W`$.
- The index cycle preserves the multiplication table and $`s`$.
- Negating slot $`a`$ changes $`a+b`$ by $`2a=(a\bar s)s\in Ns`$, and $`a+b+c`$ by $`2a=(as)\bar s\in N\bar s`$.

The stabiliser of $`\Lambda'`$ in $`G`$ is $`\{\pm1\}`$ (certified). Hence **$`G`$ carries $`\Lambda'`$ to $`168`$ distinct Leech lattices**. Each is $`s`$-stable and of type no. 1, each meets $`\Lambda_{\mathbb O}`$ in the pattern of 30.4–30.5, and each gives an extremal lattice $`W(g\Lambda')\cong\Gamma`$ of rank $`72`$.

### Part E. Grade and scope

- **Grade.** 30.1–30.5 are certified Computations; 30.6 is a Proposition with certified inputs; 29.4.1 is a Correction.
- **New here, as far as we can find:** the equidistribution 30.4, the quotient structure 30.5, and the 168 images 30.6, since $`\Lambda'`$ itself is new (Supplement 29). We have not found 30.1–30.2 stated in this form. They are elementary, and Wilson's coordinates are standard, so we do not claim them as new.
- **Open 29.5, updated.**
    - *Code description:* 30.5 gives it the right shape. $`\Lambda'`$ is the Hermitian neighbour of $`\Lambda_{\mathbb O}`$ obtained by replacing a submodule of type $`(\mathbb Z[\alpha]/\alpha^2)^2`$ at $`s`$ with its dual at $`\bar s`$. An explicit generator matrix over $`\mathbb Z[\alpha]`$ remains to be written.
    - *More symmetric $`\Lambda'`$:* the $`168`$ images are interchangeable, so a symmetric representative must come from outside $`G`$, for instance from the $`2{\cdot}A_7`$ of 27.8.
    - *Rank 216:* $`W(\Gamma)`$ is still not addressed.

**Floor, 3 October 2026.** Correction 29.4.1 is filed. Open 29.5 is refined as above. The rest is as in 29.

---

## 31. Supplement, 3 October 2026: the $`[72,36,16]`$ question

Computation 24.A2 recorded the quadratic-residue family as a pointer. This supplement certifies it, adds the weight enumerators at length $`72`$, records the state of the literature, and fixes the wording the framework uses for the question. Certificate: `scripts/code72.py` (standard library, exact, about ten seconds).

### Part A. The quadratic-residue family, certified

**Computation 31.1.** For $`p=7,23,31,47,71`$ (all $`p\equiv7\pmod8`$), the extended binary QR code of length $`n=p+1`$ is doubly even and self-dual. Its minimum distance is exactly:

| $`p`$ | $`7`$ | $`23`$ | $`31`$ | $`47`$ | $`71`$ |
|---|---:|---:|---:|---:|---:|
| $`n`$ | $`8`$ | $`24`$ | $`32`$ | $`48`$ | $`72`$ |
| $`d`$ | $`4`$ | $`8`$ | $`8`$ | $`12`$ | $`12`$ |
| bound $`4\lfloor n/24\rfloor+4`$ | $`4`$ | $`8`$ | $`8`$ | $`12`$ | $`16`$ |

The family is extremal through length $`48`$ and falls short at $`72`$.

*Proof.* Each code is constructed from scratch: the span of the cyclic shifts of a residue indicator, extended by a parity bit. The certificate then checks it is self-dual and doubly even. A self-dual code of length $`2k`$ has two disjoint information sets, since the complement of one for $`C`$ is one for $`C^\perp=C`$. A word of weight $`w`$ has weight at most $`\lfloor w/2\rfloor`$ on one of them. So enumerating the sums of at most $`\lfloor (d-1)/2\rfloor`$ rows of the two systematic generator matrices finds every word of weight below $`d`$. There are none, and a word of weight $`d`$ is found. □

### Part B. Weight enumerators at length 72

By Gleason's theorem, a doubly-even self-dual code of length $`72`$ has weight enumerator in $`\mathbb C[\varphi_8,\xi_{24}]`$, a 4-dimensional space in degree $`72`$. With $`A_4=A_8=0`$, the enumerator is fixed by $`A_{12}`$.

**Computation 31.2.**

1. $`A_{12}=0`$, the putative $`[72,36,16]`$ code: $`A_{16}=249849`$, $`A_{20}=18106704`$, $`A_{24}=462962955`$, $`A_{28}=4397342400`$, $`A_{32}=16602715899`$, $`A_{36}=25756721120`$. All coefficients are nonnegative integers summing to $`2^{36}`$, so Gleason's theorem alone does not rule the code out.
2. The QR code of length $`72`$ has **exactly $`A_{12}=2982`$** words of weight $`12`$, counted by complete enumeration of all words of weight at most $`12`$. Every coordinate lies in exactly $`497=12\cdot2982/72`$ of them, as transitivity of $`\mathrm{PSL}_2(71)`$ requires. Then $`A_{16}=214065`$ and $`A_{20}=18303516`$.
3. Cross-check of the method: the QR code of length $`48`$ has exactly $`17296`$ words of weight $`12`$, Gleason's value for an extremal $`[48,24,12]`$ code.

### Part C. The lattice side is a different question

**Observation 31.3.** Construction A, $`\tfrac1{\sqrt2}(C+2\mathbb Z^n)`$, always contains the vectors $`\tfrac1{\sqrt2}\,2e_i`$ of norm $`2`$. So it never yields an extremal lattice, and no extremal lattice is the image of a code under it.

Nebe settled the lattice question in 2010: an extremal 72-dimensional even unimodular lattice exists, built as a $`\mathbb Z[\alpha]`$-tensor product. Supplement 29 rebuilds it from Wilson's octonions. We know of no construction that turns an extremal lattice into a $`[72,36,16]`$ code, or the reverse. The two existence questions are related in spirit (the same length, the same extremal bounds from modular forms) but not logically.

### Part D. Where the problem stands

- **Open.** Whether a $`[72,36,16]`$ code exists has been open since Sloane (1973).
- **Symmetry.** Published work restricts the automorphism group $`G`$ of such a code:
    - Borello (2014): $`G`$ is cyclic of order $`1,2,3,4`$ or $`5`$, or elementary abelian of order $`4`$. This rests on many earlier exclusions of primes $`p\ge7`$ and of small groups, by Bouyuklieva, Feulner–Nebe, O'Brien–Willems, Yorgov and others.
    - V. Yorgov and D. Yorgov (2014) exclude elements of order $`4`$.
    - Together: **$`G\in\{1,\ C_2,\ C_3,\ C_5,\ C_2\times C_2\}`$**. We found no later published narrowing.

**Corollary 31.4 (what the framework's symmetric objects cannot do).** A $`[72,36,16]`$ code has no automorphism of order $`4`$ or of prime order $`\ge7`$, and no automorphism group of order $`>5`$. So none of the following can carry one:

- any length-72 construction invariant under $`\mathrm{PSL}_2(71)`$ (the QR symmetry);
- one invariant under Wilson's index cycle of order $`7`$;
- one invariant under $`2{\cdot}A_7`$ (27.8);
- one invariant under the symmetries of Nebe's $`\Gamma`$, whose automorphism group contains $`(\mathrm{PSL}_2(7)\times\mathrm{SL}_2(25)){:}2`$ of order $`5241600`$.

A code, if one exists, is nearly asymmetric. Searches built from the framework's high-symmetry objects are excluded in advance.

### Part E. Wording of record

The framework uses the following text for this question. It replaces looser phrasings such as "the framework navigates the lattice side":

> *At $`p=71`$ the extended quadratic-residue code $`[72,36,12]`$ falls short of the Type II bound $`16`$ (31.1). Whether any $`[72,36,16]`$ code exists is open (Sloane 1973). Its automorphism group must be trivial, $`C_2`$, $`C_3`$, $`C_5`$ or $`C_2\times C_2`$ (Borello 2014; Yorgov–Yorgov 2014). The extremal 72-dimensional lattice exists (Nebe 2010); the framework's contribution there is a new construction of it from Wilson's octonions (Supplement 29), not a resolution of the code question, which it records as open.*

### Part F. Grade and scope

- **Grade.**
    - 31.1, 31.2: certified Computations, replacing the uncertified 24.A2.
    - 31.3: Observation.
    - 31.4: Corollary of cited theorems.
- **New here:** nothing about the code question. The value $`A_{12}=2982`$ for the QR code of length $`72`$ is computed exactly here; we have not located it in print, though it is surely known.
- **Open 31.5.** Existence of a $`[72,36,16]`$ code. A contribution would have to work inside the five small groups above, or find a new obstruction, for instance a congruence on the weight enumerator that is incompatible with $`A_{12}=0`$.

**Floor, 3 October 2026.** 24.A2 is upgraded to 31.1–31.2. The $`[72,36,16]`$ question stays open, with the wording of 31.E.

---

## 32. Supplement, 3 October 2026: an automorphism of order 5, and where the search wall is

The goal was to narrow Open 31.5 further without a supercomputer. The automorphism group of a putative $`[72,36,16]`$ code is $`1,C_2,C_3,C_5`$ or $`C_2\times C_2`$ (31.4), and the literature fixes the cycle type of each prime-order automorphism:

- order $`2`$: $`36`$ transpositions, no fixed points;
- order $`3`$: $`24`$ three-cycles, no fixed points;
- order $`5`$: $`14`$ five-cycles and $`2`$ fixed points.

The order-5 case is the one handled at nearby lengths on ordinary hardware (Yankov–Anev 2021, lengths 60–64, 12 cycles), so it is the case tried here. Certificate: `scripts/code72_order5.py` (standard library, exact, under a minute).

**Setup.** Let $`\sigma`$ have type 5-(14,2), with fixed points $`p`$ and $`q`$. By Huffman's decomposition $`C=F\oplus E`$:

- $`F`$ is the $`\sigma`$-fixed subcode. Read on the $`16`$ orbits, it gives a self-dual code $`\pi(F)`$ of length $`16`$.
- $`E`$ is a Hermitian self-dual $`[14,7]`$ code over the 16-element field $`P=(1+x)\mathbb F_2[x]/(x^5-1)`$. The conjugation is $`x\mapsto x^{-1}`$, and nonzero symbols have binary weight $`2`$ (ten of them) or $`4`$ (five).

**Lemma 32.1.** $`\pi(F)\cong e_8\oplus e_8`$, with $`p`$ and $`q`$ in different components.

*Proof.*

- A word of $`\pi(F)`$ with $`w_1`$ cycle coordinates and $`w_2`$ fixed points has weight $`5w_1+w_2\equiv w_1+w_2\pmod 4`$ in $`C`$. So $`\pi(F)`$ is doubly even, hence $`e_8\oplus e_8`$ or $`d_{16}^+`$.
- A weight-4 word through both fixed points would give a word of weight $`5\cdot2+2=12`$ in $`C`$.
- In $`d_{16}^+`$ every pair of coordinates lies in a weight-4 word, which rules it out.
- In $`e_8`$ every pair of points lies in exactly $`3`$ weight-4 words, so $`p`$ and $`q`$ must lie in different copies.

□ (Standard; we expect it is in the literature on this case.)

**Computation 32.2.** The $`\sigma`$-fixed words of $`C`$ number:

| weight | $`16`$ | $`20`$ | $`24`$ | $`28`$ | $`32`$ | $`36`$ |
|---|---:|---:|---:|---:|---:|---:|
| fixed words | $`14`$ | $`14`$ | $`0`$ | $`0`$ | $`49`$ | $`100`$ |

Each count agrees with the extremal $`A_w`$ of 31.2 modulo $`5`$, as Burnside requires.

**Computation 32.3 (design congruences; no contradiction).** In an extremal code every weight class is a 5-design (Assmus–Mattson). So for a $`\sigma`$-invariant set $`T`$ with $`|T|\le5`$, the number of weight-$`w`$ words meeting $`T`$ in $`j`$ points is determined, and Burnside forces it to agree with the fixed count modulo $`5`$. The following were checked for every $`w`$ and $`j`$, and all hold:

- order $`5`$: $`T`$ a five-cycle, $`T=\{p,q\}`$, $`T=\{p\}`$;
- order $`3`$, using the fixed code $`G_{24}\otimes(1,1,1)`$ (Feulner–Nebe): $`T`$ a three-cycle.

So this cheap route gives no contradiction, consistent with these cases being open.

**Computation 32.4 (the word-level filter is weak).** A vector of $`P^{14}`$ can lie in $`E`$ only if it and its $`255`$ translates by words of $`F`$ all have weight $`\ge16`$ and $`\equiv0\pmod4`$.

- Every admissible vector has at least $`4`$ nonzero coordinates.
- At exactly $`4`$, only $`7/1287`$ of vectors pass.
- From Hamming weight $`9`$ on, the share is $`\tfrac12`$, which is just the mod-4 condition and holds automatically in a self-dual code.

Extremality is a global property of the code, not something individual vectors can be screened for.

**Computation 32.5 (size).** There are $`\prod_{i=0}^{6}(4^{2i+1}+1)\approx4.03\times10^{29}`$ Hermitian self-dual $`[14,7]`$ codes over $`\mathbb F_{16}`$. The symmetries compatible with Lemma 32.1 are:

- permutations of the cycles fixing $`e_8\oplus e_8`$ and the fixed points: at most $`2\cdot168^2`$;
- independent rotations of the cycles: $`5^{14}`$;
- the multipliers of $`\sigma`$: $`4`$.

So there are at least $`2.9\times10^{14}`$ classes before extremality is imposed. With the filter of 32.4 keeping half of all candidates, a direct search over this case is not feasible on modest hardware. That is the supercomputer wall, made explicit.

**Computation 32.7 (the split Jacobi test at seven points; no contradiction).** This is route 1 of Open 32.6, tried at the smallest size it allows. Take $`T=\Omega\cup\{p,q\}`$, with $`\Omega`$ a five-cycle.

- *Unknowns.* For each weight, the number of words containing a given set of up to $`5`$ points of $`T`$ is a 5-design number. That leaves four unknown counts per weight: words containing $`\Omega\cup\{p\}`$, $`\Omega\cup\{q\}`$, $`(\Omega\setminus\{i\})\cup\{p,q\}`$ (equal for all $`i`$, by $`\sigma`$), and all of $`T`$.
- *Equations.* Self-duality gives the MacWilliams identity for the weight enumerator split by $`\Omega`$, $`p`$, $`q`$ and the remaining $`65`$ coordinates. That is $`1462`$ linear equations in $`44`$ unknowns, of rank $`41`$, so $`3`$ free parameters remain.
- *Conditions.* Every count must be a nonnegative integer, and every $`\sigma`$-invariant count must agree with the fixed count modulo $`5`$. These confine the free parameters to a box and to $`125`$ of the $`25^3`$ residue classes modulo $`25`$.
- *Result.* **Exactly $`815`$ integer solutions survive.** So the order-5 case is consistent at seven points.

**Grade and scope.**

- **Grade.** 32.1 is a Lemma; 32.2–32.5 and 32.7 are certified Computations. None narrows the list in 31.4. 32.4–32.5 are a feasibility result: they show where a search without new ideas must spend its time.
- **Open 32.6 (routes that avoid brute force).** Each would need a genuinely new idea.
    1. *Jacobi polynomials beyond 5 points.* Done at seven points in 32.7: $`815`$ solutions survive. The next sizes are $`\sigma`$-invariant sets of $`10`$–$`12`$ points (two five-cycles, with or without the fixed points). They bring more unknowns but many more equations, since MacWilliams can be split cycle by cycle. A contradiction at some size would rule out $`C_5`$ with no search.
    2. *The short words of $`E`$.* Words of Hamming weight $`4`$–$`7`$ in $`E`$ are heavily restricted (32.4). If they force $`E`$ to have Hamming distance $`\ge8`$, then $`E`$ is a Hermitian self-dual MDS $`[14,7,8]`$ code over $`\mathbb F_{16}`$. That is a much smaller family.
    3. *Order 3.* The order-3 case reduces to Hermitian self-dual $`[24,12,8]`$ codes over $`\mathbb F_4`$, glued to $`G_{24}\otimes(1,1,1)`$. It falls if those codes are classified.

**Floor, 3 October 2026.** The automorphism group list of 31.4 is unchanged. The seven-point Jacobi test (32.7) is consistent. Open 32.6 records the three non-search routes and the next size to try.

---

## 33. Supplement, 4 October 2026: a use-case test, Leech quantization from octonions

Experiment: `experiments/leech-quantizer/` (numpy; results in `results.txt`).

**Computation 33.1 (an exact octonionic Leech decoder).** $`2L^3\subseteq\Lambda_{\mathbb O}\subseteq L^3`$, and Wilson's conditions are linear mod $`2L`$. So $`\Lambda_{\mathbb O}`$ is a union of $`4096`$ cosets of $`2L^3`$, indexed by the triples of classes in $`L/2L`$ with equal labels in $`L/Ls`$ and labels in $`L/L\bar s`$ summing to $`0`$. The nearest point is found with:

- $`3\times256`$ exact E8 decodes (one per slot and class);
- a minimum over the $`4096`$ admissible triples.

Checks:

- all decoded points satisfy Wilson's conditions;
- an independent closest-vector search never beat the decoder ($`0`$ of $`150`$);
- the Monte Carlo normalized second moments match the known constants: $`G=0.0717`$ for E8 and $`0.0658`$ for Leech.

**Computation 33.2 (benchmark).** On Gaussian data at equal density, the octonionic Leech quantizer has $`21\%`$ lower mean-squared error than scalar rounding and $`8.3\%`$ lower than E8, the lattice of the QuIP# codebook. It runs at about $`1/280`$ of the E8 decoder's speed per dimension on CPU.

**Assessment.**

- **Prior art.** Leech-lattice quantization of language models is already published, with Golay-based decoders and GPU kernels: arXiv 2603.11021 (March 2026), 2609.02652 and 2609.35465 (September 2026).
- **New here, as far as we can find:** only the octonionic form of the exact decoder. It is simple and certifiably correct, but slower than the Golay-based ones.
- **Open 33.3.** A bounded-distance octonionic decoder needing far fewer than $`768`$ coset decodes, or a GPU kernel, competitive with the published ones.

**Floor, 4 October 2026.** A first use case is tested. The quality gain is real (it is the Leech lattice's), the speed is not yet competitive, and the application area is already occupied.

---

## 34. Supplement, 4 October 2026: a market-gap test, silent data corruption in INT8 AI arithmetic

Experiment: `experiments/sdc-abft/` (numpy; results in `results.txt`). This was a falsifiable one-shot test of a gap found on 4 October by surveying where machine learning currently needs coding theory. The survey found model-weight and KV-cache lattice quantization, code-based watermarking and lattice hashing already occupied.

**The gap.** INT8 tensor-core GEMMs accumulate into INT32 registers with no error correction. The newest fix, SProbe (arXiv 2609.19743), uses Reed–Solomon decoding over 61-bit prime fields. It reports about $`30\%`$ deployed throughput cost, and repair $`4`$–$`22\times`$ slower than recomputation.

**Computation 34.1 (exact checksums with a power-sum decoder).**

- *Syndromes.* Every row and column of $`C=AB`$ carries three: the plain sum (exact), and the sums weighted by $`i+1`$ and $`(i+1)^2`$ modulo $`P=1048573`$. All are precomputed from $`A`$ and $`B`$ at $`O(mk+kn)`$ cost.
- *Decoder.* It peels single faults off rows and columns, accepting $`i`$ only when $`S_1/S_0=i+1`$ and $`S_2=S_0(i+1)^2`$ modulo $`P`$. It declares success only after a full re-verification.
- *Fault injection.* Random bit flips in the INT32 accumulators, $`1000`$ trials per setting:
    - detection was $`100\%`$ for $`1`$ to $`100`$ faults per GEMM, with no false alarms;
    - repair was exact up to $`20`$ faults, and $`99.6\%`$ exact at $`100`$ faults, the rest being flagged for recomputation;
    - there were no silent mis-repairs.
- *Cost.* The extra arithmetic is $`0.29\%`$ of the GEMM at $`N=4096`$, and falls as $`1/N`$.

The test also caught a decoder bug: a wrong repair in an untracked row. The final re-verification now rules that out.

**Assessment.**

- **Technically, the test passes on paper.** Exact checksums beat SProbe's cost by two orders of magnitude in arithmetic. A wall-clock claim needs a fused GPU kernel, which this machine cannot test. Fused online ABFT for GPUs is published at about $`8.9\%`$ (Wu et al. 2023).
- **Not proprietary.** The method is Huang–Abraham ABFT (1984) with a standard power-sum decoder. Any value is engineering (a fused INT8 kernel for inference servers) or credibility (a published comparison), not ownership.
- **Not the framework's own mathematics.** What carried over is the discipline (exact arithmetic, certificates, adversarial testing), not the lattices.

**Floor, 4 October 2026.** Two use cases have now been tested (Supplements 33 and 34). Each confirms the method and finds the area already occupied, or the idea already in the literature.

---

## 35. Supplement, 7 October 2026: prior-art review of Supplements 27–29

A literature review (arXiv and alphaXiv search, the OpenAlex and OpenCitations citation graphs, publisher and author PDFs, talk slides, OEIS, blogs, and German-language queries; through October 2026) asked whether the octonionic construction of Nebe's lattice is already published. The full report is kept outside the repository. Its findings narrow what Supplements 28–29 can claim.

**Finding 35.1 (the second step is Nebe's).** Nebe's Remark 2.7 shows that for any Hermitian $`\mathbb Z[\alpha]`$-lattice $`L`$, the tripling $`L(\alpha L,\beta L,3)`$ is isometric to the Barnes tensor product $`P_b\otimes_{\mathbb Z[\alpha]}L`$. $`\Gamma`$ is the case where $`L`$ is the Leech lattice with the $`\mathrm{SL}_2(25)`$ structure (G. Nebe, J. reine angew. Math. 673 (2012), arXiv:1008.2862; Remark 2.7, §2.1, Table 1).

Nebe–Parker define the tripling as $`L(M,N)=\lbrace(a,b,c): a+b+c\in M;\ a+b,\ a+c\in N\rbrace`$, which is Wilson's shape. They apply it to $`E_8`$ (Example 1.3) and then to Leech, and prove that every extremal tripling of Leech is Nebe's (Math. Comp. 83 (2014), Theorem 1.4). Griess (arXiv:0910.2055) and Corlay et al. (arXiv:2012.06894) state the same $`E_8\to`$ Leech $`\to`$ rank-72 pattern.

So "Wilson's rule applied twice" is Nebe's construction. Theorem 29.4 is that construction realised in octonionic coordinates, not a new construction. Once $`W(\Lambda')`$ has minimum 8, its identification with $`\Gamma`$ needs no classification: Nebe–Parker's Theorem 1.4 gives it.

**Finding 35.2 (the octonionic first step predates Wilson).** Bachoc–Nebe (J. reine angew. Math. 494 (1998)) record Gross's octonionic $`E_8\otimes_{\mathbb Z[\alpha]}P_6\cong\Lambda_{24}`$ and $`\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)=2.A_7`$. Elkies–Gross (IMRN 1996) used $`\beta=\tfrac12(-1+\varepsilon_1+\dots+\varepsilon_7)`$, the same element as $`s`$; this is reported secondhand by Günaydin–Kidambi (arXiv:2209.05004) and Höhn (arXiv:2609.27550). Wilson (J. Group Theory 14 (2011)) writes $`s=\tfrac12(-1+\sqrt{-7})`$. Wilson's $`\Lambda_{\mathbb O}`$ is $`P_b\otimes(E_8,R_s)`$.

**Finding 35.3 (what appears new, graded).**

- **The explicit model.** No source found gives a Leech lattice of octonion triples on which right multiplication by $`s`$ is the $`\mathrm{SL}_2(25)`$ structure, that is, an octonionic model of $`\Gamma`$. This is the contribution of Theorem 29.4.
  - Some octonionic model must exist, because all orthogonal complex structures on $`\mathbb R^{24}`$ are conjugate. So what is new is the explicit model $`\Lambda'`$ (with $`y_1,y_2`$) and its certificate, not the existence of one.
  - Its weight depends on what it explains.
- **28.4, right multiplication (structure no. 8).** This follows from published facts. Wilson (2011) gives $`L_3(2)\times2\cdot A_7`$, of order 846,720, commuting with $`R_s`$, and in Nebe's Table 1 only no. 8 has that order. It is a remark crediting Wilson and Nebe, not a new result.
- **28.4, left multiplication (structure no. 7).** Not in print. It is certified here: `scripts/nebe72_counts.py`, checks 28.2 and 28.4, shows that $`L_s`$ preserves $`\Lambda_{\mathbb O}`$ and that the tensor product has 612,864 norm-6 vectors. This is the most octonion-specific item. The stability now has a written proof (35.6).
- **Computation 29.3 (all nine rows).** An octonionic re-derivation of Hentschel's classification, which used Kneser neighbours and a mass formula. It confirms a known result.
- **29.1–29.2 (the obstruction).** Correct, elementary, and unpublished as stated. It constrains only $`s`$-commuting symmetries of the Leech factor: $`\Gamma`$ itself has automorphisms of order 7 (from $`\mathrm{PSL}_2(7)`$ mixing the slots) and Galois-type symmetries.
  - The published structural reason why only no. 1 works is Coulangeon–Nebe's criterion (arXiv:1201.1832): $`P_b\otimes P_i`$ has norm-6 vectors exactly when $`P_i`$ contains a copy of $`P_b`$.
  - The obstruction's value is explaining why the symmetric octonionic Leech models in print could not reach $`\Gamma`$.

**Correction 35.4 (convention).** This record writes the rule with the pairwise sums in $`Ms`$ and the total in $`M\bar s`$, and cites Wilson 2009 for it; Wilson's preprint has the pairwise sums in $`L\bar s`$ and the total in $`Ls`$.

The two differ by exchanging $`s`$ and $`\bar s`$, that is, by Galois conjugation. Up to isometry this changes nothing: structure no. 1 is Galois-invariant (only nos. 4 and 5 are conjugate), and $`E_8`$ carries one structure. Any write-up must state its convention.

**Correction 35.5 (credit).** The "New" lines of Supplements 28 (Part C) and 29 are superseded by 35.3. The construction scheme is Nebe's (Remark 2.7), Nebe–Parker's (2014) and Griess's (2010). The octonionic $`E_8\to`$ Leech step is Gross's (1996, in Bachoc–Nebe 1998), Elkies–Gross's (1996) and Wilson's (2009, 2011). The classification is Hentschel's (2009), and the table is Nebe's. The record's own share is:
- the explicit octonionic model $`\Lambda'`$;
- the octonionic realisation of structures no. 7 (new) and no. 8 (implicit in the literature);
- the obstruction, as an elementary remark;
- an independent octonionic re-derivation of the nine rows.

**Proposition 35.6 (left multiplication preserves $`\Lambda_{\mathbb O}`$).** $`x\mapsto sx`$, applied in every slot, maps $`\Lambda_{\mathbb O}`$ into itself.

*Proof.* $`sL\subseteq L`$: this is checked on a basis of $`L`$ (a hand proof is Proposition 36.1). Both `scripts/nebe72_extremal.py` and `scripts/nebe72_counts.py` compute $`s\cdot b`$ for each basis vector $`b`$ and stop unless it lies in $`L`$. The flexible law gives $`s(xs)=(sx)s`$, and with $`\bar s=-1-s`$ also $`s(x\bar s)=(sx)\bar s`$. So $`s(Ls)=(sL)s\subseteq Ls`$ and $`s(L\bar s)\subseteq L\bar s`$. For $`(a,b,c)\in\Lambda_{\mathbb O}`$, the entries of $`(sa,sb,sc)`$ lie in $`L`$, the pairwise sums $`s(a+b)`$ lie in $`Ls`$, and the total $`s(a+b+c)`$ lies in $`L\bar s`$. □

*(Found in the referee pass on the two-page note, 8 October 2026.)*

**Note 35.7 (completeness of the short-vector enumeration).** The certificate for 29.4 enumerates short vectors with floating-point pruning and recomputes every norm exactly. Completeness does not rest on the floating point. An even unimodular lattice of rank 24 has theta series $`E_4^3+c\Delta`$, so $`N_4+24N_2=196560`$. Finding 196,560 distinct vectors of norm 4 therefore shows that there are no others and no roots. The same count closes the Leech check in 28.1.

**Floor, 8 October 2026.** Theorem 29.4 stands as certified, now graded as an explicit octonionic model of Nebe's lattice. Stability under $`L_s`$ is proved (35.6). Open:
- an octonionic account of $`\Gamma`$'s 6,218,175,600 minimal vectors, in the way $`3\times240\times(1+16+16\times16)`$ explains Leech's 196,560;
- reading the sources not yet opened: Elkies–Gross (1996) and Gross's "Groups over $`\mathbb Z`$" (1996) in full, Hentschel's thesis, and Wilson's GTM 251 §5.6.12;
- showing a draft to Nebe and Wilson before any posting.

---

## 36. Supplement, 8 October 2026: left and right multiplication by $`s`$

Proposition 35.6 shows that left multiplication $`L_s:x\mapsto sx`$ preserves $`\Lambda_{\mathbb O}`$. Its one computed step is $`sL\subseteq L`$. This supplement does four things:

- **Part A** proves $`sL\subseteq L`$ and $`Ls\subseteq L`$ by hand.
- **Part B** shows how $`L_s`$ and $`R_s`$ are related on $`L`$. They commute. They agree on a rank-2 part and are Galois conjugates on an $`A_6`$.
- **Part C** lifts that to $`\Lambda_{\mathbb O}`$. There is a Barnes lattice on which the two structures agree, and a rank-18 complement on which they are conjugate. So Hentschel–Nebe structure no. 7 is no. 8 with a Galois twist on that complement.
- **Part D** shows that $`L_s`$ does not preserve the extremal model $`\Lambda'`$.

Certificate: `scripts/left_right_split.py` (standard library, exact, about 30 seconds).

### Part A. A hand proof that $`sL\subseteq L`$

Write $`x=(x_\infty;x_0,\dots,x_6)`$ in Wilson's coordinates. Recall that $`L`$ is the set of integer vectors with even coordinate sum together with the vectors in $`(\mathbb Z+\tfrac12)^8`$ with odd coordinate sum. A vector with all coordinates $`\pm\tfrac12`$ has coordinate sum $`4-m`$, where $`m`$ is its number of minus signs. So it lies in $`L`$ exactly when $`m`$ is odd.

**Proposition 36.1.** $`sx\in L`$ and $`xs\in L`$ for every $`x\in L`$.

*Proof.* There are four steps.

1. **Integrality.** $`2s`$ and $`2x`$ are integer vectors, and the multiplication table has structure constants $`\pm1`$. So $`4(sx)=(2s)(2x)\in\mathbb Z^8`$, and $`8(sx)\in2\mathbb Z^8\subseteq L`$.
2. **A split of $`7x`$.** Put $`\sigma=x_0+\cdots+x_6`$ and $`u=i_0+\cdots+i_6=2s+1`$. Then $`7x=y+z`$ with
```math
y=7x_\infty+\sigma u=(7x_\infty+\sigma)+2\sigma s,\qquad z=(0;\,7x_0-\sigma,\dots,7x_6-\sigma).
```
   - $`z`$ is an integer vector with $`z_\infty=0`$ and coordinate sum $`0`$, so $`z\in A_6\subset L`$.
   - $`2\sigma\in\mathbb Z`$. Also $`7x_\infty+\sigma`$ is even. If $`x`$ is integral, it is congruent to the coordinate sum mod 2. If $`x`$ is half-integral, it is the odd coordinate sum plus the odd integer $`6x_\infty`$.
   - So $`y\in\mathbb Z\cdot2+\mathbb Z\cdot s`$.
3. **The products.** $`s\cdot2=2s\in L`$ and $`s\cdot s=-s-2\in L`$. For an imaginary unit $`i_a`$,
```math
s\,i_a=\tfrac12\Big(-1-i_a+\textstyle\sum_{t\ne a}i_ti_a\Big).
```
   The six products $`i_ti_a`$ are $`\pm`$ the six other units, each once. On each of the three lines through $`a`$, one product has sign $`+`$ and the other $`-`$. So $`s\,i_a`$ has all coordinates $`\pm\tfrac12`$ and $`2+3=5`$ minus signs, and it lies in $`L`$. The same count holds for $`i_as`$. Since $`z`$ is an integer combination of $`i_0,\dots,i_6`$, $`sz\in L`$.
4. **Conclusion.** $`7(sx)=sy+sz\in L`$, so $`sx=8(sx)-7(sx)\in L`$. The argument for $`xs`$ is identical. □

This replaces the basis check in the proof of 35.6. That proposition now rests only on the flexible law and Proposition 36.1. $`\bar sL\subseteq L`$ follows, because $`\bar s=-1-s`$.

**Computation 36.2.** All $`128`$ elements $`t=\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$ multiply $`L`$ into $`L`$ on both sides. So the stability is not special to $`s`$. What is special to $`s`$ is the symmetric split of Part B.

### Part B. How $`L_s`$ and $`R_s`$ are related on $`L`$

**Proposition 36.3.** Put $`V_+=\mathbb Q\cdot1+\mathbb Q\cdot s`$ and $`V_-=\{x: x_\infty=0,\ x_0+\cdots+x_6=0\}`$. Then $`\mathbb Q^8=V_+\perp V_-`$, and:

1. $`L_s`$ and $`R_s`$ commute. This is the flexible law $`s(xs)=(sx)s`$.
2. On $`V_+`$, $`sx=xs`$. On $`V_-`$, $`sx=x\bar s`$: the elements of $`V_-`$ are imaginary and orthogonal to $`\mathop{\mathrm{Im}}\nolimits s`$, so they anticommute with it.
3. $`L\cap V_+=\mathbb Z\cdot2+\mathbb Z\cdot s\cong\mathbb Z[\alpha]s`$ and $`L\cap V_-=A_6`$, both of determinant $`7`$. By step 2 of 36.1, $`7L`$ lies in their sum, which has index $`7`$ in $`L`$.
4. Let $`D=L_s-R_s`$, so $`Dx=sx-xs`$. Then $`D=0`$ on $`V_+`$, $`D^2=-7`$ on $`V_-`$, and $`D^3=-7D`$. The split in 36.1 is $`7x=(7x+D^2x)+(-D^2x)`$.
5. Modulo $`2L`$, the four index-16 sublattices $`sL,\ \bar sL,\ Ls,\ L\bar s`$ each have dimension $`4`$. $`sL`$ meets $`Ls`$ in dimension $`1`$ and $`L\bar s`$ in dimension $`3`$. This is the shadow of the $`1+3`$ split over $`\mathbb Z[\alpha]`$ in item 3.

So **left multiplication is right multiplication with the Galois automorphism $`\alpha\mapsto\bar\alpha`$ applied on the $`A_6`$ part.** As Hermitian $`\mathbb Z[\alpha]`$-lattices, $`L\supseteq\mathbb Z[\alpha]s\perp A_6`$ with index $`7`$, and $`A_6`$ has rank $`3`$ over $`\mathbb Z[\alpha]`$. □

**Logged 36.4.** The Weyl group of $`A_6`$ is $`S_7`$, of order $`7!=5040`$. This $`A_6`$ arises because $`s`$ treats the seven imaginary units symmetrically. No further meaning is claimed.

### Part C. The split on $`\Lambda_{\mathbb O}`$

**Computation 36.5.** Let $`\Lambda_+=\Lambda_{\mathbb O}\cap V_+^3`$ and $`\Lambda_-=\Lambda_{\mathbb O}\cap V_-^3`$.

| | rank | determinant | vectors of norm 4 | $`L_s`$ acts as |
|---|--:|--:|--:|---|
| $`\Lambda_+`$ | 6 | $`7^3`$ | 42 | $`R_s`$ |
| $`\Lambda_-`$ | 18 | $`7^3`$ | 5418 | $`R_{\bar s}=-1-R_s`$ |

$`\Lambda_+\perp\Lambda_-`$ has index $`7^3`$ in $`\Lambda_{\mathbb O}`$.

- $`\Lambda_+`$ and $`\sqrt7`$ times its dual have the same counts ($`42`$ of norm $`4`$, $`56`$ of norm $`6`$), consistent with a $`7`$-modular lattice.
- Since $`\Lambda_{\mathbb O}=P_b\otimes_{\mathbb Z[\alpha]}(L,R_s)`$ (Finding 35.2) and $`L\cap V_+=\mathbb Z[\alpha]s`$ is free of rank $`1`$, $`\Lambda_+`$ is $`P_b\otimes\mathbb Z[\alpha]s`$, a copy of the Barnes lattice $`P_b`$.
- $`\Lambda_-`$ is $`P_b\otimes A_6`$.

**Corollary 36.6 (structure no. 7 from no. 8).** On $`\Lambda_{\mathbb O}`$, the left structure $`L_s`$ (Hentschel–Nebe no. 7) equals the right structure $`R_s`$ (no. 8) on the Barnes sublattice $`\Lambda_+`$, and equals its Galois conjugate $`R_{\bar s}`$ on the rank-18 complement $`\Lambda_-`$. $`\Lambda_{\mathbb O}`$ is not the orthogonal sum of the two parts. That the twisted operator still preserves it is exactly Proposition 35.6.

### Part D. The extremal model

**Computation 36.7.** $`L_s`$ does not preserve $`\Lambda'`$ of Theorem 29.4: its matrix on a basis of $`\Lambda'`$ has denominators $`4`$. So $`\Lambda'`$ carries the right structure only, and the left structure is particular to Wilson's lattice.

### Grade and scope

- **Grade.**
  - 36.1 and 36.3 are Propositions. The certificate checks every ingredient.
  - 36.2, 36.5 and 36.7 are Computations.
  - The identification of $`\Lambda_+`$ with $`P_b`$ follows from 35.2. The invariants agree.
  - 36.4 is Logged.
- **Classical.** That $`L_s`$ and $`R_s`$ commute (flexibility), and that left and right multiplication by an octonion differ by conjugation on the orthogonal complement of its complex line, are standard octonion algebra. $`E_8\supseteq A_6\perp(\text{rank }2,\det 7)`$ is a standard sublattice.
- **New here, as far as we know** (not yet searched):
  - the hand proof 36.1;
  - the Barnes/rank-18 split of $`\Lambda_{\mathbb O}`$;
  - its reading of structure no. 7 as no. 8 twisted on $`P_b\otimes A_6`$.
- **Open 36.8.** Identify $`\Lambda_-=P_b\otimes A_6`$: rank 18, determinant $`7^3`$, minimum $`4`$, kissing number $`5418`$. Then see whether the same split explains the norm-6 count $`612864`$ of structure no. 7 from that of no. 8. *(First half closed by Theorem 50.2: $`\Lambda_-\cong\Omega_7(-1)`$, the lattice moved by a symplectic automorphism of order 7 of a K3 surface. The second half is open.)*

**Floor, 8 October 2026.** As in 35, with 35.6 now proved by hand (36.1) and Open 36.8 added.

---

## 37. Supplement, 8 October 2026: from $`s`$ to the Monster

Three questions came up in discussion on 8 October. Does left-versus-right multiplication hide an "$`i`$"? What happens when you step back and forth? Does the $`2{\cdot}A_7`$ of Computation 27.8 sit inside the Monster in a recognisable way? This supplement records the answers that hold up.

- **Part A** finds the octonion $`i`$ inside $`s`$. It also finds the exact angle of the back-and-forth step.
- **Part B** builds $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ from $`s`$ inside $`\mathrm{Co}_0=\mathrm{Aut}(\Lambda_{\mathbb O})`$. It computes the frame shape of every element and follows the fixed-point-free ones to 39 classes of the Monster.

Certificate: `scripts/s_to_monster.py` (standard library, exact, about 20 seconds). The interactive companion is the s-Structure Lab, `tools/s-structure-lab/`.

### Part A. The octonion $`i`$ inside $`s`$

**Proposition 37.1.** Put $`w=i_0+i_1+\cdots+i_6`$.

1. $`w=2s+1`$ and $`w^2=-7`$. So $`u=w/\sqrt7`$ is a unit imaginary octonion, and $`s=\tfrac12(-1+\sqrt7\,u)`$. This is $`\alpha=\tfrac12(-1+\sqrt{-7})`$ with $`i`$ replaced by $`u`$.
2. $`L_w^2=R_w^2=-7`$ on all of $`\mathbb O`$. So left and right multiplication by $`u`$ are both complex structures, both "an $`i`$".
3. On $`V_+=\mathbb Q1+\mathbb Qs`$, $`wx=xw`$: left and right multiplication give the same $`i`$. On $`V_-`$, $`wx=-xw`$: they give opposite $`i`$'s, so $`L_u+R_u=0`$ there.
4. $`\tan(\arg s)=-\sqrt7`$. Here $`\mathop{\mathrm{Re}}\nolimits s=-\tfrac12`$ and $`|\mathop{\mathrm{Im}}\nolimits s|^2=\tfrac74`$.

*Proof.* (1) $`(2s+1)^2=4(s^2+s)+1=-7`$. (2) Alternativity: $`w(wx)=(ww)x`$. (3) Imaginary octonions orthogonal to $`w`$ anticommute with it. (4) Divide the imaginary length by the real part. □

So the $`i`$ is $`u`$ itself, and left and right are two copies of it. Where they cancel, on $`V_-`$, they are $`i`$ and $`-i`$. That is the conjugation of 36.3, not a new $`i`$.

**Proposition 37.2 (the back-and-forth step).** Let $`c(x)=s\,x\,s^{-1}=\tfrac12\,s\,x\,\bar s`$. This is well defined by the flexible law.

1. $`c`$ fixes $`V_+`$ pointwise.
2. On $`V_-`$, $`c`$ is a rotation with $`\langle x,c(x)\rangle=-\tfrac34|x|^2`$, so its angle has cosine $`-\tfrac34`$ (about $`138.59^\circ`$). It equals left multiplication by $`s/\sqrt2`$, applied twice. Half a step is a turn through $`\arg s`$ itself.
3. $`c`$ has infinite order. The cosine $`-\tfrac34`$ is rational but not $`0,\pm\tfrac12,\pm1`$, so by Niven's theorem the angle is not a rational multiple of $`\pi`$. Equivalently, $`s^2/2=-1-s/2`$ is not an algebraic integer.

*Proof.* On $`V_-`$, $`sx=x\bar s`$ (36.3), so $`c(x)=\tfrac12x\bar s^{\,2}`$. The real part of $`\bar s^{\,2}/2`$ is $`-\tfrac34`$. The certificate checks the identity $`\langle x,c(x)\rangle=-\tfrac34|x|^2`$ on a basis of $`V_-`$ and on all pair sums, so it holds for every $`x`$. □

Because $`c`$ has infinite order, it is not a symmetry of $`L`$: every lattice symmetry has finite order. The certificate follows the orbit of $`i_0-i_1`$ for 60 steps; it never returns.

**Logged 37.3.**
- $`e^{\pi u}=-1`$. This is the Euler formula, but it holds for every unit imaginary octonion. It is not special to $`s`$.
- The step angle $`138.59^\circ`$ is $`1.08^\circ`$ from the golden angle $`137.51^\circ`$. Their continued fractions, $`[0;2,1,1,2,16,\dots]`$ and $`[0;2,1,1,1,1,\dots]`$, part at the fifth term.
- $`6!+1=721=7\cdot103`$ is an instance of Wilson's theorem (John Wilson, 1770), $`p\mid(p-1)!+1`$.

No mechanism is claimed for any of these. Not filed: $`110.7^\circ\approx90^\circ+21^\circ`$, which depends on degrees and misses by $`0.3^\circ`$.

### Part B. $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ inside $`\mathrm{Co}_0`$, and the Monster

**Proposition 37.4.** Let $`M\subset\mathbb Z[\alpha]^3`$ be the Barnes lattice of 27.3: $`a\bmod\alpha`$ lies in the repetition code and $`a\bmod\bar\alpha`$ in the even-weight code. Its minimum is $`4`$, with 42 minimal vectors.

1. The $`\mathbb Z[\alpha]`$-isometries of $`M`$ form $`\pm\mathrm{PSL}_2(7)`$, of order 336. The element orders are $`1,2,3,4,6,7,14`$, with counts $`1,43,56,84,56,48,48`$.
2. Each acts on $`L^3`$ through right multiplication by $`\mathbb Z[s]`$, by $`x_i\mapsto\sum_jx_j\,c_{ji}`$ with $`\alpha\mapsto s`$. Each such map preserves $`\Lambda_{\mathbb O}=L\otimes_{\mathbb Z[\alpha]}M`$ isometrically.
3. The $`2{\cdot}A_7`$ of 27.8 acts diagonally and commutes with these maps.

Together they give $`G=\mathrm{PSL}_2(7)\times2{\cdot}A_7`$, of order $`846720`$, inside $`\mathrm{Co}_0`$. This is the $`\mathbb Z[\alpha]`$-automorphism group of Hermitian structure no. 8 in Nebe's table (Supplement 28), now built explicitly.

Its image in $`\mathrm{Co}_1`$ is $`A_7\times L_2(7)`$, of order $`423360`$. That is the order and shape of the index-2 subgroup of $`\mathrm{Co}_1`$'s 17th maximal subgroup $`(A_7\times L_2(7)){:}2`$, of order $`846720`$ (ATLAS; GAP character table library). The identification is expected; conjugacy is proved in 39.3.

*Proof.* Everything is checked exactly on generators:
- isometry and $`\mathbb Z[\alpha]`$-linearity;
- that the images of a $`\mathbb Z`$-basis of $`\Lambda_{\mathbb O}`$ satisfy Wilson's rule;
- that the two actions commute;
- the closures, of 336 and 5040 elements, with their element orders. □

**Computation 37.5 (frame shapes and Monster classes).** The $`846720`$ elements of $`G`$ have exactly 54 distinct frame shapes on $`\Lambda_{\mathbb O}\otimes\mathbb Q`$.

- **Method.** Traces of powers $`p^d\otimes g^d`$ are computed over $`\mathbb Q(\alpha)`$, from the 12 classes of $`\pm\mathrm{PSL}_2(7)`$ and the 16 classes of $`2{\cdot}A_7`$. The 24-dimensional trace formula is cross-checked directly on sample pairs.
- **All 54 are $`\mathrm{Co}_0`$ classes.** Every one is the frame shape of a $`\mathrm{Co}_0`$ class in Duncan–Mack-Crane (2014), Table 1, where all 160 frame shapes are distinct. That is an independent consistency check.
- **39 reach the Monster.** 39 of the shapes are fixed-point-free. That covers $`675559`$ elements, or $`79.8\%`$. For these, Conway–Norton's correspondence (Duncan–Mack-Crane, Table 2) gives $`1/\eta_g`$ as, up to a constant, the McKay–Thompson series of a Monster class. The 39 classes are distinct:

| order | frame shape | elements | $`\mathrm{Co}_0`$ | Monster |
|--:|---|--:|---|---|
| 2 | $`2^{24}/1^{24}`$ | 1 | 2A | 2B |
| 3 | $`3^{12}/1^{12}`$ | 70 | 3A | 3B |
| 4 | $`4^{8}/1^{8}`$ | 42 | 4C | 4C |
| 4 | $`4^{12}/2^{12}`$ | 4620 | 4A | 4D |
| 5 | $`5^{6}/1^{6}`$ | 504 | 5A | 5B |
| 6 | $`1^{12}6^{12}/2^{12}3^{12}`$ | 70 | 6A | 6B |
| 6 | $`2^{6}6^{6}/1^{6}3^{6}`$ | 280 | 6B | 6C |
| 6 | $`3^{4}6^{4}/1^{4}2^{4}`$ | 1470 | 6E | 6D |
| 6 | $`1^{4}6^{8}/2^{8}3^{4}`$ | 1470 | 6F | 6E |
| 6 | $`6^{8}/3^{8}`$ | 19656 | 6D | 6F |
| 7 | $`7^{4}/1^{4}`$ | 17328 | 7A | 7B |
| 8 | $`8^{6}/4^{6}`$ | 80640 | 8A | 8F |
| 10 | $`5^{2}10^{2}/1^{2}2^{2}`$ | 10584 | 10D | 10C |
| 10 | $`1^{6}10^{6}/2^{6}5^{6}`$ | 504 | 10A | 10D |
| 10 | $`1^{2}10^{4}/2^{4}5^{2}`$ | 10584 | 10E | 10E |
| 12 | $`2^{4}3^{4}12^{4}/1^{4}4^{4}6^{4}`$ | 2940 | 12C | 12B |
| 12 | $`4^{2}12^{2}/1^{2}3^{2}`$ | 11760 | 12J | 12E |
| 12 | $`2^{6}12^{6}/4^{6}6^{6}`$ | 9240 | 12A | 12F |
| 12 | $`6^{2}12^{2}/2^{2}4^{2}`$ | 17640 | 12F | 12G |
| 12 | $`1^{4}12^{4}/3^{4}4^{4}`$ | 2940 | 12D | 12H |
| 12 | $`12^{4}/6^{4}`$ | 35280 | 12B | 12J |
| 14 | $`2^{3}14^{3}/1^{3}7^{3}`$ | 18000 | 14B | 14B |
| 14 | $`1^{4}14^{4}/2^{4}7^{4}`$ | 17328 | 14A | 14C |
| 15 | $`15^{2}/3^{2}`$ | 28224 | 15C | 15D |
| 20 | $`2^{2}5^{2}20^{2}/1^{2}4^{2}10^{2}`$ | 21168 | 20C | 20C |
| 20 | $`1^{2}20^{2}/4^{2}5^{2}`$ | 21168 | 20D | 20F |
| 21 | $`7\cdot21/1\cdot3`$ | 13440 | 21B | 21B |
| 21 | $`1^{2}21^{2}/3^{2}7^{2}`$ | 3360 | 21A | 21D |
| 24 | $`24^{2}/12^{2}`$ | 70560 | 24B | 24J |
| 28 | $`4\cdot28/1\cdot7`$ | 30240 | 28C | 28C |
| 28 | $`2^{2}28^{2}/4^{2}14^{2}`$ | 10080 | 28A | 28D |
| 30 | $`3^{2}30^{2}/6^{2}15^{2}`$ | 28224 | 30C | 30E |
| 35 | $`1\cdot35/5\cdot7`$ | 24192 | 35A | 35B |
| 42 | $`2^{2}3^{2}7^{2}42^{2}/1^{2}6^{2}14^{2}21^{2}`$ | 3360 | 42A | 42B |
| 42 | $`6\cdot42/3\cdot21`$ | 40320 | 42C | 42C |
| 42 | $`1\cdot3\cdot14\cdot42/2\cdot6\cdot7\cdot21`$ | 13440 | 42B | 42D |
| 56 | $`4\cdot56/8\cdot28`$ | 60480 | 56AB | 56BC |
| 70 | $`2\cdot5\cdot7\cdot70/1\cdot10\cdot14\cdot35`$ | 24192 | 70A | 70B |
| 84 | $`4\cdot6\cdot14\cdot84/2\cdot12\cdot28\cdot42`$ | 20160 | 84A | 84B |

- **The other 15 have fixed points.** Their $`\mathrm{Co}_0`$ classes are 1A, 2B, 2C, 3B, 3D, 4B, 4G, 6K, 6L, 7B, 12I, 14C, 14D, 21C and 28B. The full list is printed by the certificate.

**Reading.** The Monster classes are reached through the centralizer $`2^{1+24}.\mathrm{Co}_1`$ of a 2B involution, where $`\mathrm{Co}_0`$ elements lift. The statement is about which classes are met, not a new embedding.

Only the primes $`2,3,5,7`$ occur, as they must, since $`|G|=2^{7}3^{3}5\cdot7^{2}`$. The Monster primes $`17,19,29,31,41,47,59,71`$ do not divide $`|\mathrm{Co}_0|`$ at all, so no element of the Leech lattice's group can reach them. The 71 of 37.6 lies beyond this route.

**Identity 37.6 (cited arithmetic used in the discussion).**
- $`196883=47\cdot59\cdot71`$.
- $`196884=300+196560+24`$. This is the weight-2 space of the moonshine module built from the Leech lattice (Frenkel–Lepowsky–Meurman 1988). The 196560 is the minimal-vector count of 28.1.
- The shells of $`L`$ with $`|x|^2=2n`$ have $`240\,\sigma_3(n)`$ vectors. Their Dirichlet series is $`240\,\zeta(s)\zeta(s-3)`$.
- The Leech counts are $`\tfrac{65520}{691}(\sigma_{11}(n)-\tau(n))`$. This gives $`0,196560,16773120`$ for $`n=1,2,3`$.
- Cited, not computed here: since $`71`$ divides $`|\mathbb M|`$ exactly once and $`71\mid196883`$, the 196883-dimensional character has 71-defect zero. So an element of order 71 splits that space into $`2773=47\cdot59`$ copies of its regular representation. In each copy, $`70=\varphi(71)`$ directions rotate.

### Grade and scope

- **Grade.**
  - 37.1, 37.2 and 37.4 are Propositions, certified.
  - 37.5 is a Computation, certified. The $`\mathrm{Co}_0`$ and Monster class labels are Cited from Duncan–Mack-Crane, Tables 1 and 2 (transcribed into the certificate), and from Conway–Norton.
  - 37.3 is Logged.
  - 37.6 is Identity / Cited.
- **Not new.** The group $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ as $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ of structure no. 8 is Nebe's. $`(A_7\times L_2(7)){:}2`$ is a known maximal subgroup of $`\mathrm{Co}_1`$. The frame-shape-to-Monster correspondence is Conway–Norton's and Queen's, tabulated by Duncan–Mack-Crane.
- **New here, as far as we know** (not yet searched):
  - building this subgroup from Wilson's $`s`$ alone, in octonions;
  - its complete class census against the $`\mathrm{Co}_0`$ and Monster tables;
  - the exact step angle $`\cos=-\tfrac34`$.
- **Open 37.7.**
  1. *(Closed by 38.3.)* Find the $`{:}2`$: an isometry of $`\Lambda_{\mathbb O}`$ that normalizes $`G`$ and exchanges $`s`$ with $`\bar s`$ (a Galois-semilinear map). That would complete $`(A_7\times L_2(7)){:}2`$, and it should connect with the left/right twist of Supplement 36.
  2. *(Closed by 39.3.)* Prove that $`G/\{\pm1\}`$ is conjugate to the derived subgroup of that maximal subgroup.
  3. *(Closed by 39.6–39.9.)* Certify the Lab observations of 37.8.

**Logged 37.8 (Lab observations; certified in 39.6–39.9).** These come from the s-Structure Lab (`tools/s-structure-lab/`, whose arithmetic test reproduces 196560, 1008000, 612864, 0 and the 1026 operators of 28.4).
1. Among all $`256^3`$ slot-wise left or right multiplications by the 128 elements $`\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$, only $`R_s`$ and $`R_{\bar s}`$ preserve $`\Lambda'`$. Both give Nebe row 1.
2. Diagonal $`L_t`$ preserves $`\Lambda_{\mathbb O}`$ for exactly 16 of the 128 values of $`t`$: those whose minus-sign pattern is a word of the $`[7,4]`$ Hamming code. Diagonal $`R_t`$ preserves it only for $`t=s,\bar s`$.
3. The norm-6 counts split over the 4095 non-zero classes as follows:
   - $`R_s`$: $`2625\times384`$, and $`1470`$ classes contribute $`0`$;
   - $`L_s`$: $`7\times3072+196\times768+1960\times192+1344\times48`$, and $`588`$ classes contribute $`0`$.

   This is data for Open 36.8.
4. In the code map of 27.3 at length 4, 8 of the 67 codes give rootless even unimodular lattices of rank 32. These are the repetition code, the even-weight code, and one class of 6 two-dimensional codes; all have 146880 vectors of norm 4. Compare with Quebbemann (1984) before any claim.

**Floor, 8 October 2026.** As in 36, with Open 37.7 added. Brocard $`n\ge8`$ and Open Problems 105A, 110 and 111 are unchanged.

---

## 38. Supplement, 8 October 2026: the Galois twist, and $`(A_7\times L_2(7)){:}2`$

Open 37.7(1) asked for a symmetry of $`\Lambda_{\mathbb O}`$ that normalizes $`G=\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ and exchanges $`s`$ with $`\bar s`$. It exists, and it is an involution with a short formula. Together with $`G`$ it gives a subgroup of $`\mathrm{Co}_0`$ whose image in $`\mathrm{Co}_1`$ has the order and shape of the maximal subgroup $`(A_7\times L_2(7)){:}2`$. The new coset reaches seven more Monster classes.

Certificate: `scripts/s_twist.py` (standard library, exact, about one minute).

**Proposition 38.1 (the twist on $`L`$).** Let $`\rho_s(x)=x-\langle x,s\rangle s`$ be the reflection in $`s`$, and let $`\pi`$ fix the real unit and send $`i_t\mapsto i_{-t}`$ (indices mod 7). Put $`\tau=\pi\circ\rho_s`$: reflect, then reverse the indices. Then:

1. $`\tau`$ is an isometry of $`L`$ with $`\tau^2=1`$.
2. $`\tau(xs)=\tau(x)\,\bar s`$ for all $`x`$: it turns right multiplication by $`s`$ into right multiplication by $`\bar s`$.
3. $`\tau(s)=-s`$ and $`\tau(1)=1+\tfrac12s`$, so $`\tau`$ is not an algebra map.

In coordinates, $`4\tau`$ is the integer matrix with first row $`(3,1,1,1,1,1,1,1)`$. Its other rows are $`1`$ in the real position, $`3`$ in position $`-t`$ and $`-1`$ elsewhere.

The maps $`\tau g`$, for $`g\in2{\cdot}A_7`$, are exactly the 5040 isometries of $`L`$ that turn $`R_s`$ into $`R_{\bar s}`$. If $`\tau'`$ is another, then $`\tau^{-1}\tau'`$ commutes with $`R_s`$, so it lies in $`2{\cdot}A_7`$ by 27.8.

Neither $`\pi`$ nor $`\tau`$ respects the multiplication. $`\pi`$ carries the Fano lines $`\{t,t+1,t+3\}`$ to the complementary plane $`\{t,t+2,t+3\}`$. Plain conjugation $`x\mapsto\bar x`$ does not preserve $`L`$ at all, because it flips the parity of the number of minus signs. $`\tau`$ is the replacement that does.

**Proposition 38.2 (the twist on the Barnes lattice).** Put $`\kappa(a)=\bar a\,C`$ with
```math
C=\begin{pmatrix}1&0&0\\0&\alpha/2&\alpha/2\\0&\alpha/2&-\alpha/2\end{pmatrix}.
```
Then $`\kappa`$ is a conjugate-linear isometry of $`M`$, so $`h(\kappa a,\kappa b)=\overline{h(a,b)}`$. It permutes the 42 minimal vectors and satisfies $`\kappa^2=1`$. The 336 maps $`\kappa p`$, for $`p\in\pm\mathrm{PSL}_2(7)`$, are its coset.

**Proposition 38.3 (the involution $`\sigma`$).** Define
```math
\sigma(x,y,z)=\Big(\tau x,\ \tfrac12(\tau y+\tau z)\,s,\ \tfrac12(\tau y-\tau z)\,s\Big),
```
which is $`\kappa\otimes\tau`$ on $`\Lambda_{\mathbb O}=L\otimes_{\mathbb Z[\alpha]}M`$.

1. $`\sigma`$ maps $`\Lambda_{\mathbb O}`$ onto itself isometrically, and $`\sigma^2=1`$.
2. $`\sigma R_s=R_{\bar s}\sigma`$: it carries Hermitian structure no. 8 to its Galois conjugate.
3. $`\sigma`$ normalizes $`G`$. Conjugation by $`\sigma`$ sends $`p\mapsto\kappa p\kappa`$ on the $`\mathrm{PSL}_2(7)`$ side and $`g\mapsto\tau g\tau`$ on the $`2{\cdot}A_7`$ side. It acts by an outer automorphism on each factor: an element of order 7 has a non-real $`\mathbb Q(\alpha)`$-trace $`t`$, and its conjugate has trace $`\bar t`$, so the two are not conjugate in $`G`$.
4. So $`H=G\rtimes\langle\sigma\rangle=(\mathrm{PSL}_2(7)\times2{\cdot}A_7){:}2`$ has order $`1693440`$ and lies in $`\mathrm{Co}_0`$. Its image in $`\mathrm{Co}_1`$ has order $`846720`$ and the shape $`(A_7\times L_2(7)){:}2`$ of $`\mathrm{Co}_1`$'s 17th maximal subgroup (ATLAS; GAP character table library), and is conjugate to it (39.3).
5. $`\sigma`$ itself has frame shape $`2^{12}`$, which is $`\mathrm{Co}_0`$ class 2D.

*Proof.* Every item is checked exactly. The certificate checks the basis images against Wilson's rule, the Gram matrix, and $`\sigma^2`$ on a basis. It checks normalization on all 336 and all 5040 elements, and computes the traces exactly. □

This answers Open 37.7(1). The Galois twist $`\alpha\mapsto\bar\alpha`$ appeared in 36.6 only on the rank-18 part $`\Lambda_-`$, where left multiplication equals $`R_{\bar s}`$. Here it is realized globally, by a symmetry of the whole lattice. $`\sigma`$ does not preserve $`\Lambda'`$: denominators $`2`$ appear.

**Computation 38.4 (the new coset).** The coset $`\sigma G`$ has $`846720`$ elements with 18 frame shapes.
- **All in the table.** Every one of the 18 is a $`\mathrm{Co}_0`$ frame shape in Duncan–Mack-Crane, Table 1.
- **Classes used.** $`G`$ has 8 twisted conjugacy classes on the $`\mathrm{PSL}_2(7)`$ side (sizes $`28,28,42,42,42,42,56,56`$) and 10 on the $`2{\cdot}A_7`$ side (sizes $`42,210,420,420,420,504,504,840,840,840`$).
- **Element orders.** Every element of the coset has even order, between 2 and 60.

| order | frame shape | elements | $`\mathrm{Co}_0`$ | Monster |
|--:|---|--:|---|---|
| 2 | $`2^{12}`$ | 5880 | 2D | |
| 4 | $`4^{12}/2^{12}`$ | 1176 | 4A | 4D |
| 6 | $`2^{3}6^{3}`$ | 47040 | 6O | |
| 6 | $`6^{4}`$ | 105840 | 6P | |
| 8 | $`8^{4}/2^{4}`$ | 3528 | 8B | **8D** |
| 8 | $`2^{4}8^{4}/4^{4}`$ | 17640 | 8C | |
| 8 | $`8^{6}/4^{6}`$ | 11760 | 8A | 8F |
| 8 | $`4^{2}8^{2}`$ | 35280 | 8I | |
| 12 | $`2^{6}12^{6}/4^{6}6^{6}`$ | 23520 | 12A | 12F |
| 12 | $`12^{4}/6^{4}`$ | 49392 | 12B | 12J |
| 20 | $`2^{3}20^{3}/4^{3}10^{3}`$ | 28224 | 20A | **20E** |
| 24 | $`24^{2}/12^{2}`$ | 70560 | 24B | 24J |
| 24 | $`2\cdot6\cdot8\cdot24/4\cdot12`$ | 141120 | 24H | |
| 24 | $`2^{2}24^{2}/6^{2}8^{2}`$ | 70560 | 24C | **24H** |
| 24 | $`12\cdot24/4\cdot8`$ | 70560 | 24G | **24G** |
| 24 | $`4^{3}24^{3}/8^{3}12^{3}`$ | 23520 | 24A | **24F** |
| 40 | $`2\cdot40/8\cdot10`$ | 84672 | 40AB | **40CD** |
| 60 | $`6\cdot60/12\cdot30`$ | 56448 | 60B | **60F** |

Twelve of the shapes are fixed-point-free. Seven of their Monster classes, in bold, are not reached by $`G`$: 8D, 20E, 24F, 24G, 24H, 40CD and 60F. So $`H`$ reaches **46** Monster classes in all. The Monster labels come from Table 2 of the same paper, by the Conway–Norton correspondence, as in 37.5.

### Grade and scope

- **Grade.** 38.1–38.3 are Propositions, certified. 38.4 is a Computation, certified; the class labels are Cited.
- **Not new.** $`(A_7\times L_2(7)){:}2`$ is a maximal subgroup of $`\mathrm{Co}_1`$ (ATLAS). That structure no. 8 is Galois self-conjugate is in Nebe 2012: §2.1 gives the conjugating isometry, and the paragraph after Remark 2.2 says so (Credit note 40.5).
- **New here, as far as we know** (not yet searched):
  - the explicit octonionic involution $`\sigma`$ (reflect in $`s`$, reverse the indices, mix slots 2 and 3 through $`s/2`$);
  - the complete frame-shape census of the coset;
  - that the twist of 36.6 is realized by a symmetry of $`\Lambda_{\mathbb O}`$.
- **Open 38.5.**
  1. *(Closed by 39.3.)* Prove that $`H/\{\pm1\}`$ is conjugate to the ATLAS maximal subgroup. Order and shape agree; a class-fusion comparison would settle it.
  2. *(Closed by 39.4.)* Find the analogous twist for $`\Lambda'`$, which carries both $`R_s`$ and $`R_{\bar s}`$ (Logged 37.8(1)).
  3. *(Closed by 39.6–39.9.)* Certify the Lab observations of 37.8.

**Floor, 8 October 2026.** Open 37.7(1) is closed by 38.3. Opens 37.7(2–3) carry over as 38.5(1, 3).

---

## 39. Supplement, 9 October 2026: the maximal subgroup, the twist of $`\Lambda'`$, and the Lab certified

This supplement closes all three items of Open 38.5.

- **Part A.** $`H/\{\pm1\}`$ is conjugate to the maximal subgroup $`(A_7\times L_2(7)){:}2`$ of $`\mathrm{Co}_1`$. The proof rests on two exact centralizer counts and three cited facts.
- **Part B.** The Leech lattice $`\Lambda'`$, which carries the extremal structure, has its own Galois twist $`\sigma'`$. It normalizes Nebe's $`\mathrm{SL}_2(25)`$, and the image in $`\mathrm{Co}_1`$ is $`\mathrm{P\Sigma L}_2(25)`$. The frame shapes there reach three Monster classes that $`H`$ misses: 10B, 13B and 26B.
- **Part C.** Every Lab observation of 37.8 is now certified. The code map of 27.3 also gets a root criterion that holds at every length.

Certificates (standard library, exact):
- `scripts/co1_maximal.py` covers 39.1–39.4 and takes about 75 seconds.
- `scripts/lab_certify.py` covers 39.6–39.10 and takes about 35 seconds.

The frame shapes of 39.5 come from `research/nebe72/lambda_prime_frames.py`, which uses numpy and is not in CI. It rebuilds the group from the certified generators.

### Part A. $`H/\{\pm1\}`$ is the maximal subgroup

Write $`\bar g`$ for the image of $`g`$ in $`\mathrm{Co}_1=\mathrm{Co}_0/\{\pm1\}`$. Suppose $`g`$ has odd order $`m`$. Then $`-g`$ has order $`2m`$, so no element of $`\mathrm{Co}_0`$ conjugates $`g`$ to $`-g`$. Hence $`C_{\mathrm{Co}_1}(\bar g)=C_{\mathrm{Co}_0}(g)/\{\pm1\}`$.

**Computation 39.1 (the centralizer of a 7A element).** Let $`x`$ be an element of order 7 in the $`\mathrm{PSL}_2(7)`$ factor of $`G`$. Its frame shape is $`7^4/1^4`$, which is $`\mathrm{Co}_0`$ class 7A. Exactly $`35280`$ automorphisms of $`\Lambda_{\mathbb O}`$ commute with $`x`$. That is the order of $`\langle x\rangle\times2{\cdot}A_7`$, so
```math
C_{\mathrm{Co}_0}(x)=\langle x\rangle\times2{\cdot}A_7,\qquad C_{\mathrm{Co}_1}(\bar x)=\langle\bar x\rangle\times A_7\quad(\text{order }17640).
```

**Computation 39.2 (the centralizer of a 7B element).** Let $`z`$ be an element of order 7 in $`2{\cdot}A_7`$. Its frame shape is $`1^37^3`$, which is $`\mathrm{Co}_0`$ class 7B. Exactly $`2352`$ automorphisms of $`\Lambda_{\mathbb O}`$ commute with $`z`$.
- The ones we can name already account for all of them. $`\pm\mathrm{PSL}_2(7)`$ (order 336) commutes with $`z`$, and $`z`$ has a centralizer of order 14 in $`2{\cdot}A_7`$. The two meet in $`\pm1`$, giving $`336\cdot14/2=2352`$.
- So $`C_{\mathrm{Co}_1}(\bar z)=\langle\bar z\rangle\times L_2(7)`$, of order $`1176`$. That is too small to contain an $`A_7`$.

*Method (both counts).* An automorphism that commutes with $`x`$ is determined by where it sends a few minimal vectors whose $`x`$-orbits span $`\mathbb Q^{24}`$. Four vectors suffice for $`x`$, six for $`z`$.
- The images must be minimal vectors with the same inner products against every $`x`$-translate. Call such a tuple of images admissible.
- Different automorphisms give different admissible tuples, so the number of admissible tuples is an upper bound for $`|C(x)|`$. The known subgroup $`K\le C(x)`$ is a lower bound.
- To cut the work, $`K`$ acts on the candidates for the first vector: 6720 for $`x`$, 588 for $`z`$, each in two $`K`$-orbits. The certificate counts admissible tuples for one first vector per orbit and multiplies by the orbit size. This needs $`K\le C(x)\cap\mathrm{Aut}(\Lambda_{\mathbb O})`$, which the certificate checks generator by generator.

Both totals equal $`|K|`$, so $`K`$ is the whole centralizer. The certificate also checks the 196560 minimal vectors, both frame shapes, and the closures of orders 5040 and 336.

**Theorem 39.3.** The group $`H/\{\pm1\}=(\mathrm{PSL}_2(7)\times2{\cdot}A_7){:}2/\{\pm1\}`$ of Supplement 38 is conjugate in $`\mathrm{Co}_1`$ to the maximal subgroup $`(A_7\times L_2(7)){:}2`$.

Cited inputs:
- (i) $`\mathrm{Co}_1`$ has exactly two classes of elements of order 7 (ATLAS; also the $`\mathrm{Co}_1`$ column of Duncan–Mack-Crane, Table 1, as transcribed in `s_to_monster.py`).
- (ii) $`\mathrm{Co}_1`$ has a maximal subgroup $`M\cong(A_7\times L_2(7)){:}2`$, of order $`846720`$, in which $`A_7\times L_2(7)`$ is a direct product of index 2 (R. A. Wilson, *The maximal subgroups of Conway's group $`\mathrm{Co}_1`$*, J. Algebra 85 (1983); ATLAS).
- (iii) $`\mathrm{Co}_1`$ is simple (Conway 1969).

*Proof.*
1. $`\bar x`$ and $`\bar z`$ have centralizers of orders 17640 and 1176 (39.1, 39.2), so they are not conjugate. By (i) they represent the two classes of elements of order 7.
   Let $`y\in M`$ have order 7 in the $`L_2(7)`$ factor. It commutes with the $`A_7`$ factor, so $`|C_{\mathrm{Co}_1}(y)|\ge7\cdot2520>1176`$. So $`y`$ is not conjugate to $`\bar z`$, and it is conjugate to $`\bar x`$. Replace $`M`$ by a conjugate so that $`y=\bar x`$.
2. The $`A_7`$ factor of $`M`$ now lies in $`C_{\mathrm{Co}_1}(\bar x)=\langle\bar x\rangle\times A_7`$ (39.1). A simple group of order 2520 inside $`C_7\times A_7`$ projects trivially to $`C_7`$, so it is the $`A_7`$ factor. Call it $`A`$. It is the image of the $`2{\cdot}A_7`$ of 27.8.
3. $`A`$ is normal in $`M`$. Indeed $`A_7\times L_2(7)`$ has index 2 in $`M`$, so it is normal. Its factors are non-isomorphic simple groups, so $`A`$ is its only normal subgroup of order 2520. So $`A`$ is characteristic in it, hence normal in $`M`$.
   So $`M\le N_{\mathrm{Co}_1}(A)`$. By (iii) this normalizer is a proper subgroup. By maximality, $`M=N_{\mathrm{Co}_1}(A)`$.
4. $`H`$ normalizes $`2{\cdot}A_7`$. In $`G`$ it is a direct factor, and $`\sigma`$ acts on it by $`g\mapsto\tau g\tau`$ (38.3, checked on all 5040 elements). So $`H/\{\pm1\}\le N_{\mathrm{Co}_1}(A)=M`$. Both groups have order $`846720`$, so they are equal. □

This closes Open 38.5(1), which was Open 37.7(2). The two classes of order 7 are now explicit inside $`H`$:
- $`C(7A)=7\times A_7`$, with the $`A_7`$ from 27.8;
- $`C(7B)=7\times L_2(7)`$, with the $`L_2(7)`$ from the Barnes lattice.

The orders $`17640`$ and $`1176`$ are computed here, not cited.

### Part B. The twist of $`\Lambda'`$

**Proposition 39.4.** Let $`\Lambda'`$ be the Leech lattice of Theorem 29.4, which carries the extremal structure (Nebe no. 1). Let $`R_s`$ and $`R_{\bar s}`$ act on it slot by slot.
1. Two explicit automorphisms of $`\Lambda'`$ commute with $`R_s`$. Together they generate a group of order $`15600=|\mathrm{SL}_2(25)|`$ that contains $`-1`$. Nebe's Table 1 gives $`\mathrm{SL}_2(25)`$ as the full $`\mathbb Z[\alpha]`$-automorphism group of structure no. 1, so this is all of it. ("All of it" is Cited.)
2. An explicit automorphism $`\sigma'`$ of $`\Lambda'`$ satisfies $`\sigma'^2=1`$ and $`\sigma'R_s=R_{\bar s}\sigma'`$, and it normalizes that group.
3. So $`\langle\mathrm{SL}_2(25),\sigma'\rangle=\mathrm{SL}_2(25){:}2`$ has order $`31200`$ in $`\mathrm{Co}_0`$. Its image in $`\mathrm{Co}_1`$ has order $`15600`$ and contains $`L_2(25)`$ with index 2. Computation 39.5 identifies this image as $`\mathrm{P\Sigma L}_2(25)`$.

*How $`\sigma'`$ was found.* A backtrack over images of minimal vectors, with $`R_{\bar s}`$ in place of $`R_s`$ on the target side.
- At each level the search took the vector with the fewest admissible images (Plesken–Souvignier ordering).
- The candidate counts were $`196560`$, then $`7`$, then $`1`$ at every later level. The first complete branch gave the map in about 7 seconds.
- An involution was then chosen from its coset.

Unlike $`\sigma`$ on $`\Lambda_{\mathbb O}`$ (38.3), $`\sigma'`$ has no short octonion formula yet. It is an integer matrix in the basis of $`\Lambda'`$. $`\sigma`$ itself does not preserve $`\Lambda'`$ (38.3).

This closes Open 38.5(2). It also explains Logged 37.8(1): $`R_s`$ and $`R_{\bar s}`$ give the same structure, no. 1, because $`\sigma'`$ carries one to the other.

**Computation 39.5 (frame shapes on $`\Lambda'`$).** The group and its twisted coset, element by element. This uses numpy and is not in CI; traces are exact integers, and it takes 6 seconds.

The element orders of the group are those of $`\mathrm{SL}_2(25)`$:

| order | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 13 | 24 | 26 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| elements | 1 | 1 | 650 | 650 | 624 | 650 | 1300 | 624 | 1300 | 3600 | 2600 | 3600 |

The table below has 21 rows but only 18 distinct frame shapes, because $`4^{12}/2^{12}`$, $`8^6/4^6`$ and $`12^4/6^4`$ occur in both parts. All 18 are $`\mathrm{Co}_0`$ frame shapes in Duncan–Mack-Crane, Table 1.

| part | order | frame shape | elements | $`\mathrm{Co}_0`$ | $`\mathrm{Co}_1`$ | Monster |
|---|--:|---|--:|---|---|---|
| $`\mathrm{SL}_2(25)`$ | 1 | $`1^{24}`$ | 1 | 1A | 1A | |
| | 2 | $`2^{24}/1^{24}`$ | 1 | 2A | 1A | 2B |
| | 3 | $`3^{8}`$ | 650 | 3D | 3D | |
| | 4 | $`4^{12}/2^{12}`$ | 650 | 4A | 2B | 4D |
| | 5 | $`1^{4}5^{4}`$ | 312 | 5B | 5B | |
| | 5 | $`5^{6}/1^{6}`$ | 312 | 5A | 5A | 5B |
| | 6 | $`6^{8}/3^{8}`$ | 650 | 6D | 3D | 6F |
| | 8 | $`8^{6}/4^{6}`$ | 1300 | 8A | 4E | 8F |
| | 10 | $`1^{6}10^{6}/2^{6}5^{6}`$ | 312 | 10A | 5A | 10D |
| | 10 | $`2^{4}10^{4}/1^{4}5^{4}`$ | 312 | 10B | 5B | **10B** |
| | 12 | $`12^{4}/6^{4}`$ | 1300 | 12B | 6H | 12J |
| | 13 | $`13^{2}/1^{2}`$ | 3600 | 13A | 13A | **13B** |
| | 24 | $`24^{2}/12^{2}`$ | 2600 | 24B | 12L | 24J |
| | 26 | $`1^{2}26^{2}/2^{2}13^{2}`$ | 3600 | 26A | 13A | **26B** |
| $`\sigma'\,\mathrm{SL}_2(25)`$ | 2 | $`2^{12}`$ | 130 | 2D | 2C | |
| | 4 | $`4^{12}/2^{12}`$ | 130 | 4A | 2B | 4D |
| | 6 | $`6^{4}`$ | 2600 | 6P | 6I | |
| | 8 | $`8^{6}/4^{6}`$ | 3900 | 8A | 4E | 8F |
| | 10 | $`2^{2}10^{2}`$ | 3120 | 10J | 10F | |
| | 12 | $`12^{4}/6^{4}`$ | 2600 | 12B | 6H | 12J |
| | 20 | $`2^{3}20^{3}/4^{3}10^{3}`$ | 3120 | 20A | 10B | 20E |

Twelve Monster classes are reached. Three of them, in bold, are not reached by $`H`$: 10B, 13B and 26B. Together the two structures reach **49** Monster classes.

**The image in $`\mathrm{Co}_1`$ is $`\mathrm{P\Sigma L}_2(25)`$.** Call the image $`X`$. It contains $`L=L_2(25)`$ with index 2.
- In $`\mathrm{Co}_1`$ the coset has 7800 elements: 130 of order 2, 1950 of order 4, 2600 of order 6 and 3120 of order 10. An element $`g`$ maps to an element of order $`m/2`$ when $`g^{m/2}=-1`$, as for $`4^{12}/2^{12}`$, $`8^6/4^6`$, $`12^4/6^4`$ and $`2^320^3/4^310^3`$.
- If $`X`$ were $`L\times2`$, the coset would contain elements of order 26. It does not, so $`C_X(L)=1`$ and $`X`$ embeds in $`\mathrm{Aut}(L)=\mathrm{P\Gamma L}_2(25)`$. That leaves three candidates.
- Their outer cosets have orders as follows (`research/nebe72/l2_25_cosets.py`, standard library):
  - $`\mathrm{PGL}_2(25)`$: orders 2, 8, 24, 26;
  - the third group $`L_2(25).2_3`$: orders 4, 8, 12, with no involutions;
  - $`\mathrm{P\Sigma L}_2(25)`$: exactly $`130,1950,2600,3120`$ of orders $`2,4,6,10`$.

So $`X=\mathrm{P\Sigma L}_2(25)`$. Up to inner automorphisms, $`\sigma'`$ acts on $`\mathrm{SL}_2(25)`$ as the field automorphism $`a\mapsto a^5`$, which is what a Galois twist should do.

A direct check agrees. Conjugation by $`\sigma'`$ preserves traces on $`\Lambda'`$. The two classes of elements of order 5 have different traces, $`4`$ ($`1^45^4`$) and $`-6`$ ($`5^6/1^6`$), so $`\sigma'`$ cannot swap them, as the diagonal automorphism would.

**Reading.** $`|H|`$ involves only the primes $`2,3,5,7`$, and $`\mathrm{SL}_2(25)`$ brings in $`13`$. Of the primes dividing $`|\mathrm{Co}_0|=2^{22}3^95^47^2\cdot11\cdot13\cdot23`$, only $`11`$ and $`23`$ have not appeared yet. As in 37.5, this is a statement about which Monster classes are met, not a new embedding.

### Part C. The Lab observations, certified

**Computation 39.6 (Logged 37.8(1), and the count of 28.4).** Each slot takes left or right multiplication by one of the 128 elements $`t=\tfrac12(-1\pm i_0\pm\cdots\pm i_6)`$, giving $`256^3`$ operators.
- Exactly $`1026`$ of them preserve $`\Lambda_{\mathbb O}`$. In 1024 of these every slot is a left multiplication; the other 2 are $`R_s`$ and $`R_{\bar s}`$ in every slot.
- Exactly 2 preserve $`\Lambda'`$: $`R_s`$ and $`R_{\bar s}`$.

The count $`1026=1024+2`$ of 28.4, and its split into left and right, were numpy exploration until now; they are now in CI. That all 1024 left-handed operators give structure no. 7 is still certified only for $`L_s`$ (28.3, 39.8).

**Computation 39.7 (Logged 37.8(2)).** Take the same $`t`$ in all three slots.
- Diagonal $`L_t`$ preserves $`\Lambda_{\mathbb O}`$ for exactly 16 values of $`t`$: those whose minus-sign pattern is a word of the $`[7,4]`$ Hamming code. Its words are $`0`$; the seven Fano lines $`\{t,t+1,t+3\}`$ (weight 3); their complements (weight 4); and the all-ones word.
- Diagonal $`R_t`$ preserves $`\Lambda_{\mathbb O}`$ only for $`t=s`$ and $`t=\bar s`$.

**Computation 39.8 (Logged 37.8(3)).** Norm-6 counts of the Barnes product, taken over the 4095 non-zero classes of $`\Lambda_{\mathbb O}/\Lambda_{\mathbb O}A`$:
- $`R_s`$: $`2625\times384=1008000`$, and 1470 classes contribute $`0`$;
- $`L_s`$: $`7\times3072+196\times768+1960\times192+1344\times48=612864`$, and 588 classes contribute $`0`$.

Each minimal vector is labelled by its class mod $`\Lambda_{\mathbb O}A`$ (12 functionals mod 2) and its class mod $`\Lambda_{\mathbb O}\bar A`$ (12 more). Each non-zero class mod $`\Lambda_{\mathbb O}A`$ holds 48 minimal vectors, and the zero class holds none. The count for a class is computed from the second labels of its vectors. This is data for Open 36.8.

**Computation 39.9 (Logged 37.8(4)).** The code map $`\Lambda(C)`$ of 27.3 at length 4. The 67 binary codes of length 4 fall into 16 classes under permutations of the coordinates. Vectors of norm 2:

| $`\dim C`$ | codes per class | roots |
|--:|---|---|
| 0 | 1 | 960 |
| 1 | 1 (repetition), 4, 4, 6 | **0**, 240, 960, 960 |
| 2 | 3, 4, 4, 6, 6, 12 | 960, 240, 240, **0**, 960, 960 |
| 3 | 1 (even weight), 4, 4, 6 | **0**, 240, 960, 960 |
| 4 | 1 | 960 |

Exactly 8 codes, in 3 classes, give lattices without roots:
- the repetition code;
- the even-weight code;
- the six two-dimensional codes with one word of weight 2 and two of weight 3.

Each of these lattices has $`146880`$ vectors of norm 4.

*Method.* The lattice conditions are linear in the labels $`(x_i\bmod s,\ x_i\bmod\bar s)`$. So the theta series up to norm 4 is a character sum over $`(L/Ls\times L/L\bar s)^4`$, taken from the shells of $`L`$ up to $`|x|^2=8`$. The certificate also checks that every lattice has no vectors of norm 1 or 3.

The number 146880 is forced. A rank-32 even unimodular lattice without roots has minimum 4, which is extremal, and its theta series is then determined because weight-16 modular forms form a 2-dimensional space (Cited: Conway–Sloane, SPLAG, ch. 7).

**Proposition 39.10 (the code map at every length).** For every binary code $`C\subseteq\mathbb F_2^n`$:
1. $`\Lambda(C)`$ is even unimodular of rank $`8n`$.
2. $`\Lambda(C)\cong\Lambda(C^\perp)`$.
3. $`\Lambda(C)`$ has vectors of norm 2 if and only if $`C`$ or $`C^\perp`$ contains a word of weight 1, or $`C\cap C^\perp`$ contains a word of weight 2.
4. $`\Lambda(C)`$ always contains $`(2r,0,\dots,0)`$ for a root $`r`$, which has norm 4. So a rootless $`\Lambda(C)`$ has minimum exactly 4. Hence $`\Lambda(C)`$ is extremal exactly when $`n\le2`$, or $`3\le n\le5`$ and it is rootless. It is never extremal for $`n\ge6`$.

*Proof.*
1. **Index.** By 27.2 the label map $`x\mapsto(x\bmod s,\ x\bmod\bar s)`$ sends $`L`$ onto $`\mathbb F_2^4\times\mathbb F_2^4`$ with kernel $`2L`$. With $`k=\dim C`$, the two conditions have codimension $`4(n-k)`$ and $`4k`$, so $`[L^n:\Lambda(C)]=2^{4n}`$. Under $`N=\tfrac12\sum|x_i|^2`$, $`L^n`$ has determinant $`2^{-8n}`$, so $`\Lambda(C)`$ has determinant $`1`$ once it is integral.
   - **Evenness.** $`|x|^2\bmod4`$ depends only on $`x\bmod2L`$, since $`|x+2y|^2=|x|^2+4\langle x,y\rangle+4|y|^2`$. It vanishes on $`Ls`$ and on $`L\bar s`$, since $`|ys|^2=2|y|^2`$ and $`|y|^2`$ is even. So $`q(x)=\tfrac12|x|^2\bmod2`$ is a quadratic form on $`L/2L`$ that vanishes on both summands of 27.2. Hence $`q(u,v)=b(u,v)`$, a bilinear pairing of the two labels.
   - For $`x\in\Lambda(C)`$, write $`u=\sum_jc_j\otimes a_j`$ with $`c_j\in C`$, and $`v=\sum_kd_k\otimes b_k`$ with $`d_k\in C^\perp`$. Then $`\sum_iq(x_i)=\sum_{j,k}(c_j\cdot d_k)\,b(a_j,b_k)=0`$. So $`N(x)`$ is even, and integrality follows by polarization.
2. $`\tau`$, applied slot by slot, is an isometry of $`L^n`$ with $`\tau(Ls)=L\bar s`$ (38.1). It exchanges the two conditions.
3. A vector of norm 2 has $`\sum|x_i|^2=4`$. There are two cases.
   - **One slot with $`|x_i|^2=4`$.** If $`x_i\in Ls`$, its label is $`(0,v)`$ with $`v\ne0`$, and the condition needs $`e_i\in C^\perp`$. If $`x_i\in L\bar s`$, it needs $`e_i\in C`$. Otherwise it needs both, which is impossible. Vectors of the first two kinds exist ($`ys`$ and $`y\bar s`$ for a root $`y`$), so this case occurs exactly when $`C`$ or $`C^\perp`$ has a word of weight 1.
   - **Roots $`r,r'`$ in slots $`i,j`$.** Roots lie in neither $`Ls`$ nor $`L\bar s`$, whose minima are 4, so both labels are non-zero in both slots. If the labels mod $`s`$ differ, they are linearly independent, and the condition forces $`e_i,e_j\in C`$; the same holds mod $`\bar s`$. With no words of weight 1, the labels must agree in both slots. Then $`r\equiv r'\pmod{2L}`$, so $`r'=\pm r`$, and the conditions say exactly $`e_i+e_j\in C\cap C^\perp`$.
4. $`2r\in2L`$ has label $`(0,0)`$ and $`N=\tfrac12\cdot8=4`$. The extremal minimum for rank $`8n`$ is $`2\lfloor8n/24\rfloor+2`$. This is 2 for $`n\le2`$, where every even lattice reaches it. It is 4 for $`n=3,4,5`$, and at least 6 for $`n\ge6`$. □

**Checks.** At length 3, item 3 leaves only the repetition and even-weight codes, matching 27.5. At length 4 the certificate checks that the criterion picks out exactly the 3 rootless classes of 39.9.

**Consequences.**
- By item 2, $`\Lambda(\text{rep}_4)\cong\Lambda(\text{even}_4)`$. The six two-dimensional codes form one class that is closed under $`C\mapsto C^\perp`$. So the eight rootless lattices of 39.9 fall into at most two isometry classes.
- The repetition code passes item 3 for every $`n\ge3`$. So $`\Lambda(\text{rep}_n)`$ is rootless and even unimodular of rank $`8n`$ for all $`n\ge3`$; $`n=3`$ is Wilson's Leech lattice.
- Every $`\Lambda(C)`$ carries the diagonal $`2{\cdot}A_7`$, which commutes with $`R_s`$, and the permutation automorphisms of $`C`$.

### Grade and scope

- **Grade.**
  - 39.1 and 39.2 are Computations, certified.
  - 39.3 is a Theorem. Its cited inputs are (i) and (ii).
  - 39.4 is a Proposition, certified. That the group is all of $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ is Cited from Nebe.
  - 39.5 is a Computation (exploration, not in CI), and so is the identification of the image as $`\mathrm{P\Sigma L}_2(25)`$. The class labels are Cited.
  - 39.6–39.9 are Computations, certified. Logged 37.8 is promoted.
  - 39.10 is a Proposition, proved by hand; the length-4 instance is certified.
- **Not new.**
  - $`(A_7\times L_2(7)){:}2`$, its maximality and the centralizers of 7A and 7B are in Wilson (1983) and the ATLAS.
  - $`\mathrm{SL}_2(25)`$ for structure no. 1 is Nebe's.
  - That $`\Lambda(C)`$ is even unimodular is Quebbemann's construction (1984) in this language.
  - The theta series of an extremal rank-32 lattice is classical.
- **New here, as far as we know** (not yet searched):
  - the conjugacy proof from two exact centralizer counts in the octonionic model;
  - the explicit twist $`\sigma'`$ of $`\Lambda'`$. A conjugating isometry is Nebe's (2012, §2.1), and she notes the extension is split for the rank-72 $`\Gamma_1`$. That one can be chosen as an involution on the Leech lattice is shown here (Credit note 40.5);
  - the frame-shape census of $`\mathrm{SL}_2(25){:}2`$ on $`\Lambda'`$, the three Monster classes it adds, and $`\mathrm{P\Sigma L}_2(25)`$ as the image of the twist;
  - the root criterion 39.10(3) as stated. It may well be folklore and must be searched before any claim.
- **Open 39.11.**
  1. Are $`\Lambda(\text{rep}_4)`$ and the lattice of the two-dimensional class isometric? Place them among the known extremal rank-32 lattices: Quebbemann 1984, and King 2003 (more than $`10^7`$ classes).
  2. *(Formula found in 40.2: $`\sigma'`$ is complex conjugation.)* Find a short formula for $`\sigma'`$, like 38.3's for $`\sigma`$. Put 39.5 in CI; it needs a faster exact way to get element orders than 24×24 matrix powers in pure Python.
  3. *(Closed in the negative by 49.4: no $`\mathbb Z[\alpha]`$-structure reaches them.)* Prime 11 and 23: find an $`s`$-structure whose automorphisms reach them.

**Floor, 9 October 2026.** Open 38.5 is closed: item 1 by 39.3, item 2 by 39.4, item 3 by 39.6–39.9. Logged 37.8 is certified. Open 36.8, Brocard $`n\ge8`$, and Open Problems 105A, 110 and 111 are unchanged.

---


## 40. Supplement, 9 October 2026: the twists are complex conjugation

Open 39.11(2) asked for a short formula for $`\sigma'`$. Here it is: in the right coordinates, $`\sigma'`$ is complex conjugation, and so is $`\sigma`$.

Both lattices have the same shape: a real form $`\sqrt2\,D_{12}^+`$, tensored with $`\mathbb Z[\alpha]`$ and glued at the prime $`\sqrt{-7}`$ by a self-dual code of length 12 over $`\mathbb F_7`$. The whole Hermitian structure sits in that code.
- Wilson's $`\Lambda_{\mathbb O}`$ (structure no. 8) and the extremal $`\Lambda'`$ (no. 1) differ only in their codes, and in one sign of the glue of $`D_{12}^\pm`$.
- A third code, the Paley-type double circulant, gives no. 9.

Certificate: `scripts/twist_codes.py` (standard library, exact, about 40 seconds).

### Part A. The general shape

Throughout, $`\alpha=\tfrac12(-1+\sqrt{-7})`$ acts as $`x\mapsto xs`$, and $`w=1+2\alpha=\sqrt{-7}`$, which is right multiplication by $`i_0+\cdots+i_6`$ (37.1). Write $`b`$ for the integral form, which is the trace of the Hermitian form.

**Theorem 40.1 (twisted Hermitian lattices are codes over $`\mathbb F_7`$).** Let $`\Lambda`$ be a $`\mathbb Z[\alpha]`$-lattice whose form $`b`$ is even unimodular of rank 24. Let $`c`$ be an isometry of $`\Lambda`$ with $`c^2=1`$ and $`c\,\alpha=\bar\alpha\,c`$ (a *twist*). Put $`F=\Lambda^c`$, the fixed lattice. An isometry of pairs $`(\Lambda,c)\to(\Lambda',c')`$ means a $`\mathbb Z[\alpha]`$-linear isometry carrying $`c`$ to $`c'`$.

1. $`E=(F,\tfrac12b)`$ is a unimodular lattice of rank 12.
2. $`C=\{u\bmod 7F:\ u\in F,\ w^{-1}u\in\Lambda\}`$ is a self-dual code in $`F/7F\cong\mathbb F_7^{12}`$ for the form $`b\bmod7`$ (equivalently $`\tfrac12b`$). In $`D_{12}`$ coordinates this is the standard dot product, since $`E\otimes\mathbb Z_7=\mathbb Z_7^{12}`$.
3. $`\Lambda=F\otimes\mathbb Z[\alpha]+w^{-1}F_C`$, where $`F_C`$ is the preimage of $`C`$ in $`F`$. Writing each $`x\in\Lambda\otimes\mathbb Q`$ as $`x=f+g\alpha`$ with $`f,g\in F\otimes\mathbb Q`$,
```math
c(f+g\alpha)=f+g\bar\alpha,\qquad\text{that is,}\qquad c(f+g\,s)=f+g\,\bar s .
```
4. Conversely, take any unimodular $`E`$ of rank 12, odd or even, and any self-dual $`C\subset E/7E`$. Then $`\Lambda(E,C)=E\otimes\mathbb Z[\alpha]+w^{-1}E_C`$ is even unimodular, and complex conjugation preserves it. Two pairs $`(\Lambda,c)`$ are isometric exactly when their pairs $`(E,C)`$ are: restrict an isometry to the fixed lattices, or extend one $`\mathbb Z[\alpha]`$-linearly.
5. If $`\Lambda`$ is a Leech lattice, then $`E\cong D_{12}^+`$. Every twist has frame shape $`2^{12}`$, which is $`\mathrm{Co}_0`$ class 2D (label Cited, Duncan–Mack-Crane, Table 1).

*Proof.* Compare both sides of 3 one prime at a time.
- **At 2.** The prime 2 splits: $`\mathbb Z_2[\alpha]=\mathbb Z_2e\times\mathbb Z_2\bar e`$.
  - The summands $`e\Lambda`$ and $`\bar e\Lambda`$ are isotropic, since $`b(ex,ey)=b(x,\bar e e y)=0`$. Because $`\Lambda`$ is unimodular, $`b`$ pairs them perfectly.
  - $`c`$ carries $`e\Lambda`$ onto $`\bar e\Lambda`$, so $`F_2=\{y+cy:\ y\in e\Lambda_2\}`$, and $`\tfrac12b(y+cy,y'+cy')=b(y,cy')`$. That is a perfect pairing, so $`E_2`$ is unimodular.
  - Also $`e(y+cy)=y`$, so $`F_2\otimes\mathbb Z_2[\alpha]=\Lambda_2`$.
- **At an odd prime $`p`$.** $`\Lambda_p=\Lambda_p^+\oplus\Lambda_p^-`$, the eigenspaces of $`c`$, and both are unimodular. $`w`$ anticommutes with $`c`$, so $`w\Lambda^+\subseteq\Lambda^-`$ and $`w\Lambda^-\subseteq\Lambda^+`$.
  - **For $`p\ne7`$,** $`w`$ is a unit, so $`\Lambda^-=wF_p`$ and $`\Lambda_p=F_p\otimes\mathbb Z_p[\alpha]`$. Also $`F_C\otimes\mathbb Z_p=F_p`$, since $`[F:F_C]`$ is a power of 7. So the right side of 3 agrees with $`\Lambda`$ at $`p`$, and likewise at 2.
  - **For $`p=7`$,** $`wF_7\subseteq\Lambda^-\subseteq w^{-1}F_7`$. So $`\Lambda^-=w^{-1}F_C`$ with $`7F\subseteq F_C\subseteq F`$. Since $`b(w^{-1}u,w^{-1}u')=b(u,u')/7`$, unimodularity of $`\Lambda^-`$ says exactly that $`C=F_C/7F`$ is self-dual.

The same local computation, read backwards, shows that $`\Lambda(E,C)`$ in 4 is unimodular. It is even even when $`E`$ is odd, as $`D_{12}^+`$ is: $`b(x,x)=2b(y,z)`$ for $`x=y+z`$ with $`y\in e\Lambda_2`$, $`z\in\bar e\Lambda_2`$.

For 5: a vector of norm 1 in $`E`$ is a root of $`\Lambda`$. The unimodular lattices of rank 12 are $`\mathbb Z^{12}`$, $`E_8\oplus\mathbb Z^4`$ and $`D_{12}^+`$ (Cited: Conway–Sloane, SPLAG, Table 16.7), and only $`D_{12}^+`$ has no vectors of norm 1. The eigenvalues of $`c`$ are $`\pm1`$, each 12 times, so its frame shape is $`(x^2-1)^{12}`$, which is $`2^{12}`$. □

So any twist is complex conjugation over its own real form. The content is in which real form, and which code.

### Part B. The three codes

Index the 12 coordinates by two copies of $`\{\infty,0,1,2,3,4\}`$, and write each code as $`C=[\,I_6\mid M\,]`$ over $`\mathbb F_7`$. The real form is $`E=D_{12}\cup(D_{12}+g)`$, with glue $`g=\tfrac12(1,\dots,1,\pm1)`$.

| code | $`M`$ | glue | lattice | structure |
|---|---|---|---|---|
| $`C_1`$ | bordered circulant: corner $`0`$, border $`2`$, circulant row $`(-1,1,-2,3,-1)`$ | $`+`$ | $`\Lambda'`$ (29.4) | no. 1, $`\mathrm{SL}_2(25)`$, extremal |
| $`C_8`$ | negacirculant with first row $`(3,-1,-3,-3,-2,3)`$ | $`-`$ | Wilson's $`\Lambda_{\mathbb O}`$ | no. 8, $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$ |
| $`C_9`$ | $`2S_6`$, with $`S_6`$ the Paley conference matrix of order 6 | $`+`$ | (new model) | no. 9, $`2.J_2.2`$ |

**Computation 40.2 ($`\sigma'`$ is complex conjugation).**
- The fixed lattice of $`\sigma'`$ in $`\Lambda'`$ has 12 mutually orthogonal vectors of norm 8, the $`2e_i`$ of $`D_{12}^+`$. They give a map $`\Lambda'\to\Lambda(D_{12}^+,C_1)`$. That they are orthogonal of norm 8 follows from the certified isometry.
- The certificate checks that this map is onto and isometric, and carries $`x\mapsto xs`$ to multiplication by $`\alpha`$ and $`\sigma'`$ to complex conjugation.
- So on $`\Lambda'`$, $`\sigma'(f+g\,s)=f+g\,\bar s`$, with $`f,g`$ in the span of those 12 vectors.

**Computation 40.3 ($`\sigma`$ is complex conjugation).** In the same way, the fixed lattice of $`\sigma`$ (38.3) gives an isometry $`\Lambda_{\mathbb O}\to\Lambda(D_{12}^-,C_8)`$. It carries $`R_s`$ to $`\alpha`$ and $`\sigma`$ to complex conjugation.

So the long formula of 38.3, $`\sigma(x,y,z)=(\tau x,\tfrac12(\tau y+\tau z)s,\tfrac12(\tau y-\tau z)s)`$, is complex conjugation written in octonion coordinates.

**Computation 40.4 (the codes and their lattices, from scratch).** The certificate builds each $`\Lambda(E,C)`$ from the code alone.
- **Lattices.** Each is even unimodular, with no roots and $`196560`$ minimal vectors, so each is a Leech lattice. The norm-6 counts of the Barnes product (Lemma 28.1) are $`0`$, $`1008000`$ and $`2419200`$: Nebe's nos. 1, 8 and 9.
- **Codes.** All three are self-dual $`[12,6,6]`$ codes with the same weight distribution, beginning $`1+432y^6+2160y^7+\cdots`$. They are still pairwise inequivalent, because the weight-6 supports cover pairs of coordinates differently (16/20, 16/18 and 14/18/20 times).
- **Symmetries.** Each code is invariant under a group of signed permutations with an even number of sign changes, which therefore preserves $`D_{12}^\pm`$:
  - $`C_1`$: order 120, with one involution. It acts on the 12 coordinates as $`A_5`$ on the cosets of $`C_5`$, so the coordinates are the vertices of an icosahedron and the group is the binary icosahedral group $`\mathrm{SL}_2(5)`$.
  - $`C_8`$: order 144.
  - $`C_9`$: order 480.

  By 40.1(4), the $`\mathbb Z[\alpha]`$-linear symmetries of each structure that commute with its twist are exactly the isometries of $`E`$ that preserve $`C`$. For $`D_{12}^\pm`$, these are the even signed permutations.
  - **Certified:** these groups are contained in those symmetry groups.
  - **Exploration** (`research/nebe72/code_auts.py`, not in CI): the groups are equal to them, with orders 120, 144 and 480.
  - **Consistency:** $`846720/5880=144`$, the order of $`G`$ over the number of twists of type 2D in 38.4. Likewise $`15600/130=120`$ from 39.5.

**Reading.**
- **The icosahedron.** The symmetry group of $`C_1`$ has order 120, its only involution is $`-1`$, and its permutation image has order 60 and is transitive with point stabilizer $`C_5`$.
  - A group of order 60 with more than one Sylow 5-subgroup is $`A_5`$, and a double cover of $`A_5`$ with a unique involution is $`\mathrm{SL}_2(5)`$, the binary icosahedral group.
  - $`A_5`$ acting on the cosets of $`C_5`$ is $`A_5`$ on the 12 vertices of an icosahedron.
  - The six antipodal pairs are the pairs of coordinates covered 20 times by weight-6 supports (certified): $`A_\infty B_\infty`$ and $`A_iB_{i+1}`$. So each block is one end of each of the six axes.
  - This matches 39.5 (exploration): the twist acts on $`\mathrm{SL}_2(25)`$ as the field automorphism, up to inner automorphisms, and its fixed points are, up to conjugacy, $`\mathrm{SL}_2(5)`$.
- **Nebe's extremal lattice.** $`P_b`$ is projective over $`\mathbb Z[\alpha]`$, so tensoring 40.2 gives $`\Gamma=P_b\otimes\Lambda'\cong (D_{12}^+\otimes P_b)+w^{-1}(E_{C_1}\otimes P_b)`$. This is not separately certified. Its gluing code is three copies of $`C_1`$, so it adds nothing new at 7. The extremality of $`\Gamma`$ comes from the prime 2, through $`P_b`$.
- **The parallel with $`\mathbb Z[\omega]`$.** The same proof works over $`\mathbb Z[\omega]`$, where 2 is inert, with $`\sqrt{-3}`$ and $`\mathbb F_3`$ in place of $`\sqrt{-7}`$ and $`\mathbb F_7`$. In both rings it is rootlessness that forces the real form $`D_{12}^+`$: a real form with vectors of norm 1 puts roots into the lattice.
  - An exploration check, not in CI, shows that $`\Lambda(D_{12}^+,[I\mid S_6])`$ over $`\mathbb Z[\omega]`$, built from the ternary Golay code, is a Leech lattice. With glue $`D_{12}^-`$ it has roots.
  - So $`C_9=[I\mid 2S_6]`$ is the exact $`\mathbb F_7`$ analogue of the ternary Golay code $`[I\mid S_6]`$.

### Grade and scope

- **Grade.**
  - 40.1 is a Theorem, proved by hand. The list of unimodular lattices of rank 12 is Cited.
  - 40.2–40.4 are Computations, certified. The structure numbers come from Nebe's Table 1 (Cited), as in 28 and 29.
  - That the code groups are the full automorphism groups is exploration here; it is certified in 41.1.
- **Not new.**
  - Describing a lattice by a real form and a discriminant code is standard. Theorem 40.1 is Galois descent plus the gluing of the two eigenlattices of an involution, and is probably folklore. We have not found it stated for $`\mathbb Z[\alpha]`$.
  - Code constructions of the complex Leech lattice over $`\mathbb Z[\omega]`$ are classical. Hentschel, Krieg and Nebe (arXiv:0903.4334) classify the $`\mathbb Z[\omega]`$-structures.
  - The self-dual codes over $`\mathbb F_7`$ up to length 12 are classified (Harada–Östergård, Discrete Math. 256 (2002)), so $`C_1`$, $`C_8`$ and $`C_9`$ are in that list.
  - Nebe's table and the structure groups are hers and Hentschel's.
  - **Credit note 40.5.** Nebe (2012, §2.1, and the paragraph after Remark 2.2) gives an isometry onto the Galois conjugate for every structure except nos. 4 and 5, and notes that for the rank-72 $`\Gamma_1`$ the extension is split. So the existence of Galois-conjugating isometries for nos. 1 and 8 is hers. That they can be chosen as involutions on the Leech lattice is 38.3 and 39.4, and 41.4 does this for all seven structures. 40.2–40.3 give their explicit form. The "New here" lists of 38 and 39 are read with this credit.
- **New here, as far as we know** (still to be checked against Harada–Östergård and the literature on $`\mathbb Q(\sqrt{-7})`$):
  - which three codes give Nebe's nos. 1, 8 and 9, with the glue sign of $`D_{12}^\pm`$;
  - that $`C_1`$, the code of the extremal structure, has binary icosahedral symmetry;
  - the explicit isometries from the octonionic lattices to these models, under which $`\sigma'`$ and $`\sigma`$ become complex conjugation. This last point is 40.1 applied to two concrete lattices.
- **Closes.** The formula part of Open 39.11(2); putting 39.5 in CI is still open. It also partly answers Open 29.5: in $`\Lambda(D_{12}^+,C_1)`$ the subgroup $`\mathrm{SL}_2(5)`$ of $`\mathrm{SL}_2(25)`$ is visible as signed permutations, though the rest of $`\mathrm{SL}_2(25)`$ is not.
- **Open 40.6.**
  1. *(Closed by 41.4: all seven Galois-invariant structures do; no. 7 has two classes of twists, 392 twists in all.)* Which of Nebe's structures admit a twist that is an involution? Nebe's isometries $`Y_i`$ exist for nos. 1, 2, 3, 6, 7, 8 and 9, but not for nos. 4 and 5. Nos. 1, 8 and 9 have involutions (40.2–40.4). For nos. 2, 3, 6 and 7, decide whether the coset $`Y_i\,\mathrm{Aut}_{\mathbb Z[\alpha]}`$ contains one. Equivalently, run through the Harada–Östergård classes on $`D_{12}^+`$ and $`D_{12}^-`$, and identify each rootless $`\Lambda(E,C)`$.
  2. Search the literature for code constructions at $`\sqrt{-7}`$.
  3. Carried forward: Open 39.11(1) on the two rank-32 lattices, and 39.11(3) on the primes 11 and 23.

**Floor, 9 October 2026.** The formula part of Open 39.11(2) is closed by 40.2. Credit note 40.5 is added. The rest is as in 39.

---


## 41. Supplement, 10 October 2026: every twistable Hermitian Leech lattice, and all its twists

Open 40.6(1) asked which of Nebe's nine Hermitian structures on the Leech lattice admit a twist that is an involution. By Theorem 40.1, such a structure with its twist is a pair $`(E,C)`$, with $`E=D_{12}^\pm`$ and $`C`$ a self-dual code of length 12 over $`\mathbb F_7`$. So the question becomes a finite one about codes, and this supplement settles it.
- **All of them.** Every Galois-invariant structure (nos. 1, 2, 3, 6, 7, 8, 9) has an involutive twist. Nos. 4 and 5 cannot have one.
- **Exactly eight.** Up to isometry there are exactly 8 twisted Hermitian Leech lattices: one for each structure, except no. 7, which has two.

Certificate: `scripts/twisted_structures.py` (standard library, exact, about three minutes). Exploration code: `research/nebe72/f7codes/`.

### Part A. The codes

**Computation 41.1 (self-dual codes of length 12 over $`\mathbb F_7`$).** Under signed permutations, the self-dual $`[12,6]`$ codes over $`\mathbb F_7`$ fall into exactly **64** classes.
- **Completeness, by the mass formula.** There are $`2\prod_{i=1}^{5}(7^i+1)=11110598963200`$ self-dual codes. Summing $`1/|\mathrm{Aut}(C)|`$ over the 64 listed codes gives exactly $`11110598963200/(2^{12}\,12!)=9863813/1741824`$. So no class is missing.
- **Automorphism groups.** The certificate computes each group by backtracking (orbit and stabilizer along a base) and checks it against nauty in exploration. The orders run from 2 to 82944. The largest is $`C_4\oplus C_4\oplus C_4`$, three copies of the unique code of length 4, with $`24^3\cdot3!`$ automorphisms.
- **Distinct classes.** Invariants separate 62 of the 64 codes. For the remaining pair, an exhaustive search finds no signed permutation between them.
- **How they were found** (exploration). Uniform random sampling of 5551 codes found 62 classes. The hit counts of the small-group classes match $`1/|\mathrm{Aut}|`$, and a few large-group classes were hit by luck. Codes built to have a prescribed symmetry found the last two, of orders 82944 and 504. Completeness rests on the mass formula, not on the search.

The classification itself is not new (Harada–Östergård 2002 classify these codes up to length 12). The count of 64 is to be compared with theirs.

### Part B. Which lattices have roots

**Proposition 41.2 (root criterion).** Let $`E=D_{12}^\pm`$ and let $`C\subset\mathbb F_7^{12}`$ be self-dual. Reduce $`E\subset\tfrac12\mathbb Z^{12}`$ mod 7 with $`\tfrac12\mapsto4`$. Then $`\Lambda(E,C)`$ has a vector of norm 2 exactly when some $`t\in E`$ with $`t\bmod7\in C`$ satisfies one of:
1. $`|t|^2=7`$. These $`t`$ have two entries $`\pm\tfrac32`$ and ten entries $`\pm\tfrac12`$.
2. $`|t|^2=14`$ and $`t\equiv r \pmod{2E}`$ for a root $`r`$ of $`E`$. These are the integer vectors of shapes $`(3,2,1)`$, $`(2,2,2,1,1)`$ and $`(2,1^{10})`$.

*Proof.* Write $`x=e_1+e_2\alpha+w^{-1}u`$ as $`p+wq`$ with $`p,q\in E\otimes\mathbb Q`$. Then $`b(x,x)=2(|p|^2+7|q|^2)`$.
- Put $`t=7e_2-2u`$. Then $`q=t/14`$, $`t\bmod7\in C`$, and $`p`$ runs over $`t/2+E`$.
- A root needs $`|p|^2+|t|^2/28=1`$. Since $`C`$ is isotropic, $`|t|^2\in\{0,7,14,21,28\}`$.
- Since $`2p\in t+2E\subset E`$ and $`|2p|^2=4-|t|^2/7`$, the case $`|t|^2=14`$ makes $`2p`$ a root $`r`$ with $`t\equiv r\pmod{2E}`$.
- $`E`$ has no vectors of norm 1. That rules out $`|t|^2=0`$ ($`p\in E`$ of norm 1) and $`|t|^2=21`$ ($`2p`$ of norm 1).
- For $`|t|^2=28`$, $`p=0`$ forces $`t\in2E`$, so $`t=2t'`$ with $`|t'|^2=7`$ and $`t'\bmod7\in C`$. That is case 1. □

In each case the certificate builds the root explicitly. Case 1 gives $`x=w^{-1}t`$. Case 2 gives $`x=\tfrac12(r-t)-t\alpha-4w^{-1}t`$. The certificate then checks each root's membership and norm directly, so the conclusions do not depend on this proof.

**Computation 41.3.** Of the 128 lattices $`\Lambda(D_{12}^\pm,C)`$, 120 contain an explicit root. The other 8 are Leech lattices (196560 minimal vectors, no roots, certified by enumeration).

**Weights.** Exactly 8 of the 64 classes have minimum distance 6 (certified).
- The six of these with 432 words of weight 6 are precisely the codes of nos. 1, 2, 3, 6, 8 and 9.
- The two with 480 words of weight 6 give no Leech lattice.
- The code of no. 7 has minimum distance 4, with 18 words of weight 4.

### Part C. The eight twisted Hermitian Leech lattices

**Theorem 41.4.** Up to isometry of pairs (Theorem 40.1(4)), the twisted Hermitian $`\mathbb Z[\alpha]`$-structures on the Leech lattice are exactly these eight:

| Nebe no. | $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$ | code $`C`$ (form $`[I_6\mid M]`$) | $`E`$ | $`\lvert\mathrm{Aut}(C)\rvert`$ | twists in the coset |
|--:|---|---|---|--:|--:|
| 1 | $`\mathrm{SL}_2(25)`$ | bordered circulant $`0;2;(-1,1,-2,3,-1)`$ (40.2) | $`D_{12}^+`$ | 120 | 130 |
| 2 | $`2.A_6\times D_8`$ | listed in the certificate | $`D_{12}^+`$ | 48 | 120 |
| 3 | $`\mathrm{SL}_2(13).2`$ | negacirculant $`(3,2,3,-1,2,0)`$ | $`D_{12}^-`$ | 24 | 182 |
| 6 | soluble, order $`2^93^3`$ | negacirculant $`(3,2,-2,-1,-3,0)`$ | $`D_{12}^-`$ | 96 | 144 |
| 7 | $`\pm\mathrm{PSL}_2(7)\times(C_7{:}C_3)`$ | one code, minimum distance 4, both glues | $`D_{12}^+`$, $`D_{12}^-`$ | 36, 36 | 196 + 196 |
| 8 | $`\mathrm{PSL}_2(7)\times2.A_7`$ | negacirculant $`(3,-1,-3,-3,-2,3)`$ (40.3) | $`D_{12}^-`$ | 144 | 5880 |
| 9 | $`2.J_2.2`$ | Paley $`[I\mid2S_6]`$ (40.4) | $`D_{12}^+`$ | 480 | 5040 |

- **Identification.** Each row is identified by the norm-6 count of its Barnes product: $`0`$, $`40320`$, $`104832`$, $`354816`$, $`612864`$, $`1008000`$ and $`2419200`$. These are Nebe's Table 1, Cited, and they are exactly the counts of the seven Galois-invariant structures.
- **Distinct pairs.**
  - The eight pairs are pairwise non-isometric.
  - The automorphism groups of all seven codes involve only even numbers of sign changes, so each $`(D_{12}^+,C)`$ differs from $`(D_{12}^-,C)`$.
  - The two twists of no. 7 come from one code with the two glues.
- **The readable forms.** The certificate checks that the five forms in the table are carried onto its listed codes by signed permutations of the right sign parity.

*Proof.* By Theorem 40.1, pairs (structure, twist) correspond to pairs $`(E,C)`$ with $`\Lambda(E,C)`$ free of roots. The rank-12 real form is $`D_{12}^\pm`$ (40.1(5)), and $`\mathrm{Aut}(D_{12}^\pm)`$ is the group of signed permutations with an even number of sign changes. So up to isometry the pairs are (a class of 41.1, a glue sign), counted once if the class has an automorphism with an odd number of sign changes. Computation 41.3 leaves eight pairs, from seven code classes, and none of the seven has such an automorphism. □

**Reading.**
- **The extension splits everywhere.** Nebe (2012) gives the conjugating isometries $`Y_i`$ in §2.1. In the paragraph after Remark 2.2 she notes that the extension is split for the extremal $`\Gamma_1`$, the rank-72 lattice. Theorem 41.4 shows that the extension of $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\Lambda_i)`$ by the Galois automorphism is split for **all seven** structures, already on the Leech lattice.
  - The rank-72 statement follows for all seven too. The Barnes lattice has the antilinear involution $`\kappa`$ of 38.2, so $`\kappa\otimes c`$ is an involution of $`\Gamma_i=P_b\otimes\Lambda_i`$ that normalizes $`1\otimes\mathrm{Aut}_{\mathbb Z[\alpha]}(\Lambda_i)`$.
- **Counting twists.** The twists in the coset fall into $`\mathrm{Aut}_{\mathbb Z[\alpha]}`$-conjugacy classes, one for each isometry class of pairs. A class has $`|\mathrm{Aut}_{\mathbb Z[\alpha]}|/|C(c)|`$ elements.
  - $`C(c)\cong\mathrm{Aut}(E,C)`$ by 40.1(4). This equals $`\mathrm{Aut}(C)`$ because no code here has an automorphism with an odd number of sign changes.
  - So the last column counts all the involutions in the coset, using Nebe's group orders (Cited). For no. 7 that is 392.
  - For nos. 1 and 8 it agrees with the counts computed directly in 39.5 (exploration) and 38.4 (certified).
- **No. 7 is the exception twice over.** It is the only structure with two twist classes, and its code is the only one that is not near-MDS, with 18 words of weight 4. The others all share the weight distribution $`1+432y^6+2160y^7+\cdots`$.
- **Identity 41.6 (5040 = 7!, observed by D. F.).** No. 9 has exactly $`2419200/480=5040=7!`$ twists. The other counts factor as follows:
  - $`130=2\cdot5\cdot13`$;
  - $`120=5!`$;
  - $`182=2\cdot7\cdot13`$;
  - $`144=12^2`$;
  - $`196=14^2`$ for each of the two classes of no. 7;
  - $`5880=2^3\cdot3\cdot5\cdot7^2`$.

  Each count is an index: the order of the structure's symmetry group divided by the order of the centralizer of one twist.
  - **The centralizer for no. 9.** It has order 480. Its derived subgroup is $`2\times A_5`$, so modulo $`\pm1`$ it is $`A_5`$ extended by a Klein four-group, of order 240 (computed from the code, exploration). The icosahedral $`A_5`$ of no. 1 thus appears again.
  - **No $`S_7`$ inside.** $`J_2.2`$ has no subgroup of order 2520 or 5040 (Cited: none of the ATLAS maximal subgroups of $`J_2`$ has order divisible by $`2^2\cdot3^2\cdot5\cdot7`$). So no group of order $`7!`$ inside the structure's own symmetries permutes the 5040 twists simply transitively. The equality is arithmetic, not a visible $`S_7`$.
  - **Logged.** The record meets 5040 elsewhere: $`|2{\cdot}A_7|=|\mathrm{Aut}(E_8,s)|`$ (27.8), and $`\mathbb Z/5040\mathbb Z`$ (§9). No map between these and the twists is known. Open 41.5 gains item 5: is the twist class of no. 9 a known class of $`J_2.2`$ (a class of size 5040), and does it relate to the $`2{\cdot}A_7`$ of no. 8?
- **Two shapes.** The codes for nos. 3, 6 and 8 are double negacirculant on $`D_{12}^-`$. The codes for nos. 1 and 9 are bordered double circulant on $`D_{12}^+`$, with symmetry $`\mathrm{SL}_2(5)`$ (no. 1) and a group of order 480 (no. 9).

### Grade and scope

- **Grade.**
  - 41.1 and 41.3 are Computations, certified. The count of self-dual codes behind the mass formula is Cited (Pless 1965).
  - 41.2 is a Proposition, proved by hand. The certificate builds every root explicitly, so the conclusions do not rest on the proof.
  - 41.4 is a Theorem. Its inputs are 40.1, the certified computations, and Nebe's Table 1 for the structure labels (Cited).
  - The "twists in the coset" column uses Nebe's group orders (Cited).
- **Not new.**
  - The code classification is Harada–Östergård's (2002), and our count of 64 is still to be compared with theirs.
  - The existence of Galois-conjugating isometries is Nebe's (Credit note 40.5).
- **New here, as far as we know** (not yet searched):
  - that the Galois extension splits for all seven structures, on the Leech lattice;
  - the complete list of eight twisted Hermitian Leech lattices, with their codes, and that no. 7 has two;
  - the root criterion 41.2 as stated. It is a routine lemma of Construction-A type and may well be folklore; search before any claim.
- **Closes.** Open 40.6(1).
- **Open 41.5.**
  1. Compare the 64 classes with Harada–Östergård's table.
  2. The same question over $`\mathbb Z[\omega]`$: which $`\mathbb Z[\omega]`$-structures on Leech have twists? This is a classification of self-dual ternary codes of length 12 on $`D_{12}^\pm`$, and the Golay code gives one (40, Reading).
  3. Identify the 120 lattices with roots, that is, their Niemeier types.
  4. Carried forward: Opens 39.11(1) and 39.11(3), and 40.6(2).
  5. *(Closed by 49.2: the class $`2B`$ of $`J_2.2`$, twice.)* Identify the 5040 twists of no. 9 inside $`J_2.2`$ (Identity 41.6).

**Floor, 10 October 2026.** Open 40.6(1) is closed by 41.4. The rest is as in 40.

---


## 42. Supplement, 12 October 2026: an external review, and what it changed

On 10 October D. F. supplied an adversarial review of the repository by another AI system (GPT). It recomputed the central arithmetic, read the two machine-learning components of the signal-decay experiment against their documentation, read the lattice-drift statistics, and looked at the CI. Each of its findings was checked against the code before anything was changed. In short:
- **The arithmetic held.** Its independent recomputation of the 5040/71 identities, the Brocard range and the Geometric Sorting counts agrees with the certificates (42.1).
- **Both machine-learning findings held.** The dual-path checksum could never fail and could not recover (Correction 42.2). The contraction layer did not implement the recurrence its documentation described (Correction 42.3).
- **Checking them found three more problems.** The models compared in the experiment did not share their weights (Correction 42.4). A helper named for the digital-root identity returned False for 71 and 83 (in 42.2). Two programs the documents cite were missing from the branch (42.7).
- **The ablation the review asked for was run** (Computation 42.5). The Lattice's slower SSIM decay is real at matched initialisation, but it comes from the scale of the last normalisation, not from the contraction.

Code: `experiments/iterative-signal-decay/` (corrected modules, `tests/test_core.py`, `ablation_norm.py`, `results/`). Certificates: `scripts/claims_index.py`, `scripts/verify_pari.py`. The ablation is numerical (float32, CPU, seeded), not an exact certificate.

### Part A. What held

**42.1 (the arithmetic).** The review recomputed $`\varphi(5040)=1152`$, $`\lambda(5040)=12`$, the order census of the 1152 units, 71 as the smallest unit of order 2, the Brocard solutions in its tested range, Geometric Sorting's 40 of 144 classes and its 30 of the 45 Sophie Germain classes. All agree with `scripts/ring5040.py`, `scripts/brocard_pell.py` and `scripts/gs_rotation.py`, which CI runs. The review says, rightly, that a finite census confirms the solutions in its range and says nothing beyond it. The record already grades Brocard for $`n\ge8`$ as Open (7.3).

### Part B. The signal-decay experiment

**Correction 42.2 (the dual-path checksum).**
- *Claimed.* `DualPathChecksum` splits the hidden state into two paths weighted $`8/9`$ and $`2/9`$ (the digital roots of 71 and 83), checks signal integrity, and recovers from the loss of a path.
- *Found* (reproduced before any change).
  - The check accepted when $`1\le \mathrm{DR}(n)\le 9`$. That holds for every positive integer $`n`$, so it could never fail. Every reported checksum pass rate was 1.0 for that reason.
  - The merge layer was initialised to rebuild the input from path A alone, with zero weight on path B. Erasing path A therefore gave 0.
  - The helper `verify_checksum_identity`, named for $`\mathrm{DR}(71n)+\mathrm{DR}(83n)\equiv n\pmod 9`$, returned False for $`(71,83)`$. The identity itself is true: it holds for a pair $`(p_1,p_2)`$ exactly when $`p_1+p_2\equiv1\pmod9`$, and $`71+83=154=17\cdot9+1`$.
- *Now.*
  - Each path is decoded back separately.
  - Two linear digests of each decoded path, the plain sum and a fixed $`\pm1`$-weighted sum, are compared with the same digests of the input.
  - If both paths pass, the output is their average. If one fails, the output is rebuilt from the other. If both fail, the block reports it.
  - The helper now tests the identity it is named for.
- *Tested.* `tests/test_core.py` injects faults: an erased path, a corrupted path, NaNs, single-entry errors above the tolerance, and both paths corrupted. Detection and recovery hold in each case. The fault-free block is still the identity up to float rounding, so no SSIM result changes.
- *Scope.* Detection rests on the linear digests, as in ordinary algorithm-based fault tolerance (compare Supplement 34). The digital roots supply only the path weights. Recovery needs each path to decode back to the input, which holds at the initialisation used here (the models are never trained).

**Correction 42.3 (the contraction layer).**
- *Claimed.* `FreehahnContraction` "applies the recurrence $`V(k+1)=cV(k)+\sigma^2`$", with $`c=1.013^8/2\approx0.5544`$ and $`\sigma^2=0.01`$, so that "the variance trajectory carries information across depth" towards $`V^*=\sigma^2/(1-c)\approx0.022443`$. The experiment's README added that $`c<1`$ "places the system in the ordered phase" of Poole et al. (2016).
- *Found.* The code computed $`\text{target}=c\,\mathrm{Var}(x)+\sigma^2`$, with $`\mathrm{Var}(x)`$ the variance of the layer's own input, once per call. The stored variance was a record of the last target, not a state that drives the next one. So nothing was iterated, and $`V^*`$ was never approached.
  - The review's numbers reproduce exactly: inputs of variance 1, 0.2, 2, 0.2 give targets 0.564429, 0.120886, 1.118857, 0.120886.
  - The target was read out with `.item()`. That forces a host synchronisation on a GPU and cuts $`\mathrm{Var}(x)`$ out of the gradient.
- *What the layer does.* It equalises the tokens' variances and scales them by about $`\sqrt c\approx0.745`$ relative to its input. It does **not** reset the stream to unit variance. It equals LayerNorm times $`\sqrt{c+\sigma^2}=0.751`$ only for inputs of variance near 1.
- *Now.* There are three modes.
  - `input`, the default, computes what the layer always computed, now with tensor operations: no synchronisation, and gradients flow through $`\mathrm{Var}(x)`$.
  - `iteration` keeps a per-layer state, advanced once per call.
  - `depth` gives the layer at position $`p`$ the fixed target $`V(p)`$, with $`V(0)=1`$, as the README described.

  Tests check each mode against the map.
- *Withdrawn.*
  - "Carries information across depth" (the `input` rule has no state).
  - The ordered-phase sentence. In mean-field theory the phase is set by the weight and bias variances and the nonlinearity, not by a rule for a target variance.

**Correction 42.4 (the models did not share their weights; found in checking).** The experiment compares architectures that are meant to be "identical except the normalisation".
- *Found.* With the original code, built in sequence as the runner builds them, only 63 of the 169 tensors that Standard and Lattice share were equal.
  - A single random stream ran through the parameters in order. The Lattice's dual-path parameters shifted it, so attention and feed-forward weights differed from the second block on.
  - The patch embedding kept a draw made from the global random state at construction.
- *Now.* Each parameter is drawn from its own generator, seeded by (seed, parameter name), and the patch embedding from its own seeded generator. All 169 shared tensors agree, Standard with Lattice and Standard with DyT (tested).
- *Consequence.* Every Standard–Lattice comparison made before the fix differed in weights as well as in normalisation.
- *A second limitation, not fixed but now stated.* The batch runner uses the same weights for every experiment seed; the seed only adds input noise of standard deviation 0.001. Its five seeds therefore replicate input noise, not initialisation. The ablation below varies the weight seed.

**Computation 42.5 (a controlled ablation of the SSIM effect).** The experiment's headline was that the Lattice "degrades approximately 2× slower" than LayerNorm. The review asked for an ablation with everything but the normalisation matched.
- *Design.*
  - Four scikit-image test images (astronaut, coffee, chelsea, rocket) and three weight seeds (42, 7, 2026) make 12 units. Depth is 27, with 100 feedback iterations, measured by SSIM against the original.
  - In every unit all variants share their weights wherever parameter names agree (169 of 169 tensors, checked).
  - The variants are: Standard (LayerNorm); the Lattice as reported (`input`); the modes `iteration` and `depth`; the Lattice with every contraction replaced by LayerNorm (`gain1`) or by LayerNorm times $`0.751`$ (`gain_c`); the contraction in the block norms only (`lattice_blocks`) or in the final norm only (`lattice_final`); and LayerNorm with a constant gain $`g`$ on the final norm only (`final_g`).
  - AUC is the mean SSIM over the 100 iterations. Differences are paired by unit, with bootstrap 95% intervals.
  - Two commands reproduce it (`ablation_norm.py`, about 25 minutes each on two CPU cores). Results are identical bit for bit across runs and thread counts.
- *Results* (means over 12 units):

  | Variant | SSIM, iteration 1 | 10 | 100 | AUC |
  |---|--:|--:|--:|--:|
  | Standard | 0.615 | 0.071 | 0.006 | 0.032 |
  | Lattice (`input`) | 0.856 | 0.164 | 0.009 | 0.061 |
  | `iteration` | 0.711 | 0.262 | 0.040 | 0.121 |
  | `depth` | 0.978 | 0.476 | 0.042 | 0.181 |
  | `gain1` | 0.615 | 0.071 | 0.006 | 0.032 |
  | `gain_c` | 0.711 | 0.101 | 0.008 | 0.042 |
  | `lattice_blocks` | 0.611 | 0.070 | 0.006 | 0.032 |
  | `lattice_final` | 0.531 | 0.051 | 0.005 | 0.025 |
  | `final_0.75` | 0.712 | 0.101 | 0.008 | 0.043 |
  | `final_0.5` | 0.827 | 0.160 | 0.012 | 0.063 |
  | `final_0.15` | 0.978 | 0.476 | 0.043 | 0.181 |

- *Findings.*
  1. **Only the normalisation differs.** `gain1` equals Standard to within $`3\times10^{-6}`$ in SSIM. So the dual path is inert, and the matched initialisation holds.
  2. **The effect is real.** The Lattice is ahead of Standard in all 12 units at every checkpoint. $`\Delta\mathrm{AUC}=+0.0285`$ [$`+0.0246,+0.0329`$], and its AUC is about 1.9 times Standard's.
  3. **A constant gain of 0.751 explains about a third of it.** `gain_c` gives $`+0.0102`$ [$`+0.0083,+0.0123`$].
  4. **All of it sits in the final norm, before the decoder.**
     - The contraction in the 54 block norms alone changes nothing: `lattice_blocks` gives $`-0.0003`$ [$`-0.0007,+0.0002`$].
     - A LayerNorm network whose only change is a gain of 0.5 on its final norm matches the Lattice: `final_0.5` gives $`+0.0022`$ [$`-0.0030,+0.0076`$].
     - A gain of 0.15 reproduces the `depth` mode: `final_0.15` gives $`+0.0009`$ [$`-0.0024,+0.0038`$], with the largest difference in SSIM $`0.024`$.
     - A gain of 0.75 reproduces `gain_c`.
  5. **The preliminary table does not reproduce.** The experiment's README reported SSIM 0.987 (Standard) and 0.996 (Lattice) after one iteration, from one unrecorded image. Here the values are 0.45–0.71 and 0.81–0.89.
- *Why (exact at initialisation).*
  - The final norm's affine map is the identity and the decoder is linear with zero bias. So a gain $`g`$ on the final norm is the same model as Standard with its decoder scaled by $`g`$, up to the normalisation's $`\varepsilon`$.
  - Each iteration adds the residual step $`\mathrm{decoder}(\mathrm{encoder}(x))`$, and its size sets the decay rate.
  - The `input` rule passes on the stream's own scale. The Lattice's stream reaches the final norm with variance about $`0.36`$, against $`2.9`$ in the LayerNorm network. Its final gain is therefore $`0.45`$ at iteration 1 ($`0.32`$–$`0.54`$ across units), rising to $`0.76`$ by iteration 100.
  - On a LayerNorm stream the same rule gives a gain of $`1.3`$, and a faster decay than Standard: `lattice_final` gives $`-0.0074`$ [$`-0.0092,-0.0058`$].
  - The two recurrence modes decay more slowly still, for the same reason: their final targets are smaller. In `depth` mode the final target is $`V(55)\approx V^*`$, a gain of $`0.150`$.
- *Reading.*
  - As built, the experiment measures the decoder's step size.
  - The contraction coefficient, its fixed point and the digital-root weights play no part beyond setting that step.
  - A smaller decoder initialisation, or any normalisation with a small output scale, gives the same curves.

**Correction 42.6 (lattice drift).** The review read the lattice-drift results correctly. None of the eight paired comparisons has a 95% confidence interval that excludes zero at 5 seeds. The double difference is positive in all eight (mean $`+0.046`$), but below seed-level significance. The repository README and `results/masterresults.md` §14.2 had presented this as an advantage for divisor-rich dimensions. Both now say that it is not distinguishable from noise at 5 seeds.

### Part C. Keeping the record and the certificates in step

**42.7 (the claims index).** The certificate workflow skips changes that touch only text or pictures, to save the Actions minutes of a private repository. The review pointed out the cost: a claim can change in a document without any check running.
- *Fix.* `scripts/claims_index.py` (standard library, under a second) runs on every change, text included (`claims.yml`), and also inside the certificate workflow. It fails if:
  - a document cites a program under `scripts/` that does not exist and is not listed as absent;
  - CI runs a program that does not exist, or does not run one that does;
  - a supplement of this file cites a program that CI does not run.
- *It found something at once.* Appendix P and the lemma record cite `verify.gp` and its standard-library twin `verify_pari.py`, which were missing from this branch. Both were restored from `main`. The twin runs in CI (`FAILS 0`), and the docs README no longer lists them as absent.
- *The index.* It prints, for each supplement, the programs it cites. This is the claim-to-certificate map the review asked for, at the level of programs:

  | Supplement | Programs (all run in CI) |
  |--:|---|
  | 22 | `golay_standard.py` |
  | 23 | `octoleech_symmetry.py` |
  | 24 | `archive_checks.py`, `gross_zagier.py` |
  | 25 | `gs_rotation.py` |
  | 26 | `master11_checks.py`, `octoleech_bars.py`, `supp26_checks.py` |
  | 27 | `octoleech_tensor.py` |
  | 28 | `nebe72_counts.py` |
  | 29 | `nebe72_extremal.py` |
  | 30 | `lab_observations.py`, `nebe72_extremal.py` |
  | 31 | `code72.py` |
  | 32 | `code72_order5.py` |
  | 35 | `nebe72_counts.py`, `nebe72_extremal.py` |
  | 36 | `left_right_split.py` |
  | 37 | `s_to_monster.py` |
  | 38 | `s_twist.py` |
  | 39 | `co1_maximal.py`, `lab_certify.py` |
  | 40 | `twist_codes.py` |
  | 41 | `twisted_structures.py` |
  | 42 | `brocard_pell.py`, `claims_index.py`, `gs_rotation.py`, `ring5040.py`, `verify_pari.py` |

  Supplements 15–21 cite no program under `scripts/` (16 cites a test of the explorer, whose source is not in this repository). Supplements 33 and 34 cite their experiment folders (`experiments/leech-quantizer/`, `experiments/sdc-abft/`), which are not certificates.

- *Unit tests.* `ml-tests.yml` runs `tests/test_core.py` (CPU PyTorch) whenever the experiment's code changes.
- *Scope.* The index checks citations and coverage. It does not check that a number printed in a document equals the number a program prints; that is Open 42.8(2).

### Grade and scope

- **Grade.**
  - 42.2, 42.3, 42.4 and 42.6 are Corrections.
  - 42.5 is a Computation: numerical, float32 on CPU, seeded and reproducible by two commands, with bootstrap intervals over 12 units. It is not an exact certificate.
  - 42.1 adds nothing new: it is an independent agreement with existing certificates.
  - **Regraded.** The experiment README's reading that the Lattice "degrades approximately 2× slower" because of the contraction is Refuted as evidence for that mechanism (42.5, finding 4). The slower decay itself stands as a Computation, about 1.9× in AUC.
- **The mathematics is unaffected.** No theorem, identity or census of §§0–41 depends on either experiment.
- **Credit.** The two machine-learning defects, the CI blind spot and the reading of the lattice-drift statistics are the review's. The weight mismatch (42.4), the identity helper, the missing programs and the ablation were found or run in checking it.
- **Open 42.8.**
  1. A line-by-line audit of the Brocard–Pell reduction: Theorems 2.1 and 4.1, Propositions 2.0 and 2.5, and Corollary 4.3, each implication checked by hand rather than by census. The review recommends it. *Closed by Supplement 43.*
  2. Extend the claims index from programs to numbers: for each supplement, the key numbers matched against the checks its program prints.
  3. The signal-decay experiment: decide what the Lattice arm is for, given 42.5. If it stays, the GPU protocol needs weight seeds and a decoder-step control. DyT was not part of the ablation.

**Floor, 12 October 2026.** Nothing in the mathematical record changes. The signal-decay experiment's two components now do what they say. Its headline result is explained by a normalisation scale, not by the contraction.

---


## 43. Supplement, 12 October 2026: the Brocard–Pell reduction, audited line by line

Open 42.8(1) asked for every implication of §§1–7 to be checked by hand, not by census. This supplement does that. Each numbered statement was reread against its proof, and every table was recomputed. In short:
- **The dictionary is sound.** Proposition 2.0, Theorem 2.1, Proposition 2.5 and Corollary 4.3 are correct as proved. Theorem 4.1 is correct for $`n\ge3`$. Its proof, however, rested on Proposition 3.1, which was recorded only as a census. 43.2 proves it for every order, so Theorem 4.1 now has a complete proof.
- **One lemma is false as stated.** Lemma 5.1 makes Brocard at $`n`$ equivalent to "$`k=2`$ and $`V_2=S_n`$". The solutions $`n=4`$ and $`n=5`$ refute that (Correction 43.4).
- **The reduction to Type C does not hold** (Correction 43.5). By Theorem 4.1, all three types are Brocard solutions. The $`10^{15}`$ search excludes all three below $`10^{15}`$ and none above it. Open 7.3 is restated with the conditions the record actually proves.
- **One computation was wrong.** At $`n=13`$, the rank of 71 is 12, not 48 (Correction 43.6).
- **Two elementary results are new to the record.** One explains every entry of Computation 2.9, including why $`x\equiv1\pmod{71}`$ at $`n=13`$, which §8 listed as not proved (43.7). The other characterises the even $`k`$ (43.9).
- **Smaller fixes** to hypotheses, an index, a sign and wording are collected in 43.8.

Certificate: `scripts/brocard_audit.py` (standard library, exact, about 20 seconds; `--full` adds $`n=21,22,23`$). Independent cross-check with SymPy: `research/brocard/crosscheck_sympy.py` (Part D). The general statements are proved in the text; the programs check them on the ranges they print.

### Part A. What holds

**43.1 (statements checked and found correct).**
- **Section 1.** Identity 1.1 and Propositions 1.7 and 1.8 are correct. Proposition 1.7 was stated with a census only; here is the proof. Write $`n+1=u^2v`$ with $`v`$ square-free and $`g=\gcd(K_n,v)`$. Then $`(n+1)!=(S_nu)^2K_nv=(S_nug)^2\,(K_n/g)(v/g)`$. The factors $`K_n/g`$ and $`v/g`$ are square-free and coprime: a prime dividing both would divide $`g`$, so its square would divide $`K_n`$. □
- **Section 2.**
  - The proof of Proposition 2.0 is complete, given Proposition 2.0.1(5).
  - Proposition 2.0.2 is correct, and so is Identity 2.0.3.
  - Theorem 2.1 is correct for $`n\ge2`$, and is classical: $`\sqrt{m^2-1}=[m-1;\overline{1,2m-2}]`$.
  - Proposition 2.5 is correct.
- **Sections 4–7.**
  - Corollary 4.3 holds; directly, $`n!+1`$ is not a square for $`8\le n\le14`$.
  - Propositions 6.3, 7.1, 7.18, 7.23, 7.24, 7.26 and 7.29 are correct. In 7.1, a primitive divisor in the record's sense ($`p\mid V_k`$, $`p\nmid V_d`$ for $`d<k`$) cannot divide $`v`$, which divides $`V_1`$; if it divides $`K_n`$, its rank is $`p`$ itself, so $`k=p\ge k-1`$ still holds. Bilu–Hanrot–Voutier applies: $`(\alpha,\beta)=(\varepsilon_K,\bar\varepsilon_K)`$ is a Lucas pair, since $`(\alpha+\beta)^2=4u^2`$ and $`\alpha\beta=\pm1`$ are coprime nonzero integers and $`\alpha/\beta=\varepsilon_K^2/N(\varepsilon_K)`$ is not a root of unity; and a primitive divisor in their sense ($`p\nmid(\alpha-\beta)^2L_1\cdots L_{k-1}`$) is primitive in the record's sense. (Clarified 13 October, Part D.)
- **Recomputed tables.** Every table that the record states was recomputed, and all agree:
  - Table 1.1; Census 2.2; Table 3.1; Censuses 4.2, 5.3 and 6.2;
  - the conductors and 2-adic indices of Computation 7.12 through $`n=28`$;
  - Proposition 7.18(3) and Computation 7.19;
  - Computations 2.4, 2.8 and 2.10;
  - all 11 rows of Computation 2.9, including the periods $`13469268`$, $`2684084`$ and $`2418800`$ at $`n=21,22,23`$.

  The one exception is a single entry of Computation 7.5 (43.6).

**Proposition 43.2 (the unit of an order; replaces Census 3.1).** Let $`K>1`$ be square-free and $`S\ge1`$, and let $`\varepsilon=u+v\sqrt K>1`$ be the fundamental unit of $`\mathbb Z[\sqrt K]`$, with $`\varepsilon^j=U_j+V_j\sqrt K`$. Let $`k`$ be the least $`j\ge1`$ with $`S\mid V_j`$ and $`N(\varepsilon)^j=1`$. Then:
1. The fundamental solution of $`x^2-S^2Ky^2=1`$ is $`(U_k,\,V_k/S)`$.
2. If $`x^2-S^2Ky^2=-1`$ has no solution, the norm condition is automatic. For $`S^2K=n!`$, $`n\ge3`$, that is the case (Proposition 2.0.2, and mod 3 at $`n=3`$), so $`k`$ is the least $`j`$ with $`S_n\mid V_j`$.

*Proof.*
- **The exponents form a group.** $`\mathbb Z[S\sqrt K]=\{a+b\sqrt K: S\mid b\}`$ is a ring. If $`\varepsilon^i`$ and $`\varepsilon^j`$ lie in it, so does their product, and so does $`\varepsilon^{-j}=N(\varepsilon)^j\,\overline{\varepsilon^j}`$. So the $`j`$ with $`\varepsilon^j\in\mathbb Z[S\sqrt K]`$ and $`N(\varepsilon^j)=1`$ form a subgroup $`J`$ of $`\mathbb Z`$.
- **It is not trivial.** The group $`(\mathbb Z[\sqrt K]/S)^\times`$ is finite, so some $`\varepsilon^j\equiv1\pmod S`$, and then $`\varepsilon^{2j}\in J`$. So $`J=k\mathbb Z`$.
- **The Pell solutions are exactly its positive elements.** A solution $`x,y>0`$ of $`x^2-S^2Ky^2=1`$ gives a unit $`\eta=x+yS\sqrt K>1`$ of $`\mathbb Z[\sqrt K]`$. The units are $`\pm\varepsilon^{\mathbb Z}`$, so $`\eta=\varepsilon^j`$ with $`j\ge1`$ and $`j\in J`$. Conversely every such $`\varepsilon^j`$ is a solution.
- **The least one is $`\varepsilon^k`$,** so (1) holds.
- **(2).** If $`\mathbb Z[S\sqrt K]`$ has no unit of norm $`-1`$, every $`\varepsilon^j`$ in it has norm $`+1`$. □

This is classical: units of an order of conductor $`S`$. The certificate checks it on all 3640 orders with $`K\le150`$ square-free and $`S\le40`$, and on $`\mathbb Z[\sqrt{n!}]`$ for $`3\le n\le20`$.

**The hypothesis $`n\ge3`$ is needed.** At $`n=2`$, $`\varepsilon=1+\sqrt2`$ has norm $`-1`$, and the least $`j`$ with $`S_2=1\mid V_j`$ is $`j=1`$, with $`V_1=1=S_2`$. Yet $`2!+1=3`$ is not a square. Theorem 4.1 is false at $`n=2`$.

**43.3 (Theorem 4.1, with its proof; Proposition 6.1 for every order).**
- **Theorem 4.1.** For $`n\ge3`$, Brocard holds at $`n`$ iff $`V_k=S_n`$, where $`k`$ is least with $`S_n\mid V_k`$.

  *Proof.* By 43.2 the Pell unit is $`X+Y\sqrt{n!}=\varepsilon_K^k`$, so $`V_k=YS_n`$. By Theorem 2.1, Brocard is $`Y=1`$. □

  The proofs file used to say that the existence of $`k`$ is "Census 3.1 / 4.2, not this theorem". That is now superseded: both the existence of $`k`$ and the identification hold for every $`n\ge3`$.
- **Proposition 6.1 holds for every order, not only on the census.** Let $`\tau`$ be the least $`k`$ with $`V_k`$ even. Then:
  - $`\tau\in\{1,2\}`$, because $`V_2=2uv`$;
  - $`V_k`$ is odd unless $`\tau\mid k`$;
  - for $`\tau\mid k`$, $`\nu_2(V_k)=\nu_2(V_\tau)+\nu_2(k)-\nu_2(\tau)`$.

  *Proof.*
  - **Doubling.** $`V_{2j}=2U_jV_j`$. If $`V_j`$ is even then $`U_j`$ is odd, since $`U_j^2=\pm1+KV_j^2`$. So each doubling adds exactly 1 to $`\nu_2`$.
  - **Odd multiples.** For odd $`m`$, $`V_{mj}=V_j\,(mU_j^{m-1}+\binom m3U_j^{m-3}V_j^2K+\cdots)`$. When $`V_j`$ is even, the bracket is odd, so $`\nu_2(V_{mj})=\nu_2(V_j)`$.
  - **When $`v`$ is odd.** Then $`V_k/v`$ is the Lucas sequence with $`P=2u`$, which is $`\equiv k\pmod2`$.
  - **Together** these give the formula. □

  Hence Proposition 6.5 holds with **equality** whenever $`\mu=\nu_2(S_n)\ge1`$, that is for every $`n\ge4`$: the 2-adic index is $`k_2=\tau\cdot2^{\max(0,\mu-\nu_2(V_\tau))}`$. Indeed a $`k`$ with $`\nu_2(V_k)\ge\mu\ge1`$ must be a multiple of $`\tau`$ (otherwise $`V_k`$ is odd), and on the multiples of $`\tau`$ the valuation $`\nu_2(V_\tau)+\nu_2(k)-\nu_2(\tau)`$ depends only on $`\nu_2(k)`$; the least admissible $`k`$ is the stated one. (Derivation written out 13 October, Part D.) The certificate checks 6.1 on 88896 cases ($`K\le3000`$, $`k\le64`$) and 6.5 on $`4\le n\le28`$; those are checks of the proof, not the proof.

### Part B. Corrections

**Correction 43.4 (Lemma 5.1).**
- *Old.* Assume $`N(\varepsilon_K)=+1`$. The following are equivalent: (1) $`k=2`$ and $`V_2=S_n`$; (2) $`2uv=S_n`$; (3) $`Z^2+2Z=n!`$ for $`Z=2K_nv^2`$; (4) $`n!+1`$ is a square.
- *Found.* (4) does not imply (1). At $`n=4`$ and $`n=5`$, $`N(\varepsilon_K)=+1`$ and Brocard holds, but $`k=1`$, and (1)–(3) are all false. For example, at $`n=4`$, $`Z=2\cdot6\cdot2^2=48`$ and $`48^2+96\ne24`$.
  - The proof's last step was "an integer $`Z`$ exists iff $`1+n!`$ is a square; the converse retraces the same algebra".
  - An integer $`Z`$ does exist, namely $`Z=m-1`$. But (3) asks for $`Z=2K_nv^2`$, with $`v`$ taken from $`\varepsilon_K`$, and nothing ties $`m-1`$ to that.
- *Corrected.* Under $`N(\varepsilon_K)=+1`$, statements (1), (2) and (3) are equivalent, and they hold exactly when Brocard holds at $`n`$ and $`k=2`$.
  - (2)⇒(1): if $`k=1`$, then $`S_n\mid v`$ and $`v\mid 2uv=S_n`$, so $`v=S_n`$ and $`2u=1`$, which is impossible.
  - (3)⇒(2): $`S_n^2=4v^2(K_nv^2+1)=4u^2v^2`$.
  - "Brocard and $`k=2`$" is Theorem 4.1 at $`k=2`$.
- *Consequences.*
  - Corollary 5.2 now says that the lemma restates Theorem 4.1 in the case $`k=2`$. It does not identify the case $`k=2`$ with Brocard.
  - In 7.7, Type B "is a Brocard solution (Theorem 4.1)", not "equivalent to Brocard".
  - The tests listed in the file map that encode Lemma 5.1 live in the explorer, which is not in this repository. Whoever maintains them should check which direction they test.

**Correction 43.5 (the reduction to Type C).**
- *Old.*
  - Proposition 7.13, Remainder 7.9 and §8 say Types A and B "are Brocard's equation itself", so the $`10^{15}`$ search excludes them, and Open 7.3 "is reduced to Type C".
  - The baseline (Proposition 2.5, Open 2.6, §7) and the README say the same.
- *Found.*
  - By Theorem 4.1, $`V_k=S_n`$ is equivalent to Brocard for **every** $`k`$. Types A, B and C are the cases $`k=1`$, $`k=2`$ and $`3\le k\le n+1`$ of one hypothetical solution. Each is "Brocard's equation itself" to exactly the same degree.
  - So the $`10^{15}`$ search excludes all three types for $`8\le n\le10^{15}`$, and none above $`10^{15}`$. Nothing in the record excludes a Type A or Type B solution with $`n>10^{15}`$. Proving that Type C is empty would not prove Brocard.
  - The finite censuses 7.12, 7.19, 7.28 and 7.30 are therefore consistency checks. Below $`10^{15}`$, the search already excludes every type.
- *What the record does prove about a fourth solution* $`(n,m)`$. All of the following apply to every type:
  1. $`n>10^{15}`$ (Epstein–Glickman, Cited).
  2. $`k\le n+1`$. If $`k>n+1>30`$, Bilu–Hanrot–Voutier gives a primitive divisor $`p\ge k-1>n`$ of $`V_k`$, and $`p\nmid S_n`$ (Proposition 7.1, Remark 7.4).
  3. $`v\mid S_n`$, so $`v`$ is $`(n/2)`$-smooth (7.18).
  4. $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$, and $`m\equiv\pm1\pmod{p^{\nu_p(n!)}}`$ for every odd $`p\le n`$, since $`\gcd(m-1,m+1)=2`$.
  5. $`k`$ is even iff $`(m+1)/2`$ or $`(m-1)/2`$ is a square (43.9).
  6. For $`k=3,\dots,6`$, the size and smoothness constraints 7.23–7.26 hold.

  None of these excludes any value of $`k`$.
- *Open 7.3, restated.* Show that no $`n>10^{15}`$ has $`V_k=S_n`$ for any $`1\le k\le n+1`$. This is Brocard–Ramanujan beyond the search, neither more nor less.

**Correction 43.6 (Computation 7.5, row $`n=13`$).**
- *Old.* "$`71\mid y`$; rank of 71 is 48 by Prop 2.5", offered as the primitive divisor of $`V_{48}`$.
- *Found.*
  - Proposition 2.5 says nothing about ranks.
  - The rank of 71 in the Lucas sequence of $`274+5\sqrt{3003}`$ is **12**. It must divide $`71-(D/71)=72`$, and 48 does not divide 72.
  - So 71 divides $`V_{12}`$ and is not a primitive divisor of $`V_{48}`$.
- *Still true.* The row's conclusion stands: $`48>30`$, so Bilu–Hanrot–Voutier supplies a primitive divisor $`p\ge47>13`$. It is not identified.

**Proposition 43.7 (when $`p\mid y`$, and the sign of $`x`$).** Let $`n\ge3`$ and let $`x+y\sqrt{n!}`$ be the Pell unit, so that $`x=U_k`$ and $`y=V_k/S_n=v\,L_k/S_n`$ (43.2). Let $`p>n`$ be prime with $`p\nmid v`$, and let $`r`$ be the rank of $`p`$: the least $`r\ge1`$ with $`p\mid L_r`$, equivalently $`p\mid V_r`$ since $`p\nmid v`$. It exists for every prime, because $`Q=\pm1`$. Then:
- $`p\mid y`$ if and only if $`r\mid k`$;
- in that case $`x\equiv U_r^{\,k/r}\pmod p`$, and $`U_r\equiv\pm1\pmod p`$ when $`N(\varepsilon_K)=+1`$.

*Proof.*
- **Divisibility.** $`V_j=vL_j`$, with $`L`$ the Lucas sequence with $`P=2u`$ and $`Q=\pm1`$. For $`p\nmid Q`$, $`p\mid L_j`$ iff $`r\mid j`$. In $`y=vL_k/S_n`$ the prime $`p`$ can come only from $`L_k`$: $`p\nmid v`$ by hypothesis, and $`p\nmid S_n`$ because $`p>n`$. So $`p\mid y`$ iff $`p\mid L_k`$ iff $`r\mid k`$.
- **The sign.** If $`r\mid k`$, then $`\varepsilon^r\equiv U_r`$ modulo $`p\,\mathbb Z[\sqrt K]`$, so $`x=U_k\equiv U_r^{k/r}\pmod p`$. Also $`U_r^2=N(\varepsilon)^r+KV_r^2\equiv N(\varepsilon)^r\pmod p`$. □

**At $`n=13`$, $`p=71`$.** The rank is $`r=12`$, which divides $`k=48`$, so $`71\mid y`$. Since $`48/12=4`$ is even, $`x\equiv1\pmod{71}`$, and $`x\equiv1\pmod{71^2}`$ by Proposition 2.5. That is the reason §8 asked for ("a reason that $`x\equiv1\pmod{71}`$ at $`n=13`$").

**The rest of Computation 2.9.** The hypotheses hold on all 22 entries ($`13\le n\le23`$, $`p=71,127`$). The rule predicts the divisibility in all 22, and the residue of $`x`$ in the 13 entries with $`r\mid k`$; in the other 9 it says only that $`p\nmid y`$, and their residues come from $`\varepsilon_K^k\bmod p`$ (43.2), not from 43.7. (Clarified 13 October: this said the rule "predicts all 22 entries".) Examples:
- At $`n=17`$, $`p=127`$: $`r=32`$ and $`k=1440`$. Since $`1440/32=45`$ is odd, $`x\equiv U_{32}\equiv-1`$.
- At $`n=14`$, $`p=71`$: $`r=7`$ does not divide $`k=12`$, so $`71\nmid y`$.

The pattern "absent at $`14,15,16`$, present at $`17`$–$`23`$" is the ranks dividing, or not dividing, the conductor indices.

**43.8 (smaller corrections).**
1. **Theorem 2.1** holds for $`n\ge2`$. At $`n=1`$, $`1!=1`$ is a square, so (2) and (3) are undefined.
2. **Proposition 2.0.1(4).** For odd period $`\ell`$, the $`+1`$ solution is $`p_{2\ell-1}/q_{2\ell-1}`$, as the preamble of §2 says. "At $`2\ell`$" was an index slip (checked for every non-square $`D\le2000`$).
3. **The sign in Proposition 2.5.** The remark after Proposition 2.5 and Refuted 7.16 say "$`71\mid y\Leftrightarrow x\equiv1\pmod{71}`$". By 2.5(1) the equivalence is with $`x\equiv\pm1`$. At $`n=13`$ the sign is $`+`$ (43.7), and $`-`$ occurs elsewhere ($`n=17`$, $`p=127`$).
4. **§1, the asymptotics.**
   - $`\theta(n)-\theta(n/2)\sim n/2`$, not $`(n/2)\log2`$.
   - The alternating expansion $`\sum(-1)^{k+1}\theta(n/k)`$ is exact only on primes $`p>\sqrt n`$; smaller primes have $`\nu_p(n!)\ne\lfloor n/p\rfloor`$.
   - $`\log K_n\sim n\log2`$ stands.
5. **Notation.** §0 writes $`U_k`$ for the rational part of $`\varepsilon_K^k`$, and Remark 7.4 wrote $`U_k`$ for $`V_k/v`$. The Lucas sequence is now $`L_k=V_k/v`$.
6. **Proposition 7.7.**
   - Item (2): $`m\equiv\pm7\pmod{16}`$ cannot occur. One of $`m\pm1`$ carries $`2^{\nu_2(n!)-1}`$, so $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$; for $`n\ge8`$ that already means $`m\equiv\pm1\pmod{64}`$.
   - Item (6): $`k\le n+1`$ needs Bilu–Hanrot–Voutier ($`k>30`$ has a primitive divisor) together with $`n>30`$, not Proposition 7.1 alone.
7. **Proposition 7.8(5)** is withdrawn. The 2-adic index never exceeds the conductor index, so the clause is vacuous, and "$`Y=1`$" is already item (2).
8. **Remark 7.10.** With $`N(\varepsilon_K)=-1`$ the conductor index is even (an odd power has norm $`-1`$, excluded by 43.2(2)). So the norm $`-1`$ polynomial for $`k=3`$ cannot arise. The norm $`-1`$ forms are $`n!=4u^2(u^2+1)`$ for $`k=2`$ and $`n!=16u^2(u^2+1)(2u^2+1)^2`$ for $`k=4`$.
9. **Proposition 7.25.** $`S_n=v(4u^2-1)`$, so $`4u^2-1`$ divides $`S_n`$ itself, with no factor $`3^{O(1)}`$. Hence $`2u\pm1`$ are $`(n/2)`$-smooth.
10. **Remainder 7.9.**
    - Naciri (2025), as reported on the Erdős problems page (#398): there is no fourth solution if "$`x\pm1`$ is 7-free".
    - If that means that both $`m-1`$ and $`m+1`$ are free of 7th powers, the case is empty for $`n\ge10`$, not $`n\ge16`$. One of $`m\pm1`$ carries $`2^{\nu_2(n!)-1}`$, and $`\nu_2(n!)\ge8`$ exactly from $`n=10`$.
    - If it means that one of them is, the case is not empty.
    - The primary source has not been read: Cited, reading unconfirmed.

**Proposition 43.9 (even $`k`$).** Let $`m`$ be odd with $`m^2-1=S^2K`$, $`K`$ square-free, and let $`m+S\sqrt K=\varepsilon_K^k`$. Then $`k`$ is even iff $`(m+1)/2`$ or $`(m-1)/2`$ is a perfect square. For a Brocard solution, write $`n!/4=d(d+1)`$; then $`k`$ is even iff $`d`$ or $`d+1`$ is a square.

*Proof.*
- **If $`k`$ is even.** Then $`m+S\sqrt K=\eta^2`$ with $`\eta=a+b\sqrt K`$ a unit, so $`m=a^2+Kb^2=2a^2-N(\eta)`$, and $`(m+N(\eta))/2=a^2`$.
- **If $`(m+1)/2=a^2`$.** Here $`a\ge2`$, since $`m\ge3`$. Then $`m^2-1=4a^2(a^2-1)`$, so $`a^2-1=K(S/2a)^2`$. Since $`K`$ is square-free, $`b=S/2a`$ is an integer. Then $`\eta=a+b\sqrt K`$ has norm 1 and $`\eta^2=m+S\sqrt K`$.
- **If $`(m-1)/2=a^2`$.** Then $`m^2-1=4a^2(a^2+1)`$, so $`a^2+1=Kb^2`$ with $`S=2ab`$, and $`\eta=a+b\sqrt K`$ has norm $`-1`$ and $`\eta^2=m+S\sqrt K`$.
- **In both cases** $`\eta>1`$ is a unit of $`\mathbb Z[\sqrt K]`$, so $`\eta=\varepsilon_K^j`$ with $`j\ge1`$, and $`m+S\sqrt K=\varepsilon_K^{2j}`$: $`k=2j`$ is even. □ (The last step was implicit before 13 October.)

**Instances.**
- The known solutions have $`d=2`$, $`5`$ and $`35`$. Only $`n=7`$ has a square, $`d+1=36`$, and only $`n=7`$ has even $`k`$, namely $`k=2`$ with $`\eta=6+\sqrt{35}`$.
- Type B ($`k=2`$) therefore requires $`d`$ or $`d+1`$ to be a square, together with $`\eta=\varepsilon_K`$.
- The certificate checks the equivalence for every odd $`m<20000`$.

### Grade and scope

- **Grade.**
  - 43.2, 43.3 (with Proposition 6.1 for every order), 43.7 and 43.9 are Propositions, proved here. They are elementary, and 43.2 and 43.7 are classical facts about units of orders and ranks in Lucas sequences.
  - 43.4, 43.5, 43.6 and 43.8 are Corrections.
  - The certificate checks every computation quoted, and checks the general statements on the ranges it prints. The proofs are the text; Part D lists, statement by statement, which is which.
- **What changes in the record.**
  - §8 now lists Theorem 4.1 (for $`n\ge3`$) and Propositions 3.1 and 6.1 as proved for all $`n`$. Lemma 5.1 is listed in its corrected form.
  - "Reduced to Type C" is withdrawn everywhere, in the baseline and the README too.
  - The item "a reason that $`x\equiv1\pmod{71}`$ at $`n=13`$" moves from "Not proved" to proved (43.7).
- **What does not change.** Brocard–Ramanujan for $`n>10^{15}`$ is as open as before. The dictionary of Theorems 2.1 and 4.1 recasts it as a statement about units; it proves no new case.
- **Not new.** None of this is claimed as new. Theorem 2.1, 43.2 and 43.7 are classical. 43.9 is elementary and probably known.
- **Credit.** The external review of Supplement 42 recommended this audit. The findings and the certificate are from carrying it out.
- **Open 43.10.**
  1. Read Naciri (2025) for the exact hypothesis (43.8, item 10).
  2. Open 7.3, as restated in 43.5.

**Floor, 12 October 2026.** The Brocard–Pell dictionary is fully proved for $`n\ge3`$. Lemma 5.1 and the reduction to Type C are corrected, and Open 42.8(1) is closed.

### Part D. Second review, 13 October 2026

On 13 October D. F. supplied three notes from the same external reviewer (GPT). The reviewer read the CI log of the `--full` run and made a first-pass reading of the proofs of 2.0, 2.1, 3.1, 4.1, 5.1 and 2.5, and found them sound. It then listed what a passing program does not establish. Its points were checked one by one. None exposed a wrong result; most were valid, and each was acted on.

**43.11 (the baseline, recorded).**
- *Run.* GitHub Actions run 38338122514, job 115102767250, commit `6fc988e`.
  - Command: `python3 scripts/brocard_audit.py --full`.
  - Python 3.12 per the workflow; the reviewer read 3.12.15 in the log.
  - Step time 24 s, exit 0, every check PASS, final line `CERTIFIED: Supplement 43 (Brocard-Pell audit)`.
- *From now on.* The certificate prints its Python version and the SHA-256 of its own source at the top of its output, so every log identifies what ran.

**43.12 (what the reviewer asked, and what was done).**

| Point | Verdict | Action |
|---|---|---|
| The program's headings claimed more than it checks ("Proposition 6.1 for every order") | Valid | Each heading now says "proved in the text, checked on …" with the range. The docstring states that a passing run is evidence and a regression test, not the proof. |
| `nu(0)` returned a sentinel, so a residue vanishing modulo $`2^{40}`$ could have been compared as if its valuation were known | Valid as a risk; no effect on the result | Of the 116672 residues used, none vanished; the largest exact valuation is 18. `nu(0)` now raises an error, every residue is checked to be nonzero, and 6.5 is tested by divisibility instead of by valuations of residues. |
| 43.7's hypotheses: how do $`v`$ and $`S_n`$ enter $`y`$? | Valid | The statement now writes $`y=vL_k/S_n`$ and says why $`p`$ can come only from $`L_k`$. The certificate checks the hypotheses ($`p>n`$, $`p\nmid v`$) on every entry, and separates the 13 predicted residues from the 9 that 43.7 does not predict. "Predicts all 22 entries" was imprecise and is corrected. |
| Universal proofs of 6.1, 6.5 and 43.9 | The proofs were in the text, but two steps were implicit | The derivation of the 6.5 equality and the last step of 43.9 ($`\eta=\varepsilon_K^j`$, so $`k=2j`$) are written out. |
| The rank routine could loop indefinitely | Valid hardening | It rejects a non-prime modulus or $`Q\ne\pm1`$, and stops with an error past $`p+1`$, a bound the theory guarantees. |
| Independent cross-checks: the expected values and the computed values should not depend on the same helpers | Valid | See 43.13. |
| Boundary cases | Valid | Added: $`n=1,2,3`$; $`S=1`$; norm $`-1`$; $`K=2,3,5`$. |
| Failures should name their inputs | Valid | Every check now prints the inputs that fail, with the values found and expected. To test this, two wrong expected values were planted: both were reported, with their inputs, and the run exited 1. |
| The Type C correction must hold everywhere | Valid | The claims index has a fifth check: a withdrawn phrase ("reduced to Type C", "not a separate family", "Equivalent to Brocard by Lemma 5.1", "rank of 71 is 48", "ordered phase") may appear only on a line that marks it as corrected or quoted. It passes now, and a test line restating the old claim makes it fail. |
| Proposition 7.1: do the Bilu–Hanrot–Voutier hypotheses hold? | Valid | Written out in 43.1: $`(\varepsilon_K,\bar\varepsilon_K)`$ is a Lucas pair, and their primitive divisors are primitive in 7.1's sense. |
| Corollary 4.3 is a finite check, not a consequence of Theorem 4.1 alone | Already the record's wording | No change. |

**43.13 (independent routes, and independent software).**
- *Inside the certificate (section 43.0).* Each helper is tested against a second route:
  - the continued-fraction Pell unit, against a search over $`y`$ for every non-square $`D\le200`$ (18 of them have $`y>20000`$, and the search confirms that none is smaller);
  - kernels by Legendre, against trial division of $`n!`$, $`n\le30`$;
  - the conductor index modulo $`S_n`$, against exact powers, $`n\le16`$;
  - two computations of the rank, for $`n=13..17`$ and four primes;
  - the period, against the first convergent of norm $`\pm1`$, $`D\le2000`$.
- *With SymPy (`research/brocard/crosscheck_sympy.py`, SymPy 1.14.0, in CI).* None of the certificate's routines is used. Square-free parts, periods, Pell units, valuations and Legendre symbols all come from SymPy. Against the numbers printed in the record, it agrees on twelve checks:
  - Table 1.1;
  - the periods for $`2\le n\le20`$;
  - the Pell units;
  - Table 3.1;
  - Proposition 43.2 on 720 orders and on $`n!`$;
  - the failure at $`n=2`$;
  - Computation 2.9 for $`13\le n\le20`$;
  - the rank of 71 at $`n=13`$;
  - Lemma 5.1's counterexamples;
  - Proposition 6.1 with exact valuations (7136 cases);
  - Proposition 43.9 for every odd $`m<2000`$.
- *A caught bug.* Its first run reported 684 mismatches. The cross-check had compared $`V`$, the coefficient of $`\sqrt K`$, with SymPy's $`y`$, the coefficient of $`\sqrt{S^2K}`$; it should have compared $`V`$ with $`Sy`$. The failure printed its inputs and the bug was found at once. It is kept here as evidence that these checks can fail.

**43.14 (ledger: proved, checked, cited, open).**

| Statement | Status |
|---|---|
| Proposition 2.0, 2.0.2; Theorem 2.1 ($`n\ge2`$); Proposition 2.5 | Proved, elementary or classical |
| Proposition 3.1 = 43.2; Theorem 4.1 ($`n\ge3`$) | Proved (43.2–43.3). Checked on 3640 orders and $`3\le n\le20`$; with SymPy on 720 orders and $`4\le n\le14`$ |
| Propositions 6.1 and 6.5 (with equality, $`n\ge4`$) | Proved (43.3). Checked on $`K\le3000`$, $`k\le64`$ (88896 cases) and $`4\le n\le28`$; with SymPy, exact valuations, $`K\le500`$, $`k\le32`$ |
| Lemma 5.1, corrected | Proved (43.4). The counterexamples $`n=4,5`$ are checked by both programs |
| Proposition 7.1, and $`k\le n+1`$ for a fourth solution | Proved, given Bilu–Hanrot–Voutier (Cited) |
| Propositions 7.18, 7.23, 7.24, 7.25 (as fixed), 7.26, 7.29 | Proved |
| Proposition 43.7 | Proved. Checked for $`p=71,127`$, $`13\le n\le23`$ |
| Proposition 43.9 | Proved. Checked for odd $`m<20000`$ (SymPy: $`m<2000`$) |
| Corollary 4.3; Censuses 2.2–7.19; Computations 2.4–2.10 | Computations, exact, on the stated ranges |
| No solution for $`8\le n\le10^{15}`$, every type | Cited (Epstein–Glickman 2020), with Theorem 4.1 |
| Naciri (2025): its exact hypothesis | Cited, reading unconfirmed (Open 43.10(1)) |
| Brocard–Ramanujan for $`n>10^{15}`$ | Open (7.3, restated in 43.5) |

The reviewer asked for a list of statements that pass computation but still lack a complete proof. For Supplement 43 that list is empty: each general statement above has a written proof, and the programs check it.

**Floor, 13 October 2026.** No result of Supplement 43 changes. Its programs now check their own inputs, say what they establish, and agree with an independent implementation.

---


## 44. Supplement, 13 October 2026: a hunter for $`n!+1=m^2`$

A search program for Brocard's equation. For each $`n`$ it finds the least prime $`p>n`$ modulo which $`n!+1`$ is not a square. Such a $`p`$ is a witness that $`n!+1`$ is not a square in $`\mathbb Z`$. Wilson's theorem makes each test cost a prime gap of multiplications, however large $`n`$ is, so a window at $`10^{15}`$ costs about what a window at $`10^6`$ costs. In short:
- **From 1.** On $`[1,10^9]`$ the only solutions are $`n=4,5,7`$. This reproduces Berndt–Galway's bound (2000) by a different route, in 29 minutes on two cores.
- **Past the published bound.** On $`[10^{15}-10^6,\,10^{15}+10^8)`$ there is no solution. Every block was recomputed by an independent route, and the witnesses matched. With Epstein–Glickman (Cited), no solution for $`8\le n<10^{15}+10^8`$. That is a relative extension of $`10^{-7}`$, and it is recorded as that.
- **Census.** How many primes an $`n`$ needs before a witness follows the coin-flip model, once the prime $`p=n+1`$ is accounted for: Wilson's theorem makes that one useless ($`\chi^2`$ p-values $`0.10`$ and $`0.60`$).
- **Pell reading.** A witness $`p`$ says $`Y\not\equiv\pm1\pmod p`$ for the Pell unit $`X+Y\sqrt{n!}`$ (Lemma 44.3). The Pell layer also prunes on its own, exactly, through the kernel unit (Proposition 45.4). (Correction 45.3: this said "The Pell layer explains; it does not prune.")

Program: `scripts/brocard_hunter.py` (standard library; runs in Pydroid3, with a menu when started without arguments; `--selftest`, 25 checks, about 10 s). Version 44.2 (17 October 2026) changes only the interface: the menu explains and checks ranges (a start and an end below $`3\times10^{24}`$, not an exponent), reads $`10`$^$`15`$ as well as $`10`$**$`15`$, shows the time left, stops cleanly, and has "extend the search", which starts at the record's frontier $`10^{15}+10^8`$ and continues a log where it stopped. The engine and its digests are unchanged. Hunt logs, in `research/brocard/hunts/`: `contig7.jsonl` ($`[1,10^7]`$), `contig9.jsonl` ($`[1,10^9]`$) and `probe15.jsonl` (near $`10^{15}`$), with the route N outputs `contig9.verify.out` and `probe15.verify.out`.

### Part A. The method

**Lemma 44.1 (the test; classical).** If $`p`$ is an odd prime and $`\bigl(\tfrac{n!+1}{p}\bigr)=-1`$, then $`n!+1`$ is not a square. *Proof.* A square is a square modulo every prime. □

Only primes $`p>n`$ can be witnesses, since $`n!+1\equiv1\pmod p`$ for $`p\le n`$. The program records, for each $`n`$, the least witness among the first $`K=48`$ odd primes above $`n`$. An $`n`$ with none is a survivor. A survivor up to $`50000`$ is settled by computing $`n!+1`$ exactly; a larger one is reported, never discarded.

**Lemma 44.2 (Wilson reflection).** Let $`p`$ be an odd prime and $`0\le n<p`$. Then
```math
n!\equiv(-1)^{n+1}\bigl((p-1-n)!\bigr)^{-1}\pmod p .
```
Hence, with $`c=(p-1-n)!\bmod p`$ and $`s=(-1)^{n+1}`$,
```math
\Bigl(\frac{n!+1}{p}\Bigr)=\Bigl(\frac{c\,(c+s)}{p}\Bigr).
```
*Proof.* $`(p-1)!=n!\prod_{j=1}^{p-1-n}(p-j)\equiv n!\,(-1)^{p-1-n}(p-1-n)!`$, and $`(p-1)!\equiv-1`$ (Wilson). So $`n!\equiv(-1)^{p-n}c^{-1}`$, and $`(-1)^{p-n}=(-1)^{n+1}`$ because $`p`$ is odd. Then $`n!+1\equiv c^{-1}(c+s)`$, and $`\bigl(\tfrac{c^{-1}}{p}\bigr)=\bigl(\tfrac{c}{p}\bigr)`$. □

Consequences:
- **The first prime can be useless.** The prime $`p=n+1`$, when it is prime, is never a witness: there $`c=1`$ and $`s=-1`$, so $`p\mid n!+1`$. That is Wilson's theorem itself.
- **Cost.** For the primes just above $`n`$, $`p-1-n`$ is a few prime gaps, about $`\ln n`$ each. The engine walks the primes upward. Each prime tests every live $`n`$ below it, building $`(p-1-n)!`$ one factor at a time, largest $`n`$ first.
  - Measured: 6–8 multiplications and about $`2+1/\ln n`$ symbol evaluations per $`n`$, at every height from $`1`$ to $`10^{24}`$.
  - Speed per core: about $`360000`$ values of $`n`$ per second near $`10^7`$, and $`93000`$ near $`10^{15}`$.
- **Primes.** A segmented sieve by the primes below $`2^{16}`$. Above $`2^{32}`$ its survivors are confirmed by Miller–Rabin with the 13 prime bases up to 41. That test is deterministic below $`\psi_{13}=3317044064679887385961981`$ (Sorenson–Webster 2015, Cited), and the program refuses larger $`n`$.

**Lemma 44.3 (the Pell reading of a witness).** Let $`n\ge3`$ and let $`X+Y\sqrt{n!}`$ be the fundamental $`+1`$ Pell unit. If $`p>n`$ is a witness for $`n`$, then $`Y\not\equiv\pm1\pmod p`$.

*Proof.* If $`Y\equiv\pm1`$, then $`X^2=1+n!\,Y^2\equiv n!+1\pmod p`$, a square modulo $`p`$. □

- **What it says.** Brocard is $`Y=1`$ (Theorem 2.1(3)). Each witness excludes $`Y\equiv\pm1`$ at one prime.
- **Checked.** On $`3\le n\le20`$, with the exact units: the units match the continued fraction of $`\sqrt{n!}`$; the Brocard rows are exactly $`4,5,7`$, which have no witness among 64 primes; every other row has a witness $`p`$ with $`Y\bmod p\notin\{\pm1\}`$. At $`n=13`$: $`p=23`$, the third prime above 13, and $`Y\equiv3\pmod{23}`$.
- **What the Pell layer can reach.** The kernel unit $`\varepsilon_{K_n}`$ is cheap to compute: the period of $`\sqrt{K_{21}}`$ is $`36`$, and $`\ln K_n`$ is about $`0.6n`$. It decides every $`n`$ up to the thousands exactly (Proposition 45.4), but it cannot reach the frontier: at $`n=10^{15}`$, $`\sqrt{K_n}`$ has about $`10^{14}`$ digits. Past $`10^9`$, the sieve is still the only route. (Correction 45.3: this said the unit is out of reach past $`n\approx20`$, citing the period of $`\sqrt{21!}`$, $`13469268`$. That period belongs to $`\sqrt{n!}`$, not to $`\sqrt{K_n}`$. It also said $`v`$ and $`k`$ are not available for large $`n`$.)

**The published searches.**
- Berndt and Galway (2000) call $`n`$ a candidate if $`n!+1`$ is a residue or $`0`$ for each of the first 40 primes after $`10^9`$, computing modulo those primes. That is route F below.
- Epstein and Glickman (2020) reached $`10^{15}`$ with an algorithm they describe as similar to Matson's (2017): 50 test primes, five months on a 32-core machine. Their hardest $`n`$ passed 49 of 50 tests.
- Matson's paper could not be read here: the archived copy is blocked. Whether it also uses the reflection is not known, and nothing is claimed new about the method. What the reflection gives is a cost per $`n`$ that does not grow with the height of the window.

### Part B. The program and its checks

Four routes compute the same witnesses in different ways:

| Route | $`n!\bmod p`$ | Primes | Symbol | Used for |
|---|---|---|---|---|
| W, the engine | reflection; $`(p-1-n)!`$ built up once per prime | segmented sieve, Miller–Rabin above $`2^{32}`$ | Euler below $`2^{31}`$, Jacobi above | every run |
| F, Berndt–Galway | forward product from 1 | 40 primes above the range, trial division | Jacobi | self-test, $`[1,20000]`$ |
| N, naive | reflection; $`(p-1-n)!`$ from scratch at every test | its own scan and its own primality routine | Jacobi below $`2^{31}`$, Euler above | self-test; recomputes logged blocks |
| D, direct | $`n!`$ itself | none needed | Jacobi | self-test, every witness for $`n\le3000`$ |

Route D needs neither Wilson's theorem nor a primality test: a Jacobi symbol $`-1`$ proves that $`n!+1`$ is not a square modulo $`p`$, for any odd $`p`$.

**Self-test (`--selftest`).** Twenty-two checks, about ten seconds:
- **Primes.** Both primality routines agree with trial division below $`200000`$. Nine strong pseudoprimes, up to $`\psi_{12}`$, and four Carmichael numbers are rejected. The routine refuses $`\psi_{13}`$. The segmented sieve agrees with the primality routine at $`10^{12}`$ and $`10^{15}`$.
- **Symbols.** The Jacobi symbol agrees with Euler's criterion on random residues, primes from 3 to $`10^{20}`$.
- **Lemma 44.2.** Checked for every odd prime $`p<1500`$ and every $`n<p`$. Remark 44.6.2 is checked for every odd prime $`p<3000`$ and offset $`m<60`$, against $`n!`$ computed directly.
- **The routes.** On $`[1,20000]`$, route W leaves exactly $`4,5,7`$, each an exact solution, and route F eliminates exactly the same $`n`$. Route D confirms every witness for $`n\le3000`$. Route N reproduces every witness and every count of primes tried, in windows at $`1,10^6,10^9,10^{12},10^{15},10^{18},10^{20}`$ and $`10^{24}`$.
- **Survivors.** With $`K=6`$, survivors appear (about $`2^{-6}`$ of a window) and routes W and N agree on them.
- **Certificates.** Certificates for $`[1,5000]`$ and $`[10^{15}-2000,10^{15}+2000]`$ verify. One altered witness is rejected, and the verifier names its $`n`$.
- **Lemma 44.3.** Checked on $`3\le n\le20`$.

**Certificates.** `--cert FILE` writes, for every $`n`$ of a range, the offset $`p-n`$ of its witness. `--verify-cert FILE` checks each witness from scratch: $`p`$ prime, and $`\bigl(\tfrac{n!+1}{p}\bigr)=-1`$ by the reflection, with the Jacobi symbol. Every $`n`$ without a witness must be an exact solution. A certificate therefore proves "no solution in $`[a,b]`$ other than those listed", given Wilson's theorem, the primality test and the symbol.

**Hunts.** `--hunt A B --log FILE` works in blocks and resumes where it stopped. Each block writes one JSON line: counts; survivors with their exact status; how many $`n`$ needed $`j`$ primes, for each $`j`$; the hardest $`n`$; and a SHA-256 digest of the block's witnesses. `--verify-log` recomputes blocks with route N and compares digests. `--report` prints coverage, solutions and the census. A certificate for $`10^8`$ values would be hundreds of megabytes, so the large runs keep digests, and route N is the second derivation.

### Part C. Runs (13 October 2026; two cores, Python 3.13)

**Computation 44.4 ($`[1,10^9]`$).**
- **Result.** Every $`n\le10^9`$ other than $`4,5,7`$ has a witness among the first 48 primes above it. The solutions $`4,5,7`$ are settled exactly: $`m=5,11,71`$.
- **Hardest $`n`$.** The hardest non-solution is $`n=826267555`$: its witness is the 31st prime above it, $`p=826268243`$.
- **Primes per $`n`$.** $`2.0507`$ on average. The runner-up is $`n=724128809`$, with 30. The single-$`n`$ route confirms both.
- **Time.** $`3468`$ s of engine time, 29 minutes on two workers.
- **Second derivation.** Route N recomputed 60 randomly chosen blocks of $`10^6`$ values, and all 60 digests match.

This reproduces Berndt–Galway's $`10^9`$ by a different route.

**Computation 44.5 ($`[10^{15}-10^6,\,10^{15}+10^8)`$).**
- **Result.** All $`101000000`$ values have a witness. None needed more than 30 primes.
- **Second derivation.** Route N recomputed all 101 blocks, and every digest matches.
- **Hardest $`n`$.** $`n=1000000075736931`$, whose witness is the 30th prime above it, $`p=1000000075737797`$. The single-$`n`$ route (`--at`) confirms it. The runners-up need 27, 26 and 26 primes.
- **Primes per $`n`$.** $`2.0290`$ on average.
- **Time.** $`1090`$ s of engine time and about $`2400`$ s for route N, both summed over blocks; about 30 minutes of wall time on two cores.
- **The junction.** Epstein–Glickman report "the first $`10^{15}`$" values tested (Cited). The run starts $`10^6`$ below $`10^{15}`$, so the junction does not depend on whether their bound is inclusive. Together: **no solution of $`n!+1=m^2`$ for $`8\le n<10^{15}+10^8`$**.
- **Scale.** The gain is $`10^8`$ values on top of $`10^{15}`$, a relative $`10^{-7}`$. It is recorded for what it is: the first values past the published bound, checked twice.

**Computation 44.6 (the census of primes needed).**
- **Model.** Each prime above $`n`$ is a witness with probability $`\tfrac12`$, independently. The one exception is $`p=n+1`$, which is never a witness (Lemma 44.2).
- **Prediction.** An $`n`$ with $`n+1`$ composite needs $`j`$ primes with probability $`2^{-j}`$. An $`n`$ with $`n+1`$ prime needs $`j\ge2`$, with probability $`2^{-(j-1)}`$. So the mean is $`2+w`$, where $`w`$ is the share of $`n`$ with $`n+1`$ an odd prime.

| Window | $`n`$ with $`n+1`$ prime | Predicted mean $`2+w`$ | Observed | $`\chi^2`$ | dof | p |
|---|--:|--:|--:|--:|--:|--:|
| $`[1,10^7]`$ | $`664578`$ | $`2.0665`$ | $`2.0663`$ | $`14.31`$ | 19 | $`0.77`$ |
| $`[1,10^9]`$ | $`50847533`$ | $`2.0508`$ | $`2.0507`$ | $`35.43`$ | 26 | $`0.10`$ |
| $`[10^{15}-10^6,10^{15}+10^8)`$ | $`2922847`$ | $`2.0289`$ | $`2.0290`$ | $`20.67`$ | 23 | $`0.60`$ |

The coin-flip heuristic, which every published search relies on for its efficiency, fits in all three windows. The correction for $`p=n+1`$ is not cosmetic. Without it the same histograms give $`\chi^2=44376`$ ($`[1,10^7]`$, 19 dof) and $`\chi^2=84765`$ (near $`10^{15}`$, 23 dof), and the predicted mean is off by $`w`$, about 200 standard errors near $`10^{15}`$.

**Logged 44.6.1 (two low bins at $`10^9`$).** In $`[1,10^9]`$ the overall fit is $`p=0.10`$, but two bins sit about $`3\sigma`$ low: $`j=3`$ ($`131321149`$ against $`131355941`$, $`z=-3.0`$) and $`j=6`$ ($`z=-3.4`$). Split into ten chunks of $`10^8`$, the $`j=3`$ deficit appears in all ten. Near $`10^{15}`$ the same bins give $`z=-0.4`$ and $`+0.8`$. The bins were picked after looking, among some twenty-five, so this is Logged, not promoted. A candidate mechanism, not tested: the verdict of $`p`$ on $`n`$ depends only on $`m=p-1-n`$ and $`p`$ (Remark 44.6.2), and the primes above one $`n`$ are tied together by local conditions (which of their neighbours are prime), so the flips need not be exactly independent. Such an effect should shrink as $`n`$ grows, which would fit its absence near $`10^{15}`$.

**Remark 44.6.2 (the verdict depends only on the offset).** By Lemma 44.2, with $`m=p-1-n`$ (and $`m\equiv n\pmod 2`$),
```math
\Bigl(\frac{n!+1}{p}\Bigr)=\Bigl(\frac{A_m}{p}\Bigr),\qquad A_m=m!\,\bigl(m!-(-1)^m\bigr),
```
an integer that depends on $`m`$ alone, and is not a square for $`m\ge1`$ (its two factors are coprime, and $`m!`$ is a square only for $`m\le1`$). By quadratic reciprocity, $`p\mapsto(A_m/p)`$ is a Dirichlet character, so for each fixed $`m`$, half the primes are witnesses at offset $`m`$ (Dirichlet). That part of the coin-flip model is a theorem; only the independence along one $`n`$'s primes is heuristic. The first values: $`A_0=0`$ (Wilson), $`A_1=A_2=2`$, $`A_3=42`$, $`A_4=24\cdot23`$, $`A_5=120\cdot11^2`$, $`A_7=5040\cdot71^2`$. At the odd offsets $`m=5,7`$, $`m!+1`$ is a square, by Brocard itself, so for $`p\ne11,71`$ the verdict is the kernel character $`(K_m/p)`$: $`(30/p)`$ and $`(35/p)`$ (Identity 1.1).

**Remark 44.7 (near misses depend on the primes).** Epstein–Glickman's hardest $`n`$, $`602723832772967`$, passed 49 of their 50 fixed test primes. Here the first prime above it, $`602723832772979`$, is already a witness. How many tests an $`n`$ survives depends on the primes chosen. Under the model, the hardest $`n`$ among $`L`$ values needs about $`\log_2L`$ primes: 25 observed at $`L=10^7`$ ($`\log_2L\approx23`$), 31 at $`L=10^9`$ ($`\approx30`$), and 30 at $`L\approx10^8`$ near $`10^{15}`$ ($`\approx27`$). No $`n`$ is close to a solution in any sense the sieve measures.

### Grade and scope

- **Grade.**
  - 44.1–44.3 are Lemmas, proved; they are classical or elementary.
  - 44.4 and 44.5 are Computations. Every witness is a proof given Wilson's theorem, the primality test (Sorenson–Webster, Cited) and the symbol; route N derived the same witnesses independently.
  - The bound $`8\le n<10^{15}+10^8`$ is Cited (Epstein–Glickman) together with Computation 44.5.
  - 44.6 is a Computation of a heuristic model's fit; the model is a heuristic, not a theorem. 44.6.1 is Logged; 44.6.2 is a Remark, proved.
  - 44.7 is a Remark.
- **Not new.** The quadratic-residue sieve (Berndt–Galway 2000; Matson 2017; Epstein–Glickman 2020), Wilson's theorem, and the deterministic Miller–Rabin bound.
- **New here, as far as we know:**
  - the program, with four independent routes, certificates and resumable logs, in standard-library Python;
  - the first $`10^8`$ values past the published bound, checked twice;
  - the census with the correction for $`p=n+1`$, and the offset form 44.6.2.
- **What does not change.** Open 7.3 is untouched. The combined computational bound is now $`10^{15}+10^8`$, and nothing here bears on a proof.
- **For CI.** `scripts/claims_index.py` (42.7) requires every program a supplement cites to run in CI. Add `python3 scripts/brocard_hunter.py --selftest` to the certificate workflow before this supplement is merged, or the index fails.
- **Open 44.8.**
  1. Going further needs compiled code, and buys little (Proposition 45.6). At about $`10^5`$ values per core-second near $`10^{15}`$, Python covers roughly $`8\times10^9`$ values per core-day. A tenfold extension of the published bound is a multi-core-year job, even compiled.
  2. Read Matson (2017) for the method actually used.
  3. Open 43.10(1) on Naciri (2025) is unchanged: the published abstract still reads "$`x\pm1`$ is a $`k`$-free integer".

**Floor, 13 October 2026.** No Brocard solution for $`8\le n\le10^9`$ (Computation 44.4, reproducing Berndt–Galway), or for $`10^{15}-10^6\le n<10^{15}+10^8`$ (Computation 44.5); with Epstein–Glickman, none for $`8\le n<10^{15}+10^8`$. Open 7.3 is unchanged.

---


## 45. Supplement, 14 October 2026: what would shrink the search

The search space for $`n!+1=m^2`$ is infinite, and no amount of searching makes it finite. Only a theorem that bounds $`n`$, conditional or not, can shrink it. This supplement sorts the candidate tools into those that cannot work, those that work conditionally, and those that would need new mathematics. In short:
- **No congruence can do it.** For $`n\ge4`$, $`n!+1`$ is a square in $`\mathbb Z_p`$ for every prime $`p\le n`$ (45.1). Modulo a fixed $`M`$, whether $`5040`$, $`71^2`$ or $`630`$, every large $`n`$ gives $`n!+1\equiv1`$. Only primes above $`n`$ see anything, and those are what the sieve reads.
- **The Pell reduction, sharpened.** A solution has exponent $`j\in\{1,2\}`$ or $`3\le j\le(n+2)/4`$ (45.2), a quarter of the bound $`k\le n+1`$ of 7.13. On $`8\le n\le28`$ no Type C window survives; Computation 7.19 had left $`n=10`$ and $`14`$.
- **Correction to Supplement 44.** The Pell layer does prune. The kernel unit $`\varepsilon_{K_n}`$ is cheap to compute, and an exact test built on it excludes every $`8\le n\le 8000`$ without the sieve (45.4). From $`n=29`$ on, the reason is always the same: $`\varepsilon_{K_n}`$ is already larger than $`2\sqrt{n!}+2`$.
- **Conditionally, the problem is closed.** Baker's explicit abc conjecture forces $`n<e\cdot4^{14}\approx7.3\times10^8`$, inside Computation 44.4, so the only solutions are $`4,5,7`$. Bolvardizadeh (2022) proved this first; 45.5 reproduces it.
- **What more searching buys.** Going from $`10^9`$ to $`10^{15}`$ only raises the abc exponent that would suffice from $`1.81`$ to $`1.89`$ (45.6). Heuristically, the expected number of solutions with $`n\ge30`$ is $`10^{-13}`$ (45.7).
- **The open target.** Prove $`\varepsilon_{K_n}>2\sqrt{n!}+2`$ for every $`n\ge29`$ (Open 45.8). That is a statement about regulators, or equivalently class numbers, of one explicit family of real quadratic fields, and it implies Brocard.

Program: `scripts/brocard_bounds.py` (standard library; `--selftest`, 25 checks, about 11 s; `--kernel-test N` runs 45.4 on $`4\le n\le N`$). Log of the run to $`8000`$: `research/brocard/kernel_unit_8000.out`.

### Part A. Why congruences cannot shrink it

**Proposition 45.1 (local blindness).** Let $`n\ge4`$.
1. For every prime $`p\le n`$, $`n!+1`$ is a square in $`\mathbb Z_p`$.
2. For every modulus $`M`$ and every $`n\ge n_0(M)`$, the least $`n`$ with $`M\mid n!`$, we have $`n!+1\equiv1\pmod M`$, a square.

*Proof.* (1) For odd $`p\le n`$, $`n!+1\equiv1\pmod p`$, a nonzero square, so Hensel's lemma lifts it to $`\mathbb Z_p`$. For $`p=2`$, $`8\mid n!`$ when $`n\ge4`$, and an integer $`\equiv1\pmod8`$ is a square in $`\mathbb Z_2`$. (2) This is immediate. □

- **What it means.** A local obstruction to $`n!+1=m^2`$ can only come from a prime $`p>n`$, and the prime depends on $`n`$. That is exactly the sieve's witness (44.1). For each offset $`p-1-n`$, the verdict is a Dirichlet character in $`p`$ (44.6.2). No residue condition on $`n`$ itself can exclude infinitely many $`n`$.
- **For the framework.**
  - Modulo $`5040`$, $`n!+1\equiv1`$ for every $`n\ge7`$; modulo $`71^2`$, for every $`n\ge142`$.
  - So the $`\mathbb Z/5040\mathbb Z`$ and $`71^2`$ material records the solution $`7!+1=71^2`$ and cannot separate any larger $`n`$ from a solution.
  - Checked: (1) for $`4\le n\le300`$; (2) for $`M=5040,\,71^2,\,630,\,210,\,720720`$, with $`n_0=7,142,7,7,13`$.

### Part B. The Pell reduction, sharpened, and what it can compute

Notation as in §§3–7. $`n!=S_n^2K_n`$; $`\varepsilon=\varepsilon_{K_n}=u+v\sqrt{K_n}`$ is the fundamental unit of $`\mathbb Z[\sqrt{K_n}]`$; $`\eta=\varepsilon`$ if $`N(\varepsilon)=+1`$, and $`\eta=\varepsilon^2`$ otherwise. If $`n!+1=m^2`$, then $`m+S_n\sqrt{K_n}=\eta^j`$ for some $`j\ge1`$. For norm $`+1`$, $`j`$ is the conductor index $`k`$ (Theorem 4.1).

**Proposition 45.2 (the conductor bound).** Let $`n\ge4`$ and $`n!+1=m^2`$. Then $`j\in\{1,2\}`$ or $`3\le j\le(n+2)/4`$.

*Proof.* Write $`\eta=u'+v'\sqrt{K}`$, with $`u'\ge2`$ since $`K\ge3`$. Then $`\eta^j=U'_j+v'U_j\sqrt K`$, where $`U_j`$ is the Lucas sequence with $`P=2u'`$, $`Q=1`$ and discriminant $`D=4Kv'^2`$. The solution gives $`v'U_j=S_n`$, so $`U_j\mid S_n`$. Every prime factor of $`S_n`$ is at most $`n/2`$, since $`\nu_p(n!)=1`$ for $`n/2<p\le n`$.

Suppose $`j\ge3`$. Then $`U_j`$ has a primitive prime divisor $`p`$: $`p\mid U_j`$, and $`p`$ divides neither $`D`$ nor $`U_1\cdots U_{j-1}`$.
- For $`j\ge7`$ this is Carmichael's theorem for real Lucas sequences (1913, as stated by Bilu–Hanrot–Voutier 2001; the only real exception with $`j\ne1,2,6`$ has $`Q=-1`$).
- For $`j=3,4,5,6`$ it is checked by hand, through the new factors $`4u'^2-1`$, $`2u'^2-1`$, $`16u'^4-12u'^2+1`$ and $`4u'^2-3`$. Every prime factor of the new factor is primitive, except a prime dividing $`j`$. That prime is $`3`$ for $`j=3,6`$ and $`5`$ for $`j=5`$; $`2u'^2-1`$ is odd.
  - None of the factors is a power of that prime. $`(2u'-1)(2u'+1)=3^a`$ forces $`u'=1`$; $`9\nmid4u'^2-3`$; and $`5`$ divides $`16u'^4-12u'^2+1`$ at most once, while the factor exceeds $`5`$.
  - The primitivity claims follow from $`\gcd(U_j,U_i)=U_{\gcd(i,j)}`$ and from the gcd with $`D`$ dividing $`j`$.

Since $`p\nmid D`$, $`p`$ is odd and unramified, and $`\eta`$ has norm $`1`$ in $`(\mathbb Z[\sqrt K]/p)^\times`$. That norm-one group has order $`p-(K/p)`$, so $`\eta^{p-(K/p)}=1`$ there. Since $`p\mid U_r\iff\eta^{2r}=1`$, the rank of $`p`$ divides $`(p-(K/p))/2`$. This is the rank halving that $`Q=1`$ allows. Primitivity makes the rank exactly $`j`$. So $`2j\mid p\mp1`$, and $`p\ge2j-1`$. With $`p\le n/2`$, this gives $`j\le(n+2)/4`$. □

- **Relation to the record.** This is Lehmer's index bound (Proposition 7.32) applied with the primes up to $`n/2`$, the primes of $`S_n`$. For $`n\ge2\cdot10^6`$, Theorem 46.3 sharpens the bound to $`j\in\{1,2,3,6\}`$. The record cited Lehmer but bounded $`k`$ only by $`n+1`$, through Bilu–Hanrot–Voutier with $`p\ge k-1\le n`$ (7.6, 7.13). Rank halving and the $`(n/2)`$-smoothness of $`S_n`$ each give a factor of 2.
- **Checked.**
  - Rank halving for $`n=7,\dots,20`$ and every odd prime $`p<3000`$ prime to $`2Kv`$ (5952 pairs).
  - Primitive parts of $`U_k(2u,1)`$ are $`>1`$ and $`\equiv\pm1\pmod{2k}`$, for $`2\le u\le300`$ and $`3\le k\le40`$.
  - The cases $`k=3,\dots,6`$ for $`2\le u\le10^4`$.
  - At $`n=13`$: the rank of $`71`$ is $`12`$ (43.6), and $`71\equiv-1\pmod{24}`$.

**Computation 45.2.1 (conductors to $`n=28`$, and the Type C windows).**
- **The conductors.** $`k`$ is computed as the lcm of the indices of the prime powers of $`S_n`$. It agrees with Table 3.1 and Computations 7.12 and 2.8 for $`n\le21`$, and with direct iteration modulo $`S_n`$ for $`n\le20`$. Minimality is checked by fast powers modulo $`S_n`$ for every $`n\le28`$.
- **New values.** $`k=362880,\ 241920,\ 290304,\ 1451520,\ 14515200,\ 43545600,\ 87091200`$ for $`n=22,\dots,28`$; $`v\mid S_n`$ at $`n=22,26,27`$.
- **Type C windows.** With $`v\mid S_n`$ and $`3\le k\le n+1`$ (7.19), the windows on $`8\le n\le28`$ are $`n=10,14`$. Under 45.2 ($`3\le k\le(n+2)/4`$) there are none.
- **$`k\in\{1,2\}`$.** This occurs only at $`n=11`$, where $`k=2`$ and $`2uv\ne S_{11}`$ (Census 5.3).
- **Norm $`-1`$.** It occurs only at $`n=6`$ (Remark 7.10).

**Correction 45.3 (Supplement 44, "Why the Pell layer does not prune").** That paragraph said the unit is out of reach past $`n\approx20`$, citing the period of $`\sqrt{21!}`$, $`13469268`$. That period belongs to $`\sqrt{n!}`$, not to $`\sqrt{K_n}`$.
- **The kernel is small.** $`K_n`$ is the square-free part of $`n!`$. For $`60\le n\le10^4`$, $`\ln K_n`$ lies between about $`0.6n`$ and $`0.69n`$; the alternating sum $`\theta(n)-\theta(n/2)+\theta(n/3)-\cdots`$ tends to $`n\ln2`$. The period of $`\sqrt{K_{21}}`$ is $`36`$; that of $`\sqrt{K_{90}}`$ is about $`1.1\times10^7`$.
- **What the Pell layer can do.** It can test $`n`$ up to the thousands exactly (45.4). It cannot reach the frontier: at $`n=10^{15}`$, $`\sqrt{K_n}`$ has about $`10^{14}`$ digits.
- **What is corrected.** The paragraph and the summary line "explains; it does not prune" are corrected in place. Lemma 44.3 is unchanged.

**Proposition 45.4 (the kernel-unit test).** Let $`n\ge4`$.
1. If $`\varepsilon_{K_n}>2\lfloor\sqrt{n!}\rfloor+2`$, then $`n!+1`$ is not a square.
2. In particular, $`n!+1`$ is not a square if some convergent $`p_i/q_i`$ of $`\sqrt{K_n}`$, before the end of the first period, has $`p_i>2\lfloor\sqrt{n!}\rfloor+2`$.
3. Otherwise $`\varepsilon`$ is known exactly, and $`n!+1`$ is a square iff some power $`\varepsilon^j`$ has $`\sqrt K`$-coefficient $`S_n`$ and rational part $`m`$ with $`m^2=n!+1`$. Only the $`j`$ with $`\varepsilon^{j}\le 2\sqrt{n!}+2`$ need checking.

*Proof.* A solution makes $`m+S_n\sqrt{K_n}>1`$ a unit of norm $`1`$ in $`\mathbb Z[\sqrt{K_n}]`$, so it equals $`\varepsilon^j`$ with $`j\ge1`$. Hence $`\varepsilon\le m+\sqrt{n!}<2\lfloor\sqrt{n!}\rfloor+2`$, which proves (1). For (2), $`\varepsilon=p_{\ell-1}+q_{\ell-1}\sqrt K>p_{\ell-1}\ge p_i`$ for $`i\le\ell-1`$, where $`\ell`$ is the period. (3) is Theorem 4.1. □

The test uses integers only: no floating point and no sieve.

**Computation 45.4.1 (the Pell route alone, $`4\le n\le 8000`$).**
- **Solutions.** Exactly $`n=4,5,7`$, with $`m+\sqrt{n!}=\varepsilon,\ \varepsilon,\ \varepsilon^2`$.
- **Exact powers.** The period ends before any convergent passes $`2\sqrt{n!}+2`$, so exact powers are needed, at exactly $`n=4,\dots,19`$ and $`22,23,26,27,28`$. Each is decided by part (3).
- **Every other $`n`$.** $`n=20,21,24,25`$ and every $`29\le n\le8000`$ are excluded by part (2): a convergent of $`\sqrt{K_n}`$ passes $`2\sqrt{n!}+2`$ before the period ends.
- **Time.** $`1.2`$ s to $`n=1000`$, $`50`$ s to $`3000`$, $`2000`$ s (33 minutes) to $`8000`$. The cost grows roughly like $`n^3`$.

This is a second proof that there is no solution for $`8\le n\le 8000`$. It shares nothing with the sieve: no prime above $`n`$, no Legendre symbol and no Wilson's theorem. It extends Corollary 4.3 ($`8\le n\le14`$) by the framework's own route.

**Remark 45.4.2 (how large the margin is).** Let $`R_n=\ln\varepsilon_{K_n}`$ and $`T_n=\ln(2\sqrt{n!})`$. The full regulators give these ratios $`R_n/T_n`$:

| $`n`$ | 20 | 28 | 29 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $`R_n/T_n`$ | 3.64 | 0.915 | 2.91 | 2.39 | 44.3 | $`1.9\times10^3`$ | $`4.0\times10^3`$ | $`4.5\times10^4`$ | $`8.4\times10^4`$ |

- **The trivial bound is not enough.** The bound $`R\ge\tfrac12\ln K`$ covers only $`0.15`$–$`0.25`$ of $`T_n`$ on this range, so it cannot replace the computation.
- **The two regimes.** Near $`n=30`$ the margin is a factor of 2–3; from $`n\approx50`$ it is enormous. For small $`n`$, Brocard is decided by the exact powers; for large $`n`$, the kernel unit is simply too big.

### Part C. Conditional and quantitative bounds

**Theorem 45.5 (Bolvardizadeh 2022; reproduced).** Assume Baker's explicit abc conjecture (2004): for coprime $`a+b=c`$ with $`N=\mathop{\mathrm{rad}}\nolimits (abc)`$ and $`\omega=\omega(N)`$, $`c<\tfrac65N(\log N)^\omega/\omega!`$. Then the only solutions of $`n!+1=m^2`$ are $`n=4,5,7`$.

*Proof.* Laishram and Shorey (2012, Theorem 1) show that the conjecture implies $`c<N^{7/4}`$. Take $`(a,b,c)=(1,n!,m^2)`$. These are pairwise coprime, since $`m^2\equiv1\pmod p`$ for every $`p\le n`$. Then
```math
N=\mathop{\mathrm{rad}}\nolimits (n!)\mathop{\mathrm{rad}}\nolimits (m)\le e^{\theta(n)}m .
```
So $`m^2<(e^{\theta(n)}m)^{7/4}`$, which gives $`\ln m<7\theta(n)`$ and hence $`\ln n!<14\,\theta(n)`$. Two classical bounds finish it:
- $`\prod_{p\le n}p<4^n`$, so $`\theta(n)<n\ln4`$;
- $`\ln n!\ge n\ln n-n+1`$.

Together they force $`\ln n-1<14\ln4`$, that is, $`n<e\cdot4^{14}=7.297\times10^8`$. Computation 44.4 leaves only $`4,5,7`$ below $`10^9`$. □

- **Sharper constant.** With Rosser–Schoenfeld's $`\theta(x)<1.01624x`$, the bound becomes $`n<4.104\times10^6`$. The true crossing of $`\ln n!=14\theta(n)`$ is at $`n\approx3.25\times10^6`$, computed in floating point.
- **Grade.** Theorem, conditional, Cited (Bolvardizadeh, M.Sc. thesis, Lethbridge, 2022–23; Laishram–Shorey 2012). The computational half is our own Computation 44.4, independent of Berndt–Galway.

**Proposition 45.6 (what a search bound buys).** Let $`B\ge10^9`$, and set $`r=(\ln B-1)/1.01624`$ and $`\varepsilon_B=(r-2)/(r+2)`$.
1. If $`c<\mathop{\mathrm{rad}}\nolimits (abc)^{1+\varepsilon_B}`$ for every triple $`(1,n!,n!+1)`$ with $`n\ge B`$, then there is no solution with $`n\ge B`$.
2. Equivalently, a solution with $`n\ge B`$ would be an abc triple of quality at least $`1+\varepsilon_B`$.

*Proof.* As in 45.5, a solution has quality at least $`2L/(\theta+L)`$, with $`L=\ln m`$. Rosser–Schoenfeld and $`\ln n!\ge n\ln n-n+1`$ give $`L/\theta\ge r/2`$, and $`2L/(\theta+L)`$ increases with $`L/\theta`$. □

| Search bound $`B`$ | $`10^9`$ | $`10^{15}`$ | $`10^{16}`$ | $`10^{18}`$ |
|---|--:|--:|--:|--:|
| Quality a new solution needs, $`1+\varepsilon_B`$ | 1.813 | 1.886 | 1.893 | 1.904 |

- **The record.** The largest known quality is $`1.6299`$, from $`2+3^{10}\cdot109=23^5`$ (Reyssat). The known solutions are not abc hits at all: their qualities are $`0.946`$, $`0.827`$ and $`0.887`$.
- **The return on searching.** A tenfold extension of the published search moves the needed quality from $`1.886`$ to $`1.893`$. At Epstein–Glickman's rate (32 cores for five months per $`10^{15}`$), it costs about 120 core-years.

**Remark 45.7 (heuristic count).** Model $`n!+1`$ as a random integer that is a square locally at every $`p\le n`$, as 45.1 forces. The chance that it is a square is about $`2^{\pi(n)}/\sqrt{n!}`$.
- **The sums.** Summed from $`N`$, this gives $`10^{-0.9}`$ for $`N=8`$, $`10^{-4.1}`$ for $`N=15`$, $`10^{-7.3}`$ for $`N=21`$ and $`10^{-13.0}`$ for $`N=30`$. At $`N=10^9`$ the first term alone is $`10^{-4.27\times10^9}`$.
- **What it means.** Under any reasonable heuristic, the search beyond $`n\approx20`$ carries no evidence that the record lacks. It is a heuristic, not a theorem.

### Part D. What a proof would have to do

**Open 45.8 (the kernel unit is too large).** Prove that, for every $`n\ge29`$,
```math
\ln\varepsilon_{K_n}>\ln\bigl(2\lfloor\sqrt{n!}\rfloor+2\bigr).
```
Equivalently: $`x^2-K_ny^2=1`$ has no solution with $`1<x\le2\sqrt{n!}+2`$.
- **Status.** True for $`29\le n\le 8000`$ (45.4.1). With 45.4.1 for $`n\le28`$, it implies Brocard–Ramanujan. It is strictly stronger than Brocard, and false at 20 of the 21 exact-power values $`n\le28`$: all but $`n=8`$ (Correction 47.5; this line said all 21).
- **The class-number reading.** By Dirichlet's class number formula for the order $`\mathbb Z[\sqrt{K_n}]`$, $`h\,R=\sqrt{K_n}\,L(1,\chi_{4K_n})`$. So Open 45.8 says the class number is less than about $`\sqrt{K_n}\,L(1,\chi)/T_n`$. Here $`\sqrt{K_n}`$ lies between $`e^{0.3n}`$ and $`e^{0.35n}`$ for $`60\le n\le10^4`$, and $`T_n\approx\tfrac12n\ln n`$. Genus theory forces only a factor $`2^{\omega(K_n)-1}`$, and $`\omega(K_n)\approx0.77\,n/\ln n`$ on $`200\le n\le10^4`$. (Supplement 47 computes these class groups: $`h^+=2^{\mu_n-1}g_n`$ with $`g_n`$ small, and for $`n\ge7`$ Open 45.8 is the bound $`g_n<G_n`$ of Proposition 47.2.)
- **Why it is hard.** Proving it needs either a lower bound for regulators of an explicit family that beats $`\tfrac12\ln K`$ by a factor of about $`\ln n`$, or upper bounds for its class numbers together with an effective lower bound for $`L(1,\chi)`$. Siegel's lower bound is ineffective. No known method gives either.
- **Why it is the right target.** It turns Brocard, a question about one integer $`m`$ per $`n`$, into a question about the size of a single invariant per $`n`$. That invariant has a theory, the class number formula and Cohen–Lenstra heuristics, and a polynomial-time test.

**Remark 45.9 (why transcendence methods do not apply directly).**
- **The linear form.** By 7.7(2), a solution splits the odd part of $`n!`$ into coprime $`a,b`$ with $`|2^{e-2}b-a|=1`$, where $`e=\nu_2(n!)`$. So the linear form
```math
\Lambda=(e-2)\ln2+\sum_{p\in B}\nu_p(n!)\ln p-\sum_{p\in A}\nu_p(n!)\ln p
```
satisfies $`0<|\Lambda|\approx2/\sqrt{n!}`$.
- **Baker–Matveev.** Their lower bound for a nonzero form in $`t`$ logarithms (Matveev 2000) has the shape $`\exp(-c\,30^t t^{4.5}\log n\prod\log p_i)`$. With $`t=\pi(n)`$, it is vastly smaller than $`1/\sqrt{n!}`$, so it gives nothing. The number of primes grows with $`n`$. That growth is what separates Brocard from the $`S`$-unit equations those methods solve.

**The cited frontier.**
- **Counting.** The number of solutions with $`n\le N`$ is $`o(N)`$ (Berend–Osgood 1992) and $`\ll N^{33/34}`$ (Bui–Pratt–Zaharescu 2022). These are density statements; they cannot be used to skip any given $`n`$.
- **Finiteness.** Finiteness follows from weak Szpiro (Overholt 1993) or from abc, with no explicit bound. Explicit forms give 45.5.
- **Partial results.** Naciri (2025) gives finiteness under hypotheses on $`m\pm1`$ (Open 43.10(1)).

### Grade and scope

- **Grade.**
  - 45.1, 45.2, 45.4 and 45.6 are Propositions, proved; 45.2 uses Carmichael's theorem (Cited).
  - 45.2.1 and 45.4.1 are Computations, exact.
  - 45.3 is a Correction to Supplement 44.
  - 45.5 is a Theorem, conditional, Cited and reproduced.
  - 45.7 is a heuristic Remark. 45.9 is a Remark.
  - 45.8 is Open.
- **New here, as far as we know:**
  - the bound $`j\le(n+2)/4`$;
  - the kernel-unit test, and the independent proof that there is no solution for $`8\le n\le 8000`$;
  - Open 45.8, the reformulation of Brocard as a regulator lower bound;
  - the table of what each search bound buys in abc terms.
- **Not new.** The local argument, Lehmer's method, the conditional theorem, and the counting results.
- **For CI.** Add `python3 scripts/brocard_bounds.py --selftest` to the certificate workflow (42.7).
- **For the framework.**
  - Stop reading Brocard through fixed moduli (45.1).
  - Stop extending the sieve as mathematics (45.6, 45.7).
  - Keep the Pell machinery, in the form of 45.2 and 45.4. It is now an exact test, and it points to a definite open problem (45.8).

**Floor, 14 October 2026.**
- **Unconditionally.** No solution for $`8\le n\le8000`$ by the Pell route alone (45.4.1); for $`8\le n\le10^9`$ by the sieve (44.4); for $`10^{15}-10^6\le n<10^{15}+10^8`$ (44.5); and, with Epstein–Glickman, for $`8\le n<10^{15}+10^8`$.
- **Conditionally.** None other than $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it.

---


## 46. Supplement, 15 October 2026: the exponent of a solution is 1, 2, 3 or 6

The literature review of 14 October sketched a primitive-divisor size argument suggesting that a solution's exponent $`j`$ lies in $`\{1,2,3,4,6,8,10,12,18\}`$ for large $`n`$, and asked for it to be checked with explicit constants. This supplement checks it, sharpens it and proves it. In short:
- **Theorem 46.3.** For $`n\ge2\cdot10^6`$, a solution has $`j\in\{1,2,3,6\}`$.
  - The proof is explicit and computer-assisted. It uses certified sums to $`10^6`$, the bound of Bennett–Martin–O'Bryant–Rechnitzer above $`10^6`$, Montgomery–Vaughan's Brun–Titchmarsh inequality, and Rosser–Schoenfeld's bound for $`\varphi`$. Every numerical step is done in interval arithmetic.
  - An external review (46.7) found four gaps in the first version; all four are closed below.
  - The audit of 17 October (Review 48.6) recomputed every constant with a separate program and different methods, and read the proof step by step. It found no error in the argument. Four printed bounds had been rounded the wrong way in their last digit, and one inequality ($`T_1\le G`$) was stated without proof; both are fixed below. An independent human check is still pending.
  - It removes all other exponents for every $`n\ge2\cdot10^6`$ at once, with no computation per $`n`$.
- **Why this set, not the sketch's.** The sketch used $`p\equiv\pm1\pmod j`$. Rank halving (45.2) gives $`p\equiv\pm1\pmod{2j}`$, which removes $`8,10,12,18`$. At $`j=4`$ the leading terms cancel exactly, and the second-order constant, $`1.064`$, removes it.
- **What is left.** A solution beyond the searched range is one of four shapes: $`j=1`$, where the unit itself is $`m+\sqrt{n!}`$, or one of three fixed polynomial equations $`n!=P_j(u)`$, for $`j=2,3,6`$ (46.4).
- **The refined test.** A primitive prime cannot divide $`K_n`$, and its sign is fixed by $`(K_n/p)`$. With these two facts, $`j=2,3,6`$ also fail at every sampled $`n`$, so only $`j=1`$ remains there. Proving that for all $`n`$ is Open 46.6.

Program: `scripts/brocard_j.py` (standard library; `--selftest`, 19 checks, about 10 s; `--survivors N` and `--refined N` for one $`n`$). Independent recomputation of the constants: `research/brocard/audit_46_48.py` (Review 48.6).

### Part A. Lucas preliminaries

Notation as in 45.2. $`\eta=u+v\sqrt{K}`$ is the fundamental unit of norm $`+1`$ of $`\mathbb Z[\sqrt{K_n}]`$, with $`u\ge2`$. $`\alpha=\eta`$ and $`\beta=\eta^{-1}`$. $`U_j`$ is the Lucas sequence with $`P=2u`$, $`Q=1`$ and $`D=4Kv^2`$. $`\Phi_j=\prod_{(k,j)=1}(\alpha-\zeta_j^k\beta)\in\mathbb Z`$ is its $`j`$-th cyclotomic factor, so that $`U_j=\prod_{d\mid j,\,d>1}\Phi_d`$. A solution has $`m+S_n\sqrt{K_n}=\eta^j`$ and $`S_n=vU_j`$.

**Lemma 46.1.** Let $`j\ge3`$. Write $`\Phi_j=\lambda_j\Pi_j`$, where $`\Pi_j`$ collects the primitive primes (those dividing neither $`D`$ nor $`U_1\cdots U_{j-1}`$).
1. For $`j\ge4`$, $`\lambda_j\in\{1,\ P(j)\}`$, where $`P(j)`$ is the largest prime factor of $`j`$. For $`j=3`$, $`\lambda_3`$ is a power of $`3`$, possibly large.
2. Every prime $`p\mid\Pi_j`$ satisfies $`p\equiv(K/p)\pmod{2j}`$, $`p\nmid K`$ and $`p\ge2j-1`$.

*Proof.* (1) Two classical facts about Lucas sequences with $`\gcd(P,Q)=1`$ are used: the laws of apparition and repetition (Lucas 1878; Carmichael 1913).
- **(R1) Apparition.** For a prime $`p\nmid Q`$, $`p\mid U_m`$ iff $`r(p)\mid m`$, where $`r(p)`$ is the rank of $`p`$. If $`p\mid D`$ is odd, then $`r(p)=p`$. Here $`P`$ is even and $`Q=1`$, so $`2\mid U_m`$ iff $`m`$ is even.
- **(R2) Repetition.** If $`p`$ is an odd prime and $`p\mid U_m`$, then $`\nu_p(U_{mt})=\nu_p(U_m)+\nu_p(t)`$ for every $`t\ge1`$.
  - For $`p=3`$ this is the identity $`U_{3m}/U_m=DU_m^2+3Q^m`$.
  - For $`p\ge5`$ it is the binomial expansion of $`U_{mp}/U_m`$ modulo $`p^2`$.
  - For $`p=2`$ (with $`P`$ even and $`Q=1`$): $`\nu_2(U_{2t})=\nu_2(U_2)+\nu_2(t)`$. This follows from $`U_{2t}=U_tV_t`$ and $`V_t=2T_t(u)`$. $`T_t(u)`$ is odd for even $`t`$, and $`\nu_2(T_t(u))=\nu_2(u)`$ for odd $`t`$, since $`T_t(u)\equiv u\pmod 2`$ as polynomials.

Write $`\nu_p(\Phi_j)=\sum_{d\mid j}\mu(j/d)\,\nu_p(U_d)`$.
- **$`p\nmid D`$.** Let $`r=r(p)`$ and $`a=\nu_p(U_r)`$. Then $`\nu_p(U_d)=[r\mid d]\,(a+\nu_p(d/r))`$. With $`j=rs`$, this gives $`\nu_p(\Phi_j)=a\,[s=1]+[s=p^k,\ k\ge1]`$. So a non-primitive $`p`$ ($`s>1`$) has $`j=rp^k`$ and $`\nu_p(\Phi_j)=1`$. As $`r\mid(p-(D/p))/2<p`$, every prime of $`r`$ is below $`p`$, so $`p=P(j)`$.
- **$`p\mid D`$, $`p`$ odd.** Let $`b=\nu_p(U_p)`$. Then $`\nu_p(U_d)=[p\mid d]\,(b+\nu_p(d)-1)`$. So $`\nu_p(\Phi_j)=0`$ unless $`j=p^k`$, and $`\nu_p(\Phi_{p^k})`$ is $`b`$ for $`k=1`$ and $`1`$ for $`k\ge2`$.
  - For $`p\ge5`$, $`b=1`$: $`U_p\equiv p\,(P/2)^{p-1}\pmod{p^2}`$, because the terms with $`D^i`$, $`i\ge1`$, are divisible by $`p^2`$.
  - For $`p=3`$, $`b=\nu_3(D+3)`$ is unbounded.
- **$`p=2`$.** In the same way $`\nu_2(\Phi_j)=0`$ unless $`j=2^k`$, and $`\nu_2(\Phi_{2^k})=1`$ for $`k\ge2`$.

So for $`j\ge4`$ the only possible non-primitive prime is $`P(j)`$, to the first power. For $`j=3`$ it is $`3`$, to the power $`b`$.

(2) This is rank halving (45.2) with its sign: the rank of $`p`$ divides $`(p-(D/p))/2`$, and $`(D/p)=(K/p)`$. A primitive prime does not divide $`D\supseteq K`$. □

- **Checked.** (1) and the congruence $`\Pi_j\equiv\pm1\pmod{2j}`$ for $`2\le u\le400`$ and $`3\le j\le48`$. The $`j=3`$ exception reaches $`3^7`$ for $`u\le1200`$. The signed rank halving holds for $`u<60`$ and every odd $`p<2000`$ (17387 pairs).
- **For Brocard.** A primitive prime of $`\Phi_j`$ divides $`S_n`$, so $`p\le n/2`$ and $`\nu_p(\Pi_j)\le\nu_p(S_n)=\lfloor\nu_p(n!)/2\rfloor`$. Since $`p\nmid K_n`$, $`\nu_p(n!)`$ is even.

### Part B. The top-factor inequality

**Proposition 46.2.** Let $`j\ge4`$ be the exponent of a solution at $`n`$, and set $`T_n=\ln(m+\sqrt{n!})\ge\ln(2\sqrt{n!})`$. Then
```math
\varphi(j)\Bigl(\frac{T_n}{j}+\ln(1-\eta^{-2})\Bigr)-\ln P(j)\ \le\ A^{*}_j(n)\ \le\ A_j(n),
```
where
```math
A^{*}_j(n)=\sum_{\substack{p\le n/2,\ p\nmid 2K_n\\ p\equiv(K_n/p)\ (2j)}}\Bigl\lfloor\frac{\nu_p(n!)}2\Bigr\rfloor\ln p,
\qquad
A_j(n)=\sum_{\substack{p\le n/2\\ p\equiv\pm1\ (2j)}}\Bigl\lfloor\frac{\nu_p(n!)}2\Bigr\rfloor\ln p .
```

*Proof.* $`\Pi_j\mid U_j\mid S_n`$, and Lemma 46.1 places its primes in the sum. For the lower bound, $`|\alpha-\zeta\beta|\ge\alpha-\beta=\eta(1-\eta^{-2})`$, so $`\ln\Phi_j\ge\varphi(j)(\ln\eta+\ln(1-\eta^{-2}))`$, with $`\ln\eta=T_n/j`$. □

- **Cost.** The left side grows like $`\tfrac{\varphi(j)}{2j}\,n\ln n`$. By Mertens in progressions, $`A_j(n)\sim\tfrac{n}{\varphi(2j)}\ln n`$. The ratio tends to
```math
\frac{2j}{\varphi(j)\varphi(2j)},
```
which is at least $`1`$ exactly for $`j\in\{1,2,3,4,6\}`$, with equality at $`j=4`$ (checked for $`j\le10^4`$).
- **Without rank halving.** With $`p\equiv\pm1\pmod j`$, as in the sketch, the limit is $`2j/\varphi(j)^2`$. That is at least $`1`$ for $`j\in\{1,2,3,4,6,8,10,12,18\}`$, which is the sketch's set.

| $`j`$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 18 | 30 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $`2j/(\varphi(j)\varphi(2j))`$ | 1.5 | 1 | 0.625 | 1.5 | 0.389 | 0.5 | 0.5 | 0.625 | 0.75 | 0.5 | 0.469 |

### Part C. The theorem

**Cited inputs, with their exact hypotheses.**
- **(I1)** Bennett–Martin–O'Bryant–Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois J. Math. 62 (2018), Corollary 1.7. For integers $`1\le q\le10^5`$ and $`a`$ with $`\gcd(a,q)=1`$, and every real $`x\ge10^6`$: $`|\theta(x;q,a)-x/\varphi(q)|<0.024\,x/\ln x`$.
- **(I2)** Montgomery–Vaughan, *The large sieve*, Mathematika 20 (1973). For $`\gcd(a,q)=1`$ and $`x>q`$: $`\pi(x;q,a)<2x/(\varphi(q)\ln(x/q))`$.
- **(I3)** Rosser–Schoenfeld, Illinois J. Math. 6 (1962), Theorem 15. For $`n\ge3`$: $`n/\varphi(n)<e^\gamma\ln\ln n+2.50637/\ln\ln n`$.
- **(I4)** Carmichael's primitive-divisor theorem for real Lucas sequences, used only through 45.2, which gives $`j\le(n+2)/4`$.

**Theorem 46.3.** Let $`n\ge2\cdot10^6`$ with $`n!+1=m^2`$, and let $`m+S_n\sqrt{K_n}=\eta^j`$. Then $`j\in\{1,2,3,6\}`$.

*Proof.* Suppose $`j\ge4`$ and $`j\ne6`$; by 45.2, $`j\le(n+2)/4`$. Write $`q=2j`$ and $`L=\ln n`$, and divide both sides of 46.2 by $`(n-1)/2`$.
- **The left side.** $`\ln(m+\sqrt{n!})\ge\tfrac12\ln n!+\ln2`$ and $`\ln n!\ge n\ln n-n+1`$, so $`2T_n/(n-1)\ge L-1`$. Also $`\eta^{-2}\le(n!)^{-4/(n+2)}`$, so $`2\varphi(j)\,|\ln(1-\eta^{-2})|\le1`$. The left side is therefore at least
```math
\frac{\varphi(j)}{j}(L-1)-\frac{2(\ln P(j)+1)}{n-1}.
```
- **The right side.** $`\lfloor\nu_p/2\rfloor\le\nu_p(n!)/2\le(n-1)/(2(p-1))`$, so it is at most $`M_q(n/2)`$, where $`M_q(x)=\sum_{p\le x,\ p\equiv\pm1(q)}\ln p/(p-1)`$.

Write $`h_j(n)`$ for the left bound minus the right bound. It suffices to show $`h_j(n)>0`$.

(a) **$`5\le j\le5\cdot10^4`$, $`j\ne6`$** (so $`q\le10^5`$).
- **Partial summation.** For one class $`a`$ and $`x\ge10^6`$,
```math
\sum_{10^6<p\le x,\ p\equiv a}\frac{\ln p}{p}=\frac{\theta(x)}{x}-\frac{\theta(10^6)}{10^6}+\int_{10^6}^{x}\frac{\theta(t)}{t^2}\,dt .
```
By (I1) this is less than $`\frac1{\varphi(q)}\ln\frac{x}{10^6}+0.024\bigl(\ln\ln x-\ln\ln10^6+\frac1{\ln x}+\frac1{\ln10^6}\bigr)`$.
- **From $`\ln p/p`$ to $`\ln p/(p-1)`$.** The difference is at most $`\sum_{m>10^6}\ln m/(m(m-1))\le(\ln(10^6-1)+1)/(10^6-1)\cdot1.000002<1.5\cdot10^{-5}`$.
- **The bound.** Summing the two classes,
```math
M_q(x)\le C_q+\frac{2}{\varphi(q)}\ln\frac{x}{10^6}+0.048\Bigl(\ln\ln x-\ln\ln10^6+\frac1{\ln x}+\frac1{\ln10^6}\Bigr)+1.5\cdot10^{-5},
```
where $`C_q`$ is a certified upper bound for $`M_q(10^6)`$.
- **At $`n_0=2\cdot10^6`$.** Here $`x=10^6`$, so the increments vanish. The certified lower bound for $`h_j(n_0)`$ is positive for every such $`j`$. The least is at $`j=12`$, where the bound is $`\ge1.954821`$.
- **(M1) Monotonicity.** As a function of $`L`$, the bound has derivative at least $`\varphi(j)/j-2/\varphi(2j)-0.048/(L-\ln2)`$. The last term decreases in $`L`$. At $`L=\ln n_0`$ this is certified positive for every such $`j`$; the least case is $`j=12`$, near $`1/3-1/4`$. So $`h_j(n)>0`$ for all $`n\ge n_0`$.

(b) **$`j=4`$.** The leading terms cancel, and
```math
h_4(n)\ge\underbrace{\tfrac12(\ln2+\ln10^6-1)-C_8-1.5\cdot10^{-5}}_{\ge\,1.063903}\;-\;B(L)\;-\;\frac{2(\ln2+1)}{n-1},
\qquad
B(L)=0.048\Bigl(\ln(L-\ln2)-\ln\ln10^6+\frac1{L-\ln2}+\frac1{\ln10^6}\Bigr).
```
- **(M2)** $`B`$ increases for $`L>1+\ln2`$.
- **For $`L\le10^{10}`$.** $`B(L)\le B(10^{10})\le0.982678`$, and the certified lower bound is $`\ge0.081224>0`$.
- **For $`L>10^{10}`$: which primes can be removed.** Take $`k_1=\lfloor\sqrt L\rfloor\ge10^5`$. For $`1\le k\le k_1`$, the primes of $`(Y_k,X_k]=(n/(2k+2),\,n/(2k+1)]`$ exceed $`\sqrt n`$, so $`\nu_p(n!)=2k+1`$ is odd. Such a prime divides $`K_n`$ and cannot be primitive (46.1). The right side counted it with weight at least $`k\ln p`$, so that weight can be removed. The conditions $`Y_k\ge10^6`$ and $`Y_k>\sqrt n`$ hold since $`L>10^{10}`$.
- **How much is removed.** By (I1) applied to both ends, the classes $`\pm1\pmod8`$ carry $`\theta(X_k)-\theta(Y_k)\ge\tfrac12(X_k-Y_k)-0.048\,(X_k/\ln X_k+Y_k/\ln Y_k)`$ on that interval. After dividing by $`(n-1)/2`$, the removal is at least
```math
S(k_1)-\frac{0.0960001\,k_1}{k_1^2-\ln(2k_1+2)},
\qquad
S(k_1)=\sum_{k\le k_1}\frac{k}{(2k+1)(2k+2)}\ \ge\ \tfrac14\ln k_1-\tfrac12\ln2+\tfrac\gamma4-\frac1{8k_1+4}.
```
The lower bound for $`S`$ follows from $`S=\tfrac12(H_{k_1+1}+\tfrac12H_{k_1}-H_{2k_1+1})`$ and $`\ln m+\gamma<H_m<\ln m+\gamma+1/(2m)`$.
- **The resulting bound.** Since $`L<(k_1+1)^2`$, $`h_4(n)\ge E(k_1)`$, where
```math
E(k_1)=1.063903-0.048\Bigl(2\ln(k_1+1)-\ln\ln10^6+\frac1{k_1^2-\ln2}+\frac1{\ln10^6}\Bigr)+\tfrac14\ln k_1-\tfrac12\ln2+\tfrac\gamma4-\frac1{8k_1+4}-\frac{0.0960001\,k_1}{k_1^2-\ln(2k_1+2)}-10^{-30}.
```
- **(M3) Monotonicity.** $`\tfrac14\ln k_1-0.096\ln(k_1+1)`$ increases for $`k_1\ge1`$, and every other non-constant term is negative and shrinks in size. So $`E`$ increases, and $`E(10^5)\ge2.757185>0`$.

(c) **$`j>5\cdot10^4`$** (so $`q>10^5`$). Bound $`M_q(x)`$ in two pieces.
- **Up to $`q^2`$.** Count all integers $`\equiv\pm1\pmod q`$. Since $`f(t)=\ln t/(t-1)`$ decreases, this gives at most
```math
T_1(q)=f(q-1)+f(q+1)+\frac{q-1}{q(q-2)}\bigl(\ln^2q^2-\ln^2(q-1)\bigr)\le G(q)=\frac{3\ln^2q+2\ln q+0.002}{q-2}.
```
- **Why $`T_1\le G`$ for every $`q\ge10^5`$** (proof added by Review 48.6). Since $`\ln(q-1)\ge\ln q-1/(q-1)`$,
```math
(q-2)\,T_1(q)<\ln(q-1)+\ln(q+1)+4\ln^2q-\ln^2(q-1)<2\ln q+3\ln^2q+\frac{2\ln q}{q-1},
```
and $`2\ln q/(q-1)\le0.00024<0.002`$ for $`q\ge10^5`$.
- **Above $`q^2`$.** Partial summation with (I2), using $`\ln(t/q)\ge\tfrac12\ln t`$ for $`t\ge q^2`$, gives at most $`\frac{8}{\varphi(q)}\bigl(\ln(x/q^2)+1.0001\bigr)`$.
- **The bound.** With (I3), $`\varphi(j)/j>r(j)=1/F(\ln\ln j)`$, where $`F(y)=e^\gamma y+2.50637/y`$, and $`\varphi(2j)\ge\varphi(j)`$. This gives
```math
h_j(n)\ \ge\ r(j)(L-1)-G(q)-\frac{8(L+1.0001)}{j\,r(j)}-\frac{2(\ln j+1)}{n-1}.
```
- **(M4) Monotonicity facts.**
  - $`F`$ increases for $`y>1.19`$, so $`r`$ decreases in $`j`$.
  - $`j\,r(j)^2`$ increases in $`j`$, and is $`\ge1784.1`$ at $`5\cdot10^4`$. So the bound increases in $`L`$, its slope $`r-8/(jr)`$ being positive.
  - $`\psi(\ell)=(\ell-1)/F(\ln\ell)`$ increases for $`\ell\ge e`$, because $`F(\ln\ell)\ge e^\gamma\ln\ell>e^\gamma(\ell-1)/\ell`$.
  - $`G`$ decreases for $`\ln q\ge2`$, and $`8(\ell+1.0001)F(\ln\ell)/e^\ell`$ decreases for $`\ell\ge3`$.
- **For $`5\cdot10^4<j\le5\cdot10^5`$.** Here the smallest admissible $`n`$ is $`n_0`$. Using $`r(j)\ge r(5\cdot10^5)`$, $`j\,r(j)\ge(5\cdot10^4+1)\,r(5\cdot10^5)`$ and $`G(q)\le G(10^5)\le0.004207`$, the certified bound is $`\ge2.4121`$.
- **For $`j>5\cdot10^5`$.** Here $`n\ge4j-2`$, so $`L\ge\ell=\ln j`$. By (M4) the bound at $`L=\ell`$ is at least its value at $`\ell=\ln(5\cdot10^5)`$, which is certified $`\ge2.1753`$. □

**How the numbers are certified.**
- **The sums.** Each term $`\ln p/(p-1)`$, $`p\le10^6`$, is bounded above in 40-digit decimal arithmetic. Python's `Decimal.ln` is correctly rounded by specification, so the logarithm is taken one unit up, and the division is rounded up. Each bound is then rounded up to a multiple of $`10^{-25}`$. $`C_q`$ is the exact integer sum of these bounds over the class.
- **The inequalities.** Every inequality above is evaluated in interval arithmetic with directed rounding. $`\gamma`$ is enclosed to 28 digits.
- **The cited results.** The program also checks (I1)–(I3) on finite ranges: (I1) at $`x=10^6,\dots,10^7`$ for eight moduli up to $`99990`$; (I2) for $`q\le30`$; (I3) for $`n\le10^6`$ and at $`n=223092870`$. These checks guard against a misquoted constant; they do not prove the cited results.

- **Grade.** Theorem, computer-assisted. The proof is complete as written, given (I1)–(I4) and the certified arithmetic. The external review (46.7) is answered point by point. Review 48.6 recomputed the class sums by a different method, which agrees to $`4\times10^{-21}`$. It re-evaluated every inequality at 60 digits; all hold, and the four printed bounds rounded the wrong way are corrected above. An independent check by a number theorist is still pending, and until it is done the record does not cite 46.3 outside itself as established.
- **The threshold.** $`2\cdot10^6`$ is where (I1) starts ($`n/2\ge10^6`$), not a limit of the method. Below $`10^9`$ there is no solution anyway (44.4).
- **Relation to 45.2.** For $`n\ge2\cdot10^6`$ the theorem replaces $`j\le(n+2)/4`$ by a set of four values. Type C ($`k\ge3`$) is now $`k\in\{3,6\}`$.

**Corollary 46.4 (the four shapes).** A solution with $`n\ge2\cdot10^6`$ is one of the following, where $`\eta=u+v\sqrt{K_n}`$:

| $`j`$ | $`m`$ | equation |
|---|---|---|
| 1 | $`u`$ | $`\eta=m+\sqrt{n!}`$: the fundamental unit itself |
| 2 | $`2u^2-1`$ | $`n!=4u^2(u^2-1)`$ |
| 3 | $`u(4u^2-3)`$ | $`n!=(u^2-1)(4u^2-1)^2`$ |
| 6 | $`2(4u^3-3u)^2-1`$ | $`n!=4u^2(u^2-1)(4u^2-1)^2(4u^2-3)^2`$ |

- **Where the equations come from.** Each line is $`n!=(u^2-1)\,U_j(2u,1)^2`$, and $`m`$ is the Chebyshev value $`T_j(u)`$. The case $`n=7`$ is the $`j=2`$ line with $`u=6`$.
- **Fixed equations.** Rows $`2,3,6`$ are fixed equations $`n!=P(u)`$. abc gives finitely many solutions (Luca 2002), but the record has no unconditional finiteness result for these reducible $`P`$ (Remarks 7.10–7.11).
- **Row 1.** No Lucas argument touches it.

### Part D. Computations

**Computation 46.5 (survivors of the plain test).** Count the $`j\ge4`$ with $`j\le\min((n+2)/4,3000)`$ that satisfy 46.2 with $`A_j(n)`$ exact:
- none at $`n=10^3`$ and $`3\cdot10^3`$;
- only $`j=6`$ at $`n=10^4`$, $`10^5`$ and $`10^6`$, and at $`n=10^7`$ with $`j\le5000`$ (`--survivors 10000000`).

The margins converge slowly to the limits of Part B. In an exploratory NumPy run (outside CI) to $`n=2\cdot10^8`$, $`A_4/\text{required}`$ rose from $`0.59`$ to $`0.86`$, approaching $`1`$ from below as 46.3(b) says; $`A_{12}/\text{required}`$ reached $`0.59`$, against its limit $`0.75`$.

**Computation 46.6 (the refined test).** Use $`A^*_j`$, which keeps only the primes with $`\nu_p(n!)`$ even and $`p\equiv(K_n/p)\pmod{2j}`$. Here $`(K_n/p)=\bigl((n!/p^{\nu_p})/p\bigr)`$, computed from the base-$`p`$ digits of $`n`$, and checked against $`K_n\bmod p`$ directly at $`n=20,37,50`$. The ratio of available to required is:

| $`n`$ | $`j=2`$ | $`j=3`$ | $`j=4`$ | $`j=6`$ |
|---|--:|--:|--:|--:|
| $`10^3`$ | 0.519 | 0.284 | 0.178 | 0.271 |
| $`3\cdot10^3`$ | 0.637 | 0.182 | 0.256 | 0.149 |
| $`10^4`$ | 0.735 | 0.259 | 0.267 | 0.307 |
| $`3\cdot10^4`$ | 0.634 | 0.287 | 0.171 | 0.249 |
| $`10^5`$ | 0.545 | 0.311 | 0.245 | 0.294 |

For $`j=2`$, the required side is $`T/2-\lfloor\nu_2(n!)/2\rfloor\ln2`$, from $`\Phi_2=2u`$. For $`j=3`$, the factor $`\lambda_3\le3^{\lfloor\nu_3(n!)/2\rfloor}`$ is allowed for.
- **Result.** Every ratio is below $`1`$, so at each sampled $`n`$ the only possible exponent is $`j=1`$. (Correction 48.3: at 17 other values of $`n`$, between $`1041`$ and $`10540`$, the $`j=2`$ ratio is above $`1`$.)
- **Without the sign.** The even-exponent condition alone already excludes $`j=3,4,6`$ at every sampled $`n`$, with ratios $`0.32`$–$`0.78`$. It does not exclude $`j=2`$, whose ratios are $`0.91`$–$`1.34`$. These ranges come from the NumPy exploration over $`10^3\le n\le3\cdot10^5`$.
- **Agreement.** The $`10^5`$ row agrees with the NumPy computation exactly.

**Open 46.6 (from four shapes to one).** Prove the refined test for all large $`n`$. Then Brocard reduces to the single statement that $`\eta_{K_n}\ne m+\sqrt{n!}`$. (Supplement 48 splits this into Open 48.5(a)–(c). For $`j=2`$ the refined test fails at 17 values of $`n`$ between $`1041`$ and $`10540`$, Correction 48.3; for $`j=3,6`$ parity alone suffices at every $`n`$ in $`[10^3,10^7]`$.)
- **For $`j=3`$ and $`6`$.** It would suffice to show that the primes $`p\le n/2`$ in the relevant classes with $`\nu_p(n!)`$ odd carry more than a third of the $`\lfloor\nu_p/2\rfloor\ln p`$-weighted mass. The data show about half.
- **For $`j=2`$.** The sign $`(K_n/p)`$ is needed too.
- **Why it is hard.** For $`p>\sqrt n`$, $`\nu_p(n!)=\lfloor n/p\rfloor`$. Its parity is set by which interval $`(n/(k+1),n/k]`$ contains $`p`$, and those intervals carry about a quarter of the mass. That is not a third. And for most $`k`$ the intervals are too short for any explicit prime-number theorem. The rest of the mass sits at $`p<\sqrt n`$, where $`\nu_p(n!)`$ involves several digits of $`n`$ in base $`p`$. This is an equidistribution problem for factorial valuations over primes. It is a better-posed target than Open 45.8, but it is not solved here.

**Review 46.7 (external review, 15 October 2026).** An adversarial review by another AI system read the first version of 46.3 and `brocard_j.py`. It made four points. All four were correct.
1. **The large-$`j`$ range rested on a grid.** It was checked on 1400 values of $`\ln j`$ up to about 714, and the unbounded tail rested on a one-line remark. *Now:* (c) reduces to two certified anchor values and the monotonicity facts (M4), written out. No grid is used.
2. **The $`j=4`$ tail was checked at six values of $`k_1`$.** *Now:* $`E(k_1)`$ is written in closed form, shown to increase (M3), and certified at $`k_1=10^5`$. The lower bound for $`S(k_1)`$ is proved from bounds for harmonic numbers, and checked against exact rational sums for $`k_1\le2000`$.
3. **The "exact" sums were floating point with a fixed safety margin.** *Now:* the sums are certified upper bounds in decimal arithmetic, and every inequality is evaluated in 40-digit interval arithmetic with directed rounding.
4. **The cited bounds were neither stated nor checked.** *Now:* (I1)–(I4) are stated with their exact hypotheses and constants. The partial summations are written out. The program checks (I1)–(I3) on finite ranges, as a guard against misquotation and not as a proof.

The review advised holding the word "proved" until these were done. With them done, the proof is complete as written. The remaining caveat is the one the review named: no independent human has checked it. The grade above says so.

### Grade and scope

- **Grade.**
  - 46.1 and 46.2 are proved; 46.1 is classical in substance (laws of apparition and repetition).
  - 46.3 is a Theorem, computer-assisted. Its constants were recomputed independently (48.6); a human check is pending (see the grade under it, and 46.7).
  - 46.4 is a Corollary.
  - 46.5 and 46.6 are Computations, exact.
  - Open 46.6 is open.
- **New here, as far as we know:**
  - the bound $`j\in\{1,2,3,6\}`$ for Brocard solutions with $`n\ge2\cdot10^6`$;
  - the explanation of the set, through $`2j/(\varphi(j)\varphi(2j))`$ and the second-order constant at $`j=4`$;
  - the refined test.
- **Not new.** Primitive divisors (Carmichael; Bilu–Hanrot–Voutier), lifting the exponent, Lehmer's index bound, and the analytic inputs.
- **Correction to the literature report's sketch.**
  - With rank halving its set $`\{1,2,3,4,6,8,10,12,18\}`$ becomes $`\{1,2,3,4,6\}`$, and the second-order term removes $`4`$.
  - Its uniform bound $`j\ll(\log\log n)^{2+o(1)}`$ is replaced by an absolute one: $`j\le6`$.
- **For the framework.** This is a non-search result. For every $`n\ge2\cdot10^6`$ at once, it leaves four equations where 45.2 left about $`n/4`$ exponents. The remaining difficulty is $`j=1`$ together with three fixed equations, and Open 46.6 would remove the three.
- **For CI.** Add `python3 scripts/brocard_j.py --selftest` to the certificate workflow.

**Floor, 15 October 2026.**
- **Unconditionally.** No solution for $`8\le n\le10^9`$, and none on the window past $`10^{15}`$ (44.4, 44.5). A solution with $`n\ge2\cdot10^6`$ has exponent $`j\in\{1,2,3,6\}`$ (46.3, computer-assisted; independent check pending), so it is one of the four shapes of 46.4.
- **Conditionally.** Only $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it; Open 46.6 reduces it to $`j=1`$.

---

## 47. Supplement, 15 October 2026: the class groups behind Open 45.8

Open 45.8 has a class-number reading (45.8, third bullet). After Supplement 46 the question was put from a higher viewpoint: is there a link to the zeta function that the record is missing? There is one, and it is classical. Dirichlet's class number formula, which computes the residue of a zeta function at $`s=1`$, ties the kernel unit to the class group, and Cohen–Lenstra predicts that class groups are small. That prediction is what makes 45.8 plausible, so this supplement tests it. In short:
- **The class groups, exactly.** For $`4\le n\le52`$, every reduced form of discriminant $`4K_n`$ is enumerated and the narrow class group is sorted into genera (47.1). PARI's subexponential algorithm agrees there, and extends the data to $`n=170`$, conditionally.
- **They are almost all genus.** $`h^+=2^{\mu_n-1}g_n`$. The factor $`2^{\mu_n-1}`$ is forced by genus theory. The principal genus $`g_n`$ is small: it is $`1`$ for 76 of the 156 distinct $`K_n`$, and at most $`158`$ throughout.
- **The rest looks random.** The odd part and the 4-rank match the Cohen–Lenstra and Fouvry–Klüners frequencies within sampling error (47.3).
- **Open 45.8 restated.** For $`n\ge7`$ it says $`g_n<G_n`$, an explicit ceiling (47.2). The ceiling is thinnest at $`n=33`$, where $`g_{33}=6`$ and $`G_{33}=6.83`$. From $`n=46`$ on it is at least $`18`$ times $`g_n`$, and $`\ln G_n`$ grows by about $`0.22`$ per unit of $`n`$.
- **What it does not do.** It does not prove 45.8. The zeta function sees only the product $`h^+R^+`$; Brocard needs to know how that product is split (47.4). No theorem bounds the principal genus of a real quadratic order.
- **A correction.** 45.8's status line said the inequality fails at all 21 exact-power values $`n\le28`$. It fails at 20 of them; at $`n=8`$ it holds (47.5).

Program: `scripts/brocard_class.py` (standard library; `--selftest`, 23 checks, about 6 s; `--table N` prints the exact table for $`4\le n\le N`$, about 100 s to $`52`$). Log: `research/brocard/class_table_52.out`. PARI data, outside CI: `research/brocard/class_pari_4_170.json`, written by `research/brocard/class_pari_scan.py`.

### Part A. The method

**Notation.** $`K=K_n`$ and $`D=4K`$. The order is $`\mathcal O=\mathbb Z[\sqrt K]`$, with fundamental unit $`\varepsilon=x+y\sqrt K`$ and fundamental unit of norm $`+1`$ $`\eta`$; $`R^+=\ln\eta`$. $`\mathrm{Cl}^+(D)`$ is the narrow class group: primitive forms of discriminant $`D`$ up to proper equivalence, of order $`h^+`$; $`h`$ is the ordinary class number. $`T_n=\ln(2\lfloor\sqrt{n!}\rfloor+2)`$, as in 45.8.

**Lemma 47.0 (the norm of the kernel unit).** For $`n\ge7`$, $`N(\varepsilon_{K_n})=+1`$. Hence $`\eta=\varepsilon`$, $`R^+=\ln\varepsilon`$ and $`h^+=2h`$.

*Proof.* If a prime $`p\equiv3\pmod4`$ divides $`K`$, then $`x^2-Ky^2=-1`$ has no solution modulo $`p`$. For $`7\le n\le13`$ take $`p=7`$, since $`\nu_7(n!)=1`$. For $`n\ge14`$, Breusch (*Math. Z.* 34, 1932) gives a prime $`p\equiv3\pmod4`$ with $`n/2<p<n`$, and $`\nu_p(n!)=1`$. When no unit has norm $`-1`$, the narrow class group maps onto the ordinary one with kernel of order $`2`$. □
- **Checked.** The prime exists for every $`14\le n\le10^6`$. Among $`4\le n\le52`$, $`N(\varepsilon)=-1`$ only at $`n=6`$ ($`K_6=5`$).

**Computation 47.1 (exact narrow class groups, $`4\le n\le52`$).**
- **Forms.** A form $`(a,b,c)`$ of discriminant $`D`$ is reduced if $`0<b<\sqrt D`$ and $`\sqrt D-b<2|a|<\sqrt D+b`$. The program finds every primitive one. For each $`a<2\sqrt K`$ it solves $`\beta^2\equiv K\pmod a`$ prime power by prime power, combines the roots by the Chinese remainder theorem, and sets $`b=2\beta`$.
- **Classes.** The reduction operator permutes the reduced forms. Its cycles are the narrow classes (Gauss), so $`h^+`$ is the number of cycles.
- **Two internal checks.**
  - *The regulator.* The distances along each cycle, $`\sum\ln\bigl((b+\sqrt D)/2|a|\bigr)`$, add up to $`R^+`$. Every cycle gives the continued-fraction value of $`\ln\varepsilon`$, to relative error below $`10^{-9}`$.
  - *Genus theory.* Each cycle is sorted by the assigned characters, evaluated at a represented value $`m`$ prime to $`2K`$. These are the Legendre symbols $`(m/p)`$ for the odd $`p\mid K`$, and one 2-adic character: none if $`K\equiv1\pmod 4`$, $`\delta`$ if $`K\equiv3\pmod4`$, $`\epsilon`$ if $`K\equiv2\pmod8`$, and $`\delta\epsilon`$ if $`K\equiv6\pmod8`$ (Cox, *Primes of the form $`x^2+ny^2`$*, Theorem 3.15, with $`n=-K`$). So $`\mu=\omega(K)`$ if $`K`$ is even or $`K\equiv1\pmod4`$, and $`\mu=\omega(K)+1`$ if $`K\equiv3\pmod4`$. At every $`n`$, exactly $`2^{\mu-1}`$ genera occur, each with the same number of classes. That number is $`g_n`$.
- **The class number formula.** $`h^+R^+=\sqrt D\,L(1,\chi_D)`$ holds to relative error $`10^{-9}`$ for $`4\le n\le32`$, with $`L(1,\chi)`$ summed by the theta-function series (the $`\mathop{\mathrm{erfc}}\nolimits `$ and $`E_1`$ terms).
- **Agreement.** $`h^+`$ agrees with PARI/GP 2.17.2 (`quadclassunit`) at every $`n\le52`$. It also agrees on seven small orders with classical tables ($`K=3,5,6,10,34,79,82`$).
- **Time.** 4 s to $`n=40`$ and 100 s to $`n=52`$. The number of reduced forms grows like $`\sqrt{K_n}`$, which ends the exact range in pure Python near $`n=55`$.

### Part B. The data

**Table 47.1 (selected rows).** Exact for $`n\le52`$; PARI beyond (conditional, see the grade). $`G_n`$ is the ceiling of 47.2, and 45.8 holds at $`n`$ iff $`g_n<G_n`$.

| $`n`$ | $`\mu`$ | $`h^+`$ | $`2^{\mu-1}`$ | $`g_n`$ | $`R^+`$ | $`T_n`$ | $`G_n`$ |
|---|--:|--:|--:|--:|--:|--:|--:|
| 28 | 5 | 16 | 16 | 1 | 31.70 | 34.64 | 0.915 |
| 29 | 6 | 32 | 32 | 1 | 105.73 | 36.32 | 2.91 |
| 31 | 7 | 256 | 64 | 4 | 66.97 | 39.74 | 6.74 |
| 33 | 9 | 1536 | 256 | 6 | 49.21 | 43.22 | 6.83 |
| 34 | 8 | 384 | 128 | 3 | 62.08 | 44.98 | 4.14 |
| 40 | 8 | 1536 | 128 | 12 | 133.22 | 55.85 | 28.6 |
| 41 | 9 | 5376 | 256 | 21 | 125.45 | 57.71 | 45.7 |
| 46 | 8 | 128 | 128 | 1 | 1244.3 | 67.17 | 18.5 |
| 60 | 12 | 2048 | 2048 | 1 | $`1.85\times10^{5}`$ | 95.01 | $`1.94\times10^{3}`$ |
| 100 | 17 | 65536 | 65536 | 1 | $`5.36\times10^{8}`$ | 182.6 | $`2.94\times10^{6}`$ |
| 127 | 21 | 165675008 | 1048576 | 158 | $`7.66\times10^{8}`$ | 246.5 | $`4.91\times10^{8}`$ |
| 150 | 21 | 1048576 | 1048576 | 1 | $`4.04\times10^{13}`$ | 303.2 | $`1.33\times10^{11}`$ |
| 170 | 25 | 251658240 | 16777216 | 15 | $`1.18\times10^{14}`$ | 354.0 | $`4.98\times10^{12}`$ |

- **Genus dominates.** On $`4\le n\le170`$ there are 156 distinct $`K_n`$ ($`K_n=K_{n+1}`$ when $`n+1`$ is a square). $`g_n=1`$ for 76 of them and $`g_n\le6`$ for 142. The largest values are $`158`$ ($`n=127`$), $`154`$ ($`n=112`$), $`98`$ ($`n=132`$) and $`54`$ ($`n=83`$). The genus factor reaches $`2^{26}`$ ($`n=163`$).
- **The logarithmic budget.** Taking logarithms in $`h^+R^+=2\sqrt K\,L(1,\chi)`$ splits $`\ln(2\sqrt K\,L)`$ into three shares: the genus, $`\ln g_n`$ and $`\ln R^+`$. At $`n=33`$ the genus takes 49%, $`g_n`$ 16% and the regulator 35%. At $`n=100`$ and $`150`$ the genus takes 36% and 31% and the regulator the rest, since $`g_n=1`$. The genus share falls like $`1/\ln n`$, because $`\mu_n=O(n/\ln n)`$ while $`\ln K_n\sim n\ln2`$ (above $`\sqrt n`$, the primes with odd exponent in $`n!`$ are those in the intervals $`(n/2k,\,n/(2k-1)]`$).
- **$`L(1,\chi)`$.** It lies between $`0.49`$ ($`n=18`$) and $`2.76`$ ($`n=112`$).

**Comparison 47.3 (Cohen–Lenstra and Fouvry–Klüners).** For $`K\equiv1\pmod4`$ the order $`\mathbb Z[\sqrt K]`$ has conductor $`2`$. Its class number can then carry an extra factor $`3`$, when $`2`$ is inert and no unit is lost; that happens at $`n=37,41,90,93,106,126`$. So the odd parts below are those of the fields $`\mathbb Q(\sqrt{K_n})`$, and the 4-rank is taken over the 110 values with $`4K_n`$ fundamental.

| Statistic (156 fields) | observed | predicted |
|---|--:|--:|
| odd part of $`h`$ is $`1`$ | 0.788 | 0.7545 (Cohen–Lenstra) |
| $`3\mid h`$ | 0.167 | 0.160 |
| $`5\mid h`$ | 0.026 | 0.050 |
| $`7\mid h`$ | 0.019 | 0.024 |
| narrow 4-rank $`0`$ (110 fields) | 0.655 | 0.578 (Fouvry–Klüners) |

- **The predictions.** Cohen–Lenstra (LNM 1068, 1984) for real quadratic fields: the odd part is trivial with probability $`\prod_{p\ \mathrm{odd}}\prod_{k\ge2}(1-p^{-k})`$, and $`p\mid h`$ with probability $`1-\prod_{k\ge2}(1-p^{-k})`$. Fouvry–Klüners (*Invent. Math.* 167, 2007) proved Gerth's distribution for the narrow 4-rank of real quadratic fields: rank $`0`$ with density $`2\prod_{k\ge1}(1-2^{-k})`$.
- **Reading.** Each observed frequency is within 1.7 standard errors of its prediction. The predictions are averages over all real quadratic fields, and $`K_n`$ is a thin family, so this is consistency, not confirmation. Within that limit, the class groups of $`\mathbb Z[\sqrt{K_n}]`$ look like those of random real quadratic fields: a 2-part forced by genus theory, and a remainder that is usually trivial.

### Part C. Open 45.8 as a bound on the principal genus

**Proposition 47.2.** Let $`n\ge7`$. Then $`\varepsilon_{K_n}>2\lfloor\sqrt{n!}\rfloor+2`$ if and only if
```math
g_n<G_n:=\frac{2\sqrt{K_n}\;L(1,\chi_{4K_n})}{2^{\mu_n-1}\,T_n}.
```

*Proof.* Dirichlet's class number formula for the order of discriminant $`D=4K`$, in narrow form, reads $`h^+R^+=\sqrt D\,L(1,\chi_D)=2\sqrt K\,L(1,\chi_D)`$. Genus theory (Gauss) gives $`h^+=2^{\mu-1}g_n`$, where $`g_n=|\mathrm{Cl}^+(D)^2|`$ is the principal genus. By Lemma 47.0, $`R^+=\ln\varepsilon`$. So $`\ln\varepsilon>T_n`$ if and only if $`g_n<2\sqrt K\,L/(2^{\mu-1}T_n)`$. □

- **What is explicit.** $`\mu_n`$ is read off from the primes with odd exponent in $`n!`$, and $`T_n`$ is explicit. In $`L(1,\chi)`$, the Euler factor at each $`p\le n`$ is fixed by $`n`$: it is $`1`$ for $`p\mid K_n`$, and $`\chi(p)=(K_n/p)`$ otherwise.
- **The thin spot.** On $`29\le n\le170`$ the ratio $`G_n/g_n=R^+/T_n`$ is smallest at $`n=33`$ ($`1.139`$), then at $`34`$ ($`1.38`$), $`31`$ ($`1.69`$) and $`41`$ ($`2.17`$). It is at least $`18.5`$ from $`n=46`$, at least $`127`$ from $`n=64`$, and at least $`1.39\times10^{6}`$ from $`n=102`$. At $`n=33`$, a principal genus of $`7`$ classes instead of $`6`$, with the same $`L(1,\chi)`$, would have broken 45.8.
- **What a counterexample needs.** A failure at $`n`$ needs $`g_n\ge G_n`$. Over $`60\le n\le170`$, $`\ln G_n`$ grows by about $`0.22`$ per unit of $`n`$, and $`G_{170}\approx5\times10^{12}`$. Under Cohen–Lenstra, the chance that the odd part exceeds $`x`$ decays like $`1/x`$, since cyclic groups dominate. So the heuristic chance of a failure at $`n`$ is of order $`1/G_n`$. That is the conclusion of Remark 45.7, reached through a different model.
- **What a proof needs.** An upper bound for $`g_n`$. Its 2-part begins with the 4-rank, which Rédei's matrix computes from Legendre symbols among the primes dividing $`K_n`$; that part is elementary in principle. The odd part is the part Cohen–Lenstra models, and no theorem bounds it for one given field. The only general bound comes from the formula itself with the trivial regulator bound $`R^+>\ln(2\sqrt K)`$: it gives $`g_n<G_n\cdot T_n/\ln(2\sqrt{K_n})`$, which misses by a factor of about $`\ln n/\ln 2`$. That is the gap 45.8 already named. Class groups do not shorten it; they show where it sits.

**Remark 47.4 (where the zeta function enters).**
- **Residues.** When $`\mathbb Z[\sqrt{K_n}]`$ is the full ring of integers ($`K_n\not\equiv1\pmod4`$), the Dedekind zeta function $`\zeta(s)L(s,\chi_D)`$ is the sum of $`h^+`$ partial zeta functions, one for each narrow class. Each has residue $`R^+/\sqrt D`$ at $`s=1`$, the same for every class (Hecke). Their sum is $`L(1,\chi_D)`$; that is the class number formula. So 45.8 says the residue is shared among so few classes that each share exceeds $`T_n/\sqrt D`$.
- **The product, not the split.** The zeta function determines $`h^+R^+`$ and nothing finer. Brocard, through 45.8, needs the split between $`h^+`$ and $`R^+`$. This is the precise form of the zeta-function link asked about after Supplement 46: it is real, it is classical, and it carries the problem without solving it.
- **Kronecker's limit formula.** Zagier's real-quadratic Kronecker limit formula (*Math. Ann.* 213, 1975) gives the constant term of each partial zeta function at $`s=1`$ as a finite sum over a cycle of reduced forms of the class. His reduction is a variant of Gauss's, which 47.1 uses; the classes are the same, the cycles differ.
- **Geodesics.** Each narrow class gives a primitive closed geodesic on $`\mathrm{SL}_2(\mathbb Z)\backslash\mathbb H`$ of length $`2R^+`$, so 45.8 says the $`h^+`$ geodesics of discriminant $`4K_n`$ are longer than $`2T_n`$. Duke's theorem (*Invent. Math.* 92, 1988) makes the geodesics of one fundamental discriminant equidistribute as $`D\to\infty`$. It constrains where they go, not how their total length $`2h^+R^+`$ is split between number and length. Counts over regulators, such as Sarnak's, average over discriminants.

**Correction 47.5 (Open 45.8 at $`n=8`$).** 45.8's status line said the inequality is "false at the 21 exact-power values $`n\le28`$". Those are the $`n`$ at which the convergent test 45.4(2) does not decide, so that 45.4(3) is used.
- **At $`n=8`$ the inequality holds.** $`\varepsilon_{70}=251+30\sqrt{70}\approx502`$ exceeds $`2\lfloor\sqrt{8!}\rfloor+2=402`$, checked in integers. The convergent test misses it because it compares the numerator $`p=251`$, about $`\varepsilon/2`$, with the bound.
- **So.** The inequality of 45.8 fails at exactly 20 values: $`n=4`$–$`7`$, $`9`$–$`19`$, $`22`$, $`23`$, $`26`$, $`27`$, $`28`$. Nothing else changes. Computation 45.4.1 is unaffected, and $`n=8`$ is excluded by 45.4(1) as well as by (3).

**Review 47.6 (a journal note, 16 October 2026).** A working note proposed that the thin spot at $`n=33`$ comes from $`33=2^5+1`$, and gave a table for $`53\le n\le64`$ that pointed to powers of two. Both were checked against the data of this supplement.
- **Why $`n=33`$ is thin.** $`\nu_3(32!)=14`$ and $`\nu_{11}(32!)=2`$ are even, so $`33=3\cdot11`$ puts both primes into the kernel at once: $`K_{33}=33K_{32}`$. Then $`\mu`$ rises from $`7`$ to $`9`$, and the genus factor $`2^{\mu-1}`$ quadruples while $`\sqrt{K_{33}}`$ is still only about $`4.7\times10^4`$. That is the genus share of 49% in Part B.
- **Powers of two play no role.** $`n=65=2^6+1=5\cdot13`$ makes the same double jump ($`\mu`$ from $`11`$ to $`13`$), but its margin $`R^+/T_n`$ is $`356`$, because $`\sqrt{K_{65}}`$ is far larger. $`n=9`$ and $`n=17`$ fail 45.8, like every $`n\le28`$ except $`8`$ and $`20,21,24,25`$. At $`n=129`$ the margin is $`2.7\times10^9`$. Among $`29\le n\le60`$, $`\mu`$ rises by $`2`$ at $`31`$ and $`33`$, two of the three thinnest margins.
- **The table was not a computation.** It matches the PARI data in no row, and four internal tests fail.
  - No row satisfies $`h^+=2^{\mu-1}g`$; each is off by a factor $`2`$ or $`4`$.
  - It gives $`n=63`$ and $`n=64`$ different class groups. But $`K_n=K_{n+1}`$ exactly when $`n+1`$ is a square, so $`K_{63}=K_{64}`$ and the two groups are the same ($`h^+=9216`$, $`g=9`$).
  - It takes $`K_n=n!/2^{\nu_2(n!)}`$, the odd part of $`n!`$. $`K_n`$ is the square-free part; $`\nu_2(64!)=63`$ is odd, so $`K_{64}`$ is even.
  - It calls $`g`$ the number of genera. That number is $`2^{\mu-1}`$; $`g`$ is the number of classes in each.
- **And one statement is false.** The note says $`R^+/T_n`$ stays in a bounded envelope. It grows exponentially: it is at least $`1.39\times10^6`$ from $`n=102`$.
- **The rest.** The identity $`2^5+1=3\cdot11`$, the constructible 32-gon and the 32-dimensional Cayley–Dickson algebra are correct, but none of them enters $`K_n`$ or its class group. The Cayley–Dickson algebras already have zero divisors in dimension 16.
- **Kept.** The two facts above ($`K_{33}=33K_{32}`$ with the jump in $`\mu`$, and $`K_{63}=K_{64}`$) are now checks in `brocard_class.py`. The true rows for $`53\le n\le64`$ are in `research/brocard/class_pari_4_170.json`.

**Remark 47.7 (the window $`n=209,210,211`$, and the Wilson primes).** $`210=2\cdot3\cdot5\cdot7`$ is the modulus of the GS work, and $`211=210+1`$ is prime. This remark records what happens to Brocard there.
- **The kernels.**
  - $`209=11\cdot19`$. $`11`$ had odd exponent in $`208!`$ and $`19`$ even, so $`11`$ leaves the kernel and $`19`$ enters.
  - $`210`$ flips the parity of all four of its primes: $`2`$, $`3`$ and $`7`$ leave and $`5`$ enters. So $`\omega`$ falls from $`32`$ to $`30`$, and $`K_{210}=5K_{209}/42\equiv1\pmod8`$.
  - $`211`$ enters: $`K_{211}=211\,K_{210}\equiv3\pmod8`$, and $`\mu=32`$.
  - A primorial $`n=q\#`$ flips every prime up to $`q`$ at once, the largest turnover for its size. It is not the only way to lose several primes: three leave together at $`78`$, $`120`$, $`130`$ and $`190`$, and four at $`390`$.
- **Open 45.8.** It holds exactly at all three. A convergent of $`\sqrt{K_n}`$ passes $`2\lfloor\sqrt{n!}\rfloor+2`$, a number of 199 to 201 digits, after 333 to 339 steps (45.4(2)).
- **One prime decides two of them.** By Wilson's theorem, $`209!\equiv1`$ and $`210!\equiv-1\pmod{211}`$.
  - $`209!+1\equiv2\pmod{211}`$, a non-residue because $`211\equiv3\pmod8`$. This is the hunter's witness at $`209`$ (Supplement 44).
  - $`211`$ divides $`210!+1`$, but $`211^2`$ does not, because $`211`$ is not a Wilson prime. A square divisible by $`211`$ is divisible by $`211^2`$, so $`210!+1`$ is not a square. The hunter does not use this valuation test, since residue $`0`$ is not a non-residue; its witness at $`210`$ is $`223`$.
  - At $`211`$ the prime says nothing ($`211!+1\equiv1`$). The witness is $`229`$.
- **Why $`211`$ can do both.** $`211=7\#+1`$ is a Euclid prime, so $`210`$ is a primorial, and $`211\equiv3\pmod8`$. Of the Euclid primes $`3,7,31,211,2311,31\#+1=200560490131`$, only $`3`$, $`211`$ and $`200560490131`$ are $`\equiv3\pmod8`$; $`3=2\#+1`$ reaches only $`n=1,2`$. (Review 48.6: the list first omitted $`3`$.) The second settles $`n=31\#`$ and $`31\#-1`$ in the same way, given that it is not a Wilson prime (below). Both $`n`$ lie under $`10^{15}`$, already searched.
- **The Wilson primes.** For a prime $`p`$, $`n=p-1`$ is excluded by $`p`$ alone unless $`p`$ is a Wilson prime, and $`n=p-2`$ is excluded by $`p`$ when $`p\equiv\pm3\pmod8`$. The only Wilson primes below $`2\times10^{13}`$ are $`5`$, $`13`$ and $`563`$ (Costa–Gerbicz–Harvey, *Math. Comp.* 83, 2014).
  - At each, $`p^2`$ exactly divides $`(p-1)!+1`$.
  - The cofactor is $`1`$ at $`p=5`$: that is the solution $`4!+1=5^2`$.
  - It is $`2834329`$ at $`p=13`$, and a 1298-digit number at $`p=563`$; neither is a square. So $`n=562`$ is a place where the Wilson test is silent, and $`562!+1=563^2\cdot C`$ fails only because $`C`$ is not a square. The sieve's witness at $`562`$ is $`569`$.
  - Next door, $`561=3\cdot11\cdot17`$, the first Carmichael number, is excluded by $`563`$, since $`563\equiv3\pmod8`$.
- **Class groups.** PARI's `quadclassunit` takes about two minutes at $`n=170`$, but it did not finish at $`n=208`$ or $`211`$ within an hour (discriminants of about 60 digits, 2-rank above 30). At $`n=210`$ it finished in 39 minutes (conditional, as in 47.3): the class group is pure genus, $`h^+=2^{29}=2^{\mu-1}`$ with $`g_{210}=1`$, every class of order $`2`$, and $`R^+\approx3.83\times10^{20}`$, so $`R^+/T_n\approx8.4\times10^{17}`$ (`research/brocard/class_pari_210.json`). Nothing here depends on it: 45.8 is settled exactly at all three $`n`$.
- **What this is.** Every fact here is classical: Wilson's theorem, and the valuation test, which is the $`k=1`$ case of the reflection formula in Supplement 44. Together they show why $`209`$ and $`210`$ fall to a single prime. They reach no new $`n`$: everything here lies far inside the searched range. The Wilson-prime facts and the window are checks in `brocard_class.py`.

**Review 47.8 (a second journal note, 16 October 2026: the Euclid primes past $`211`$).** The note took $`211`$ as a pattern and looked for the next primes of the form $`p\#+1`$ that do the same double duty.
- **What holds.** $`31\#+1=200560490131`$ is prime, $`\equiv3\pmod8`$, and not a Wilson prime (Costa–Gerbicz–Harvey). So it settles $`n=31\#-1`$ and $`n=31\#`$, as 47.7 says. Both lie below $`10^{15}`$.
- **The list was not a list of primes.** It labelled $`p\#+1`$ for $`p=13,17,19,23,29`$ as "mirrors" or "candidate workers". All five are composite: $`59\mid13\#+1`$, $`19\mid17\#+1`$, $`347\mid19\#+1`$, $`317\mid23\#+1`$ and $`331\mid29\#+1`$. Wilson's theorem needs a prime, so these do nothing.
- **The residue is not 2-adic.** $`\nu_2(p\#)=1`$ for every $`p`$. What decides $`p\#\bmod 8`$ is the odd part: $`\prod_{3\le q\le p}q\equiv(-1)^{c(p)}\pmod4`$, where $`c(p)`$ counts the primes $`q\le p`$ with $`q\equiv3\pmod4`$. So $`p\#+1\equiv3\pmod8`$ exactly when $`c(p)`$ is even. That parity flips at every prime $`\equiv3\pmod4`$; it has no period.
- **Not sparse.** Eleven primes $`p\le3229`$ make $`p\#+1`$ prime: $`2,3,5,7,11,31,379,1019,1021,2657,3229`$. Each is proved prime here by Pocklington's test, which applies because $`p\#+1-1=p\#`$ is fully factored. Seven of the eleven are $`\equiv3\pmod8`$. What is rare is a prime of the form $`p\#+1`$, not the residue.
- **The next ones.** After $`31`$, the next, $`379\#+1`$ (154 digits), is $`\equiv7\pmod8`$ and does not settle its neighbour. The next that do are $`1019\#+1`$ and $`1021\#+1`$ (425 and 428 digits), then $`2657\#+1`$ and $`3229\#+1`$.
- **What they give Brocard.** For such a prime $`p`$, $`n=p-2`$ is excluded unconditionally. For instance $`n=1019\#-1`$, a number of 425 digits, is not a solution. $`n=p-1=p\#`$ is excluded only if $`p`$ is not a Wilson prime, which cannot be checked at this size. Nothing here needs the primorial: every $`n`$ with $`n+2`$ a prime $`\equiv\pm3\pmod8`$ is excluded the same way, and those are about one $`n`$ in $`2\ln n`$. Each such exclusion settles a single $`n`$ and says nothing about the $`n`$ between them.
- **Kept.** The residue rule, and the Euclid primes with $`p\le400`$, are checks in `brocard_class.py`. The run to $`3229`$ is `research/brocard/euclid_primes.out`, from `research/brocard/euclid_primes.py`.

**Remark 47.9 (the factorial analogue, and working back from $`1019`$).** The question: measure $`7!`$ against the Euclid forms, run the same process with factorials in place of primorials, and use $`1019`$ as a reference point to work backwards.
- **The distance is the composites.** $`n!=C_n\cdot n\#`$, where $`C_n`$ is the product of the composite numbers up to $`n`$. So every Brocard number is a scaled Euclid number, $`n!+1=C_n\cdot n\#+1`$. For the three solutions, $`C_4=C_5=4`$ and $`C_7=4\cdot6=24`$, so $`7!+1=24\cdot7\#+1=71^2`$. Brocard asks when $`C_n\cdot n\#+1`$ is a square; Euclid asks when $`n\#+1`$ is prime.
- **The factorial version of the process.** Replace the prime $`p\#+1`$ by a factorial prime $`q=m!+1`$.
  - Wilson still gives $`q\mid(q-1)!+1`$, so $`n=m!`$ is excluded by $`q`$ unless $`q`$ is a Wilson prime.
  - But $`q\equiv1\pmod8`$ for $`m\ge4`$, since $`8\mid m!`$. So $`2`$ is a residue and the $`n=q-2`$ test never fires. Here the obstruction really is 2-adic.
  - The factorial primes with $`m\le160`$ are $`m=1,2,3,11,27,37,41,73,77,116,154`$, each proved here by Pocklington's test ($`q-1=m!`$ is fully factored). Only $`11!+1=39916801`$ lies inside the Wilson-prime search, so only $`n=11!`$ is settled this way, and it is below $`10^9`$ anyway.
- **Working back from $`1019`$.** The $`p`$ with $`p\#+1`$ prime follow no growth law that can be inverted. Caldwell and Gallot's heuristic (*Math. Comp.* 71, 2002) predicts only a count, about $`e^\gamma\ln x`$ such $`p\le x`$. Between $`7`$ and $`1019`$ that is about $`9`$; there are $`4`$ ($`11,31,379,1019`$). Starting from $`1019`$, nothing recovers $`31`$ or $`379`$.
- **For Brocard.** Each prime found this way settles one or two $`n`$ next to it. None of it reaches the $`n`$ in between, which is where the open problem lives. The identity and the factorial primes are checks in `brocard_class.py`.

**Review 47.10 (an external "verification and audit summary", 16 October 2026).** It called the framework "mathematically sound, self-consistent, and structurally rigorous". It verified three facts and then gave a blueprint.
- **The three facts.**
  - $`\mathbb Z/5040\cong\mathbb Z/16\times\mathbb Z/9\times\mathbb Z/5\times\mathbb Z/7`$ is correct.
  - $`196560=39\cdot7!`$ is correct, and it is already Identity 9.10, where it is cited without being made to identify anything. The 196560 minimal vectors have norm $`4`$ in the even unimodular scaling, not $`2`$.
  - $`26861`$ is correct as the first prime at which primes $`\equiv1\pmod4`$ outnumber those $`\equiv3\pmod4`$ (Leech, 1957). It is not a threshold: the lead returns at $`26863`$, changes again at $`616841`$, and changes 106 times below $`7\times10^5`$, and infinitely often (Littlewood, 1914). The bias does come from prime squares lying in the class $`1\bmod 4`$ (Rubinstein–Sarnak, 1994, under GRH and a linear-independence hypothesis), but that is the fact that odd squares are $`1\bmod 8`$, not Fermat's little theorem.
- **The blueprint is not a set of statements.** Sentences such as "Wilson's theorem acts as a self-authenticating passport" or "this guarantees that local statistical waves never corrupt the rigid arithmetic architecture" assert nothing that could be checked. The bound quoted from Proposition 45.2 is missing its formula; it is $`k\le(n+2)/4`$, and Theorem 46.3 sharpens it to $`j\in\{1,2,3,6\}`$ for $`n\ge2\cdot10^6`$. "$`196560=39\cdot7!`$ proves that factorial scaling mirrors optimal packings" is not a proof of anything.
- **Where patterns of primes can and cannot help.** The note, and the question that came with it, ask to combine every known way of grouping primes (CRT, Fermat, Wilson, Dirichlet, the totient, Euclid primes). The record already draws the line.
  - *Alone, they cannot separate large $`n`$ from a solution.* Any such pattern is a congruence condition to some fixed modulus $`M`$, and $`n!+1\equiv1\pmod M`$, a square, as soon as $`M\mid n!`$ (45.1). The only local obstructions come from primes $`p>n`$ that depend on $`n`$: the hunter, one $`n`$ at a time.
  - *With size, they do.* Theorem 46.3 is exactly such a combination: the laws of apparition (Fermat and Euler for Lucas sequences), Dirichlet's theorem in explicit form (Bennett–Martin–O'Bryant–Rechnitzer), the totient bound (Rosser–Schoenfeld) and rank halving. Weighed against the size of the unit, they cut the exponent from about $`n/4`$ values to four, for every $`n\ge2\cdot10^6`$ at once.
  - *What is left is itself a prime-pattern problem.* Open 46.6 asks how the parity of $`\nu_p(n!)`$ is distributed over the primes $`p\le n/2`$ in the classes $`\pm1\bmod 2j`$, weighted by $`\ln p`$. That is the place where Dirichlet- and Chebyshev-type equidistribution, in the intervals $`(n/(k+1),n/k]`$ and for small primes, would have to do the work.

### Grade and scope

- **Grade.**
  - Lemma 47.0 is proved, citing Breusch; the cited step is checked to $`10^6`$.
  - Computation 47.1 is exact and unconditional for $`4\le n\le52`$.
  - The data for $`53\le n\le170`$ come from PARI's `quadclassunit`, which is conditional on GRH and on PARI's default parameters. A rerun with the larger parameter `tech=[0.1,6]` gives the same groups, invariants and regulators for every $`n\le130`$ (`research/brocard/class_pari_tech6.json`). PARI's algorithm is randomized. At $`n=67`$, $`104`$, $`113`$, $`118`$ and $`124`$ a run stopped with an internal error and was repeated; at the last four the repeat used `[0.3,6]`.
  - Proposition 47.2 is proved, from Dirichlet's formula and Gauss's genus theory.
  - Comparison 47.3 is data. Cohen–Lenstra is a conjecture; Fouvry–Klüners is a theorem about averages, not about this family.
  - Remark 47.4 is exposition of classical results. Correction 47.5 is exact. Review 47.6 is checked against the data, and its two facts are in the self-test. Remark 47.7 is exact and classical, with Costa–Gerbicz–Harvey cited for the Wilson primes beyond $`10^4`$. Review 47.8 is exact: the Euclid primes are proved prime, and the factors of the composite cases are given. Remark 47.9 is exact except for the Caldwell–Gallot count, which is a heuristic. Review 47.10 is a reading against the record; its prime-race counts were recomputed to $`7\times10^5`$.
- **New here, as far as we know:**
  - the class groups of $`\mathbb Z[\sqrt{K_n}]`$ as a family, and the observation that they are genus plus a small remainder;
  - 45.8 in the form $`g_n<G_n`$;
  - the thin spot at $`n=33`$;
  - the correction at $`n=8`$.
- **Not new.** Reduction of indefinite forms, genus theory, the class number formula, Cohen–Lenstra, Fouvry–Klüners, Hecke, Zagier.
- **For the framework.** Class numbers are still not a proof ingredient. They explain why 45.8 should be true: the principal genus is small, as for random fields, and the ceiling grows exponentially. They also show where it comes closest to failing, at $`n=33`$. They do not shorten the gap to a proof.
- **For CI.** Add `python3 scripts/brocard_class.py --selftest` to the certificate workflow.

**Floor, 15 October 2026 (after Supplement 47).**
- **Unconditionally.** No solution for $`8\le n\le10^9`$, and none on the window past $`10^{15}`$ (44.4, 44.5). A solution with $`n\ge2\cdot10^6`$ has exponent $`j\in\{1,2,3,6\}`$ (46.3, computer-assisted; independent check pending).
- **Conditionally.** Only $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it, and for $`n\ge7`$ Open 45.8 is the bound $`g_n<G_n`$ on the principal genus (47.2), true for $`29\le n\le8000`$. Open 46.6 reduces Open 7.3 to $`j=1`$.

---

## 48. Supplement, 16 October 2026: the ledger for Open 46.6

Review 47.10 ended on a question. Open 46.6 is itself a problem about how primes are distributed, so how far do the known patterns of primes reach toward it? This supplement builds a ledger. It splits the refined test of 46.6 into the pieces that decide it, measures each piece at every $`n`$ up to $`10^7`$, and marks which pieces a theorem controls. In short:
- **$`j=3`$ and $`j=6`$: parity alone suffices at every $`n`$ checked.** For every $`n`$ in $`[10^3,10^7]`$, the primes with even exponent in $`n!`$ already fall short of the required size; the sign is not needed. The worst cases are $`n=4128`$ (ratio $`0.948`$, $`j=3`$) and $`n=10058`$ ($`0.814`$, $`j=6`$). Above $`10^5`$ the worst are $`0.900`$ and $`0.807`$.
- **$`j=2`$ is a balance, and the refined test fails at small $`n`$.** For $`j=2`$, the parity test asks exactly whether the primes with odd exponent carry more than half of $`\ln n!`$ (Proposition 48.1). It fails at 65% of $`n`$. With the sign, the refined test still fails at 17 values of $`n`$ between $`1041`$ and $`10540`$; the largest ratio is $`1.095`$, at $`n=1920`$ (Correction 48.3). Beyond $`3\cdot10^4`$, the riskiest $`n`$ up to $`10^6`$ all pass; the closest is $`n=131041`$, at $`0.957`$.
- **The worst cases are Berend points.** These are the $`n`$ at which many small primes have even exponent at once; at $`n=1571906`$, every odd prime below $`53`$ does. Erdős and Graham asked whether such $`n`$ exist for every finite set of small primes, and Berend (1997) proved that they do.
- **What theorems certify.** Explicit counts of primes in progressions certify at most about 7% of the pool (near $`n=10^8`$), falling to 1% at $`n=10^{100}`$. The test needs a third ($`j=3,6`$) or a half ($`j=2`$).
- **What Open 46.6 asks.** Three questions of different kinds: primes in short intervals, the parity of $`\nu_p(n!)`$ over small primes (a uniform converse of Berend's theorem), and, for $`j=2`$, Legendre symbols of factorials. Open 48.5 states them.

Program: `scripts/brocard_ledger.py` (standard library; `--selftest`, 13 checks, about 4 s; `--ledger N [--sign]`, `--scan N`, `--sign-scan A B`, `--candidates N W TOP`, `--project`). Logs: `research/brocard/ledger_scan_1e7.out`, `research/brocard/ledger_sign_scan_30000.out`, `research/brocard/ledger_candidates_1e6.out`, `research/brocard/ledger_points.out`, `research/brocard/ledger_project.out`.

### Part A. The ledger

**Definition 48.0.** Fix $`j\in\{2,3,6\}`$ and put $`q=2j`$. The pool is $`A_j(n)=\sum\lfloor\nu_p(n!)/2\rfloor\ln p`$ over primes $`p\le n/2`$ with $`p\equiv\pm1\pmod q`$ (46.2). It splits into four pieces:

| Piece | Primes | Fate in the refined test |
|---|---|---|
| $`L_{\mathrm{odd}}`$ | $`p>\sqrt n`$, $`k=\lfloor n/p\rfloor`$ odd | removed: $`p\mid K_n`$ |
| $`L_{\mathrm{even}}`$ | $`p>\sqrt n`$, $`k`$ even | kept by parity |
| $`S_{\mathrm{odd}}`$ | $`p\le\sqrt n`$, $`\nu_p(n!)`$ odd | removed: $`p\mid K_n`$ |
| $`S_{\mathrm{even}}`$ | $`p\le\sqrt n`$, $`\nu_p(n!)`$ even | kept by parity |

For $`p>\sqrt n`$, $`\nu_p(n!)=\lfloor n/p\rfloor`$, so the large primes fall into the intervals $`(n/(k+1),n/k]`$, one for each $`k`$. Among the kept primes, the sign then removes those with $`p\not\equiv(K_n/p)\pmod q`$. What is left is $`A^*_j(n)`$ of 46.6, and the refined test excludes $`j`$ at $`n`$ when $`A^*_j(n)<R_j(n)`$, with $`R_j`$ as there.

**Leading order.** The prime number theorem in progressions, applied interval by interval and ignoring error terms, gives these shares of the pool.
- $`A_j/R_j\to2j/(\varphi(j)\varphi(2j))`$, which is $`2`$, $`3/2`$, $`3/2`$ for $`j=2,3,6`$ (46.2). So the test must remove a share $`1/2`$, $`1/3`$, $`1/3`$ of the pool.
- The large primes carry half the pool, since $`\sum_{2\le k\le\sqrt n}\lfloor k/2\rfloor/(k(k+1))=\tfrac14\ln n+O(1)`$. The odd and the even $`k`$ carry a quarter each.
- The small primes carry the other half. No interval structure decides their parity: $`\nu_p(n!)=(n-s_p(n))/(p-1)`$ depends on all the base-$`p`$ digits of $`n`$.
- The sign removes about half of what parity keeps.

So parity removes a quarter, plus whatever share of the small-prime half has odd exponent. If that share is a half, parity removes about half the pool. That beats $`1/3`$ ($`j=3,6`$) comfortably, and meets $`1/2`$ ($`j=2`$) exactly.

**Table 48.1 (the ledger at four $`n`$, as shares of the pool).** "Need" is $`1-R/A`$. The last two columns are ratios to $`R`$; a ratio below $`1`$ excludes $`j`$.

| $`n`$ | $`j`$ | $`A/R`$ | need | $`L_{\mathrm{odd}}`$ | $`L_{\mathrm{even}}`$ | $`S_{\mathrm{odd}}`$ | $`S_{\mathrm{even}}`$ | sign | parity | refined |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $`10^5`$ | 2 | 2.00 | 0.50 | 0.229 | 0.272 | 0.288 | 0.211 | 0.211 | 0.967 | 0.545 |
| | 3 | 1.33 | 0.25 | 0.243 | 0.290 | 0.242 | 0.224 | 0.280 | 0.683 | 0.311 |
| | 6 | 1.12 | 0.10 | 0.254 | 0.328 | 0.240 | 0.178 | 0.243 | 0.564 | 0.294 |
| $`10^6`$ | 2 | 2.00 | 0.50 | 0.241 | 0.263 | 0.233 | 0.263 | 0.265 | 1.053 | 0.522 |
| | 3 | 1.36 | 0.27 | 0.253 | 0.276 | 0.194 | 0.277 | 0.260 | 0.753 | 0.399 |
| | 6 | 1.18 | 0.16 | 0.270 | 0.299 | 0.184 | 0.247 | 0.258 | 0.646 | 0.341 |
| $`10^7`$ | 2 | 2.00 | 0.50 | 0.240 | 0.265 | 0.233 | 0.262 | 0.266 | 1.054 | 0.521 |
| | 3 | 1.38 | 0.28 | 0.250 | 0.276 | 0.243 | 0.231 | 0.261 | 0.702 | 0.340 |
| | 6 | 1.23 | 0.19 | 0.266 | 0.291 | 0.220 | 0.223 | 0.291 | 0.633 | 0.275 |
| $`10^8`$ | 2 | 2.00 | 0.50 | 0.240 | 0.264 | 0.268 | 0.228 | – | 0.983 | – |
| | 3 | 1.40 | 0.29 | 0.249 | 0.273 | 0.278 | 0.200 | – | 0.662 | – |
| | 6 | 1.27 | 0.21 | 0.262 | 0.287 | 0.271 | 0.181 | – | 0.592 | – |

- **The intervals follow Dirichlet.** $`L_{\mathrm{odd}}`$ agrees with the prediction of the prime number theorem in progressions to within $`0.02`$ of the pool at every $`n`$, and to within $`0.002`$ at $`10^7`$ and $`10^8`$.
- **The small primes do not.** $`S_{\mathrm{odd}}`$ moves between $`0.18`$ and $`0.29`$ with $`n`$. This is where the digits of $`n`$ decide.
- **The need rises.** For $`j=3`$ it climbs from $`0.25`$ at $`10^5`$ to $`0.29`$ at $`10^8`$, toward its limit $`1/3`$.
- **The sign** removes about half of the kept mass at every $`n`$ ($`10^8`$ was run without it).

**Proposition 48.1 ($`j=2`$ is a balance).** Let $`n\ge4`$, $`L=\ln n!`$, and $`F_n=\sum\nu_p(n!)\ln p`$ over the odd primes $`p`$ with $`\nu_p(n!)`$ odd. Then the mass kept by parity for $`j=2`$ is $`\tfrac12\bigl(L-\nu_2(n!)\ln2-F_n\bigr)`$. The parity test excludes $`j=2`$ at $`n`$ if and only if
```math
F_n>\tfrac12L-\bigl(1+[\nu_2(n!)\text{ odd}]\bigr)\ln2 .
```

*Proof.* For $`j=2`$ the pool is every odd prime $`p\le n/2`$. An odd prime above $`n/2`$ has $`\nu_p=1`$, which is odd. So the kept mass is $`\tfrac12\sum\nu_p\ln p`$ over the odd primes with $`\nu_p`$ even, which is $`\tfrac12(L-\nu_2\ln2-F_n)`$. Also $`R_2=T/2-\lfloor\nu_2/2\rfloor\ln2`$ with $`T=L/2+\ln2`$. Comparing the two gives the criterion. □
- **Reading.** The primes of odd exponent must carry more than half of $`\ln n!`$. At leading order the two halves balance, so for $`j=2`$ parity alone is a coin toss. It fails at 65.3% of the $`n`$ in $`[10^3,10^7]`$. The sign has to do the rest.
- **Checked** at seven $`n`$ in the self-test, both the identity and the criterion.

### Part B. Every $`n`$

**Computation 48.2 (all $`n`$ up to $`10^7`$, incrementally).** Going from $`(n-1)!`$ to $`n!`$ changes $`\nu_p`$ only for the $`p`$ dividing $`n`$. A prime enters the pool at $`n=2p`$ and moves from the large side to the small side at $`n=p^2`$, and $`p`$ divides both. So the four pieces can be updated with a few operations per $`n`$. The program checks the update against the direct ledger.
- **Parity alone, every $`n`$ in $`[10^3,10^7]`$** (97 s).
  - $`j=3`$: never fails. The worst ratio is $`0.948`$, at $`n=4128`$. For $`n\ge10^4`$ it is $`0.916`$ (at $`72910`$), and for $`n\ge10^5`$ it is $`0.900`$ (at $`1571906`$).
  - $`j=6`$: never fails. The worst is $`0.814`$, at $`n=10058`$; for $`n\ge10^5`$ it is $`0.807`$ (at $`4742650`$).
  - $`j=2`$: fails at $`6533490`$ of the $`9999001`$ values of $`n`$ (65.3%).
- **With the sign, every $`n`$ in $`[10^3,3\cdot10^4]`$** (98 s).
  - $`j=3`$ and $`6`$: never fail. The worst ratios are $`0.597`$ ($`n=1922`$) and $`0.551`$ ($`n=1530`$).
  - $`j=2`$: fails at 17 values: $`1041`$, $`1162`$, $`1440`$, $`1612`$, $`1683`$, $`1920`$, $`1998`$, $`2044`$, $`2436`$, $`3166`$, $`3329`$, $`4554`$, $`6419`$, $`6587`$, $`6691`$, $`9046`$, $`10540`$. The largest ratio is $`1.095`$, at $`n=1920`$.
- **Beyond $`3\cdot10^4`$, at the riskiest $`n`$.** A failure for $`j=2`$ needs a large parity ratio. So in each window of $`10^4`$ between $`3\cdot10^4`$ and $`10^6`$, the five $`n`$ with the largest parity ratio were decided with the sign. None of the 486 fails. The closest is $`n=131041`$, with refined ratio $`0.957`$ (parity ratio $`1.351`$); next come $`128837`$ ($`0.898`$) and $`419328`$ ($`0.885`$). For $`j=3`$ and $`6`$, the largest refined ratios among them are $`0.575`$ and $`0.484`$. This is a targeted sample, not every $`n`$ (963 s).

**Remark 48.2.1 (the worst cases are Berend points).** At the worst $`n`$, many small primes have even exponent at once.
- $`n=4128`$ ($`j=3`$, parity): every odd prime below $`59`$ except $`31`$.
- $`n=1571906`$ ($`j=3`$ above $`10^5`$): every odd prime below $`53`$.
- $`n=72910`$: every odd prime below $`59`$. $`n=1920`$ ($`j=2`$ with the sign): every odd prime below $`41`$.
- $`n=4742650`$ ($`j=6`$): every prime of the $`j=6`$ pool ($`\pm1\bmod12`$) below $`131`$.
- $`n=1040`$ ($`j=2`$, parity): the first $`n\ge1000`$ with even exponent at $`3,5,7,11,13`$.
- $`n=131041`$ (the closest $`j=2`$ case beyond $`3\cdot10^4`$, with the sign): every odd prime below $`31`$.

Erdős and Graham (1980) asked whether, for every $`k`$, some $`n!`$ has even exponent at each of the first $`k`$ primes. Berend (*J. Number Theory* 64, 1997) proved that it does, for infinitely many $`n`$ with bounded gaps. Berend and Kolesnik (*J. Number Theory* 124, 2007) count such $`n`$ with a power-saving error term. These are the $`n`$ at which $`S_{\mathrm{odd}}`$ is smallest, and the ledger finds its worst cases there.

**Correction 48.3 (to Computation 46.6).** Computation 46.6 tested five values of $`n`$, from $`10^3`$ to $`10^5`$, and found every refined ratio below $`1`$. That is right at those $`n`$. But the refined test does not exclude $`j=2`$ at the 17 values listed in 48.2, all between $`1041`$ and $`10540`$. So the refined test does not hold at every $`n\ge10^3`$, and the five-point sample did not show it. Nothing changes for $`j=3`$ and $`6`$. Brocard is not affected: those $`n`$ are excluded by the sieve (44.4).

### Part C. What a theorem certifies

**Computation 48.4 (explicit Dirichlet).** Take odd $`k\ge3`$ with $`Y=n/(k+1)\ge\max(10^6,\sqrt n)`$, and $`X=n/k`$. By (I1) of 46.3, the classes $`\pm1\bmod q`$ carry at least $`2(X-Y)/\varphi(q)-0.048\,(X/\ln X+Y/\ln Y)`$ on $`(Y,X]`$. That certifies part of $`L_{\mathrm{odd}}`$, and nothing else. The bound stays positive only while the interval is long against the error, that is for $`k`$ up to about $`\ln n/(0.05\,\varphi(q))`$.

| $`n`$ | $`10^7`$ | $`10^8`$ | $`10^9`$ | $`10^{12}`$ | $`10^{20}`$ | $`10^{50}`$ | $`10^{100}`$ |
|---|--:|--:|--:|--:|--:|--:|--:|
| certified share, $`j=3`$ | 0.030 | 0.068 | 0.065 | 0.055 | 0.039 | 0.020 | 0.011 |
| intervals up to $`k=`$ | 9 | 99 | 161 | 229 | 415 | 1125 | 2317 |

The shares are of the leading-order pool $`n\ln n/\varphi(q)`$, in floating point; $`j=6`$ and $`j=2`$ are similar. The share needed is $`1/3`$. Below $`n=4\cdot10^6`$ nothing is certified, because the third interval begins at $`n/4`$.
- **Why the errors do not cancel.** The weights that pick out odd $`k`$ jump at every $`k`$, so the error terms of the interval counts add up instead of cancelling. Over all $`k`$ together the weights $`\lfloor k/2\rfloor`$ change by at most $`1`$ per step, and the errors telescope. That is why 46.3 controls the whole pool but nothing controls its split by parity.
- **Under the generalized Riemann hypothesis.** Prime counts in progressions become reliable on intervals of length about $`\sqrt X\ln^2X`$, that is for $`k`$ up to about $`n^{1/3}`$. Those intervals carry about a sixth of the pool ($`\tfrac14\ln n^{1/3}`$ against $`\tfrac12\ln n`$), still short of a third.

### Part D. What Open 46.6 asks

**Open 48.5 (Open 46.6, split into three).** For all large $`n`$:
- **(a) Large primes.** Count the primes in $`(n/(k+1),n/k]`$ in the classes $`\pm1\bmod2j`$, separately for odd and even $`k`$, for $`k`$ up to $`\sqrt n`$. Explicit theorems reach $`k\lesssim\ln n`$, and the generalized Riemann hypothesis $`k\lesssim n^{1/3}`$. In aggregate, the data match the prediction to within $`0.02`$ of the pool at every $`n`$ tested.
- **(b) Small primes.** The primes $`p\le\sqrt n`$ of even exponent must not carry too much of the small-prime half of the pool. For $`j=3`$ and $`6`$, if (a) supplies its quarter, it suffices that the odd-exponent small primes carry more than a twelfth of the pool, that is, more than a sixth of the small-prime half. This would be a uniform, quantitative converse to Berend's theorem. Berend lets any fixed finite set of small primes have even exponent together; what is needed is that no large $`n`$ gives the even-exponent primes five-sixths of the weight $`\sum\ln p/p`$ over the pool primes $`p\le\sqrt n`$. No such statement is known.
- **(c) For $`j=2`$, also the sign.** By 48.1, parity is a coin toss for $`j=2`$, so the sign must remove a positive share. For a large prime, with $`n=kp+r`$, the sign is the Legendre symbol of $`(-1)^k\,k!\,r!`$ modulo $`p`$. So (c) is an equidistribution question for factorials modulo primes. Since the refined test fails at 17 values up to $`10540`$, (c) can only hold from some point on.

- **What it means.** For $`j=3`$ and $`6`$, Open 46.6 is (a) and (b). On the data the margin is comfortable at typical $`n`$ (ratios $`0.6`$–$`0.75`$ at $`10^5`$–$`10^8`$) but thin at Berend points ($`0.90`$ above $`10^5`$). And the share needed rises toward $`1/3`$ as $`n`$ grows. So the data neither establish the statement for large $`n`$ nor threaten it. For $`j=2`$ the refined test is fragile by construction.
- **What the patterns of primes contribute.** Dirichlet gives (a), but only through short intervals. Wilson's theorem and the digit formula give the signs in (c). Erdős, Graham and Berend give the obstruction in (b), and its worst cases are exactly where the ledger finds them. The Chinese remainder theorem enters through Berend's construction. None of them closes any of the three.

### Part E. Audit, 17 October 2026

**Review 48.6 (an audit of Supplements 44–48).** On 17 October D. F. sent the current Master, with `brocard_ledger.py` and two of its outputs, and asked for an audit before they went into the repository. Each claim was checked in one of three ways:
- by rerunning the programs;
- by recomputing it with a second program that shares no routine with the first;
- by reading the proof line by line.

Nothing the record states as proved or computed turned out to be false. The corrections concern how four bounds were printed, one step stated without proof, a list with one prime left out, and a run time.

**Rerun.**
- **Self-tests.** All five pass (`brocard_hunter`, `brocard_bounds`, `brocard_j`, `brocard_class`, `brocard_ledger`), and so does the claims index.
- **The uploaded outputs.** The two outputs D. F. sent are byte-identical to `research/brocard/ledger_scan_1e7.out` and `research/brocard/ledger_points.out`.
- **Ledger runs.** Rerun here, apart from timings, these are identical line for line to the logs in `research/brocard/`:
  - `--scan 10000000`;
  - `--ledger N --sign` at $`10^5`$, $`10^6`$ and $`10^7`$;
  - `--ledger 100000000`;
  - `--project`;
  - `--candidates 1000000 10000 5`.
- **The whole workflow.** GitHub did not start CI on pull request #27: it refused the jobs because of the account's Actions spending limit. Instead, all 36 steps of `verify.yml` were run here, at the commit of this review, under Python 3.11 rather than the workflow's 3.12. All 36 pass, in 28 minutes. That includes the new audit step, which takes 37 s.
- **The hunt of 44.4.** The log `research/brocard/hunts/contig9.jsonl` covers $`[1,10^9]`$ in 1000 contiguous blocks. It records $`999999997`$ eliminations and the three solutions; the mean is $`2.0507`$ primes per $`n`$ and the largest is $`31`$, at $`n=826267555`$, which `--at` confirms (witness $`826268243`$). Route N re-derived a second random sample of 60 blocks, with seed $`20261017`$; 4 of them overlap the first sample. All 60 digests match (`research/brocard/hunts/contig9.verify2.out`), so 116 of the 1000 blocks have now been derived twice. The log of 44.5 covers its window contiguously, with mean $`2.0290`$ and largest $`30`$, as stated.

**Recomputed by a second program** (`research/brocard/audit_46_48.py`).
- **Libraries.** It uses mpmath and NumPy, so it sits in `research/`, outside the standard-library rule of `scripts/`. CI runs its quick form, about 40 s; `--full` runs the whole check, about 4 minutes (log: `research/brocard/audit_46_48_full.out`).
- **Methods.** It uses none of the routines of `brocard_j.py` or `brocard_ledger.py`, and every method differs:

| Claim | Second method | Result |
|---|---|---|
| Class sums $`C_q`$, $`q=2j\le10^5`$ (46.3) | For each prime $`p\le10^6`$, the even divisors $`q`$ of $`p\pm1`$; mpmath logarithms enclosed at $`10^{-45}`$ | Agree with `brocard_j` to $`4\times10^{-21}`$ |
| 46.3(a): least bound and least slope | mpmath, 60 digits | $`1.9548216`$ at $`j=12`$; slope $`0.07986`$ at $`j=12`$ |
| 46.3(b): base constant, $`B(10^{10})`$, bound for $`L\le10^{10}`$, $`E(10^5)`$ | the same | $`1.06390374`$, $`0.98267719`$, $`0.08122486`$, $`2.75718507`$; $`E`$ increases on $`k_1=10^5,\dots,10^{15}`$ |
| 46.3(c): $`G(10^5)`$, $`H_A`$, $`H_B`$, $`j\,r(j)^2`$ at $`5\cdot10^4`$ | the same | $`0.00420679`$, $`2.41218998`$, $`2.1753329`$, $`1784.103`$ |
| 46.3(c): $`T_1\le G`$ | Direct sum at $`q=100002`$; $`T_1`$ and $`G`$ at $`q=10^5,\dots,10^{15}`$ | $`0.0041078\le T_1\le G`$ |
| (I3) | $`\varphi(j)/j>r(j)`$ for every $`5\cdot10^4<j\le10^6`$; $`n=223092870`$ directly | Holds. At $`223092870`$ the constant $`2.50637`$ holds (margin $`2.4\times10^{-7}`$) and $`2.5`$ fails |
| Parity test, every $`n\in[10^3,10^7]`$ (48.2) | Fixed-point integers ($`\ln p`$ rounded to $`2^{-40}`$); each $`n`$ decided by an integer comparison | Identical: $`j=2`$ fails at 6,533,490 values; $`j=3,6`$ never fail; every worst case and tail as printed |
| Refined test, every $`n\in[10^3,3\cdot10^4]`$ (48.2, 48.3) | The sign from the unit part $`u_p(n)=n!/p^{\nu_p}\bmod p`$, a running product over $`m\le n`$; no $`K_n`$, no digit formula | The same 17 failures for $`j=2`$; worst $`1.0950`$ at $`1920`$. $`j=3,6`$ never fail ($`0.5969`$ at $`1922`$, $`0.5505`$ at $`1530`$) |
| Refined ratios at $`131041`$, $`128837`$, $`419328`$ | The same | $`0.9569`$, $`0.8976`$, $`0.8854`$ |
| Berend points (48.2.1) | Legendre's formula | All seven as stated |

- **The parity scan is now decided rigorously.**
  - The rounding moves each comparison by at most $`1.4\times10^{-4}`$. The smallest margin over all $`n`$ is $`5.9\times10^{-3}`$, at $`n=10091`$, $`j=2`$.
  - So every $`n`$ in $`[10^3,10^7]`$ is decided correctly. The parity results of 48.2 no longer rest on floating point.
  - In the sign scan the closest ratio to $`1`$ is $`8.8\times10^{-4}`$ away, far above the rounding of a sum of a few thousand double-precision terms.
- **A check that can fail.** Two wrong expected values were planted in a copy: $`10541`$ for $`10540`$, and $`4129`$ for $`4128`$. Both were reported with the values found, and the run failed.
- **A sharper Berend point.** At $`n=4128`$ the even run in fact reaches $`61`$: every odd prime below $`67`$ except $`31`$ has even exponent. The record's "below 59" is true but understated.

**Read line by line.** These proofs were read in full: 45.2, 45.4, 46.1, 46.2, 46.3, 47.0 and 48.1, and the leading-order shares of Part A. For 46.3, each step was derived again.
- **The left side.**
  - $`2T_n/(n-1)\ge L-1`$.
  - $`2\varphi(j)\,|\ln(1-\eta^{-2})|\le1`$; for $`n\ge2\cdot10^6`$ it is below $`10^{-17}`$.
- **The right side.** $`\lfloor\nu_p/2\rfloor\ln p\le\frac{n-1}2\cdot\frac{\ln p}{p-1}`$.
- **(a).** The partial summation with (I1), the step from $`\ln p/p`$ to $`\ln p/(p-1)`$, and the derivative bound (M1).
- **(b).**
  - The removed weight: a removed prime was counted with $`\ln p/(p-1)\ge2k\ln p/(n-1)`$, because $`p\le n/(2k+1)`$.
  - The error bound $`0.0960001\,k_1/(k_1^2-\ln(2k_1+2))`$, using $`X/\ln X+Y/\ln Y\le2X/\ln Y`$.
  - $`S=\tfrac12(H_{k_1+1}+\tfrac12H_{k_1}-H_{2k_1+1})`$, from $`k/((2k+1)(2k+2))=\tfrac12\bigl(\tfrac1{k+1}-\tfrac1{2k+1}\bigr)`$, and its lower bound.
- **(c).**
  - The integral comparison behind $`T_1`$.
  - The partial summation with (I2). Per class it gives at most $`\frac4{\varphi(q)}\bigl(\ln(x/q^2)+1+2/q^2+1/x\bigr)`$, within the stated $`1.0001`$. When $`x<q^2`$ the piece is empty; the proof bounds it by $`L`$, which is positive, so the bound stays valid.
  - $`r(j)`$, the four facts (M4), and the two anchor values.

The argument is correct as written, once the two gaps in the corrections below are filled.

**Corrections.**
1. **Printed bounds rounded the wrong way (46.3).** `brocard_j.py` printed its bounds rounded to the nearest digit. A printed bound should be rounded outward. Four were rounded the wrong way in the last digit:

   | Quantity | Value | Printed | Now |
   |---|---|---|---|
   | Base constant | $`1.06390374`$ | $`\ge1.063904`$ | $`\ge1.063903`$ |
   | $`B(10^{10})`$ | $`0.98267719`$ | $`\le0.982677`$ | $`\le0.982678`$ |
   | Bound for $`j=4`$, $`L\le10^{10}`$ | $`0.08122486`$ | $`\ge0.081225`$ | $`\ge0.081224`$ |
   | $`H_A`$ | $`2.41218998`$ | $`\ge2.4122`$ | $`\ge2.4121`$ |

   - **Effect.** The program's pass/fail logic always used the interval ends, so no check was wrong. But the text wrote $`E(k_1)`$ with the constant $`1.063904`$, and as written that was not a lower bound. The least value at $`j=12`$ also appeared as $`1.954822`$; it is $`1.9548216`$.
   - **Fix.** The text now gives the corrected values, and the least value as $`\ge1.954821`$. The program prints lower bounds rounded down and upper bounds rounded up. No margin changes: the smallest is $`0.08`$.
2. **$`T_1\le G`$ for every $`q\ge10^5`$ (46.3(c)).** This was stated without proof, and checked only at $`q=10^5`$. The proof is now in 46.3(c). Its one numerical input, $`2\ln q/(q-1)<0.002`$ at $`q=10^5`$, is a new self-test check, the 19th.
3. **Euclid primes (47.7).** The list left out $`3=2\#+1`$, which is also $`\equiv3\pmod8`$. Review 47.8 already counted it among its seven. Corrected.
4. **Run time (48).** The docstring of `brocard_ledger.py` said the self-test takes about 20 s; it takes 2–4 s. Corrected.

**Notes; nothing to change.**
- **The terms left out of $`R_3`$ and $`R_6`$.** These required sizes leave out $`\varphi(j)\ln(1-\eta^{-2})`$, which is negative. So $`R_j`$ is slightly too large, and in principle the test could exclude a $`j`$ it should not.
  - The excess is $`2\eta^{-2}`$, at most $`2e^{-985}`$ for $`n\ge10^3`$. The margins are at least $`8.8\times10^{-4}`$, so no conclusion changes.
  - For $`j=2`$ nothing is left out, since $`\Phi_2=2u=\eta+\eta^{-1}>\eta`$.
  - $`T=\tfrac12\ln n!+\ln2`$ is below $`\ln(m+\sqrt{n!})`$, which is the safe side.
- **Not rerun here.**
  - The full hunts of 44.4 and 44.5, about 30 minutes each. Their logs and route-N samples are in the repository, and a further sample of 44.4 was re-derived (under Rerun).
  - The PARI class groups of 47, which are conditional and outside CI.
- **Citations checked.**
  - Bennett–Martin–O'Bryant–Rechnitzer, Cor. 1.7: verbatim.
  - Rosser–Schoenfeld, Thm 15: its exception at $`223092870`$ is why the constant is $`2.50637`$.
  - Berend, *J. Number Theory* 64 (1997) 13–19: infinitely many $`n`$, with bounded gaps.
  - Berend–Kolesnik, *J. Number Theory* 124 (2007) 181–192: the count is $`x/(d\,m_1\cdots m_k)+O(x^{1-\delta})`$, with $`\delta`$ effective.
  - Erdős–Graham (1980), p. 77.

### Grade and scope

- **Grade.**
  - Proposition 48.1 is proved.
  - Computation 48.2 is exact in its valuations, with logarithms in floating point and ratios reported to three decimals; the incremental update is checked against the direct ledger. Review 48.6 decided the parity scan to $`10^7`$ again in exact integer arithmetic, with an explicit rounding bound, and recomputed the sign scan to $`3\cdot10^4`$ by a second method. Both agree exactly.
  - Review 48.6 is a Computation (the reruns and the second program) with four Corrections.
  - Correction 48.3 is exact.
  - Computation 48.4 is floating point and illustrative; nothing elsewhere rests on it.
  - Remark 48.2.1 is data, citing Erdős–Graham, Berend and Berend–Kolesnik.
  - Open 48.5 is open.
- **New here, as far as we know:**
  - the ledger, and the shares in Table 48.1;
  - Proposition 48.1;
  - the scans of every $`n`$, and the 17 failures of the refined test for $`j=2`$;
  - the identification of the worst cases with Berend points;
  - the split of Open 46.6.
- **Not new.** Berend's theorem, Berend–Kolesnik, the explicit prime number theorem in progressions, and the leading-order shares, which follow from the prime number theorem.
- **For the framework.** The refined test remains evidence. To prove it would need short-interval prime counts beyond any known theorem, and a converse of Berend's theorem that nobody has. For $`j=2`$ it is fragile. The case $`j=1`$ is untouched.
- **For CI.** Add `python3 scripts/brocard_ledger.py --selftest` to the certificate workflow. Since Review 48.6, CI also runs `research/brocard/audit_46_48.py` in its quick form: the 46.3 constants, the parity scan to $`2\cdot10^5`$, the sign scan to $`11000`$ (all 17 failures), and the points.

**Floor, 16 October 2026 (after Supplement 48).**
- **Unconditionally.** No solution for $`8\le n\le10^9`$, and none on the window past $`10^{15}`$ (44.4, 44.5). A solution with $`n\ge2\cdot10^6`$ has exponent $`j\in\{1,2,3,6\}`$ (46.3, computer-assisted; independent check pending).
- **Conditionally.** Only $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3. Open 45.8 implies it; for $`n\ge7`$ it is the bound $`g_n<G_n`$ (47.2). Open 46.6 would reduce Open 7.3 to $`j=1`$; it splits into Open 48.5(a)–(c), and for $`j=2`$ the refined test fails at 17 values of $`n`$ up to $`10540`$ (48.3).

**Floor, 17 October 2026 (after Review 48.6).**
- **Unconditionally.**
  - No solution for $`8\le n\le10^9`$, and none on the window past $`10^{15}`$ (44.4, 44.5).
  - A solution with $`n\ge2\cdot10^6`$ has exponent $`j\in\{1,2,3,6\}`$ (46.3). The theorem is computer-assisted. Its constants were recomputed independently in 48.6; a human check is still pending.
- **Conditionally.** Only $`4,5,7`$ under Baker's explicit abc (45.5).
- **Still open.** Open 7.3, with the same reductions as above. The data of Supplement 48 now rest on two independent programs. The parity scan to $`10^7`$ is decided in exact integer arithmetic.

---

## 49. Supplement, 17 October 2026: the open problems, seen together

D. F. asked to step back and look at every open problem at once, in case one crosses over to another. This supplement lists them by cluster, records three crossings, and closes two lattice items. In short:
- **Open 17.6 is a Brocard-type problem.** The distance from $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ to the next square is a square exactly when $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ has a divisor very close to its square root. Brocard asks the same of $`n!`$, with a far narrower window. One divisor-counting model fits both stops (Logged 49.1).
- **The 5040 twists of no. 9 are the class $`2B`$ of $`J_2.2`$, twice** (Proposition 49.2). This closes Open 41.5(5); the $`7!`$ is $`|J_2|=5!\cdot7!`$, with no connection to Brocard's $`7!`$.
- **No $`\sqrt{-7}`$ structure on the Leech lattice reaches the primes 11 and 23** (Corollary 49.4). This closes Open 39.11(3).
- **Residue classes cannot decide Open 48.5(b).** The parity of $`\nu_2(n!)`$ is $`n`$ plus the Thue–Morse sequence, which is not periodic modulo anything (Remark 49.3).
- **An external gap review (Review 49.6)** proposed seven forward paths. None is both new and workable; two of the checks behind that verdict are recorded as 49.7 and 49.8.
- The central problems (7.3, 45.8, 48.5, the case $`j=1`$, the $`[72,36,16]`$ code) are unchanged. Open 49.5 lists the quick wins left.

Programs: `research/brocard/square_distance_model.py`, `research/nebe72/f7codes/twist9_centralizer.py` and `research/brocard/review_49_6_checks.py` (standard library; logs beside them).

### Part A. The open problems, by cluster

| Cluster | Open items | What kind of problem |
|---|---|---|
| Brocard, the core | 7.3 (Brocard itself); 45.8 $`=`$ 47.2 ($`g_n<G_n`$); 46.6 $`=`$ 48.5(a)–(c); the case $`j=1`$ | 45.8 needs a regulator or class-number bound no known method gives. 48.5 needs (a) primes in short intervals, (b) digit sums in many bases, (c) Legendre symbols of factorials. $`j=1`$ is untouched |
| Brocard, around it | 17.6 (see 49.1); 43.10(1), 44.8(2), 44.8(3) (read Naciri 2025 and Matson 2017); 44.8(1) (searching further) | Reading. A further search buys little (45.6) |
| Lattices, construction | 29.5 (a symmetric $`\Lambda'`$, its generator matrix over $`\mathbb Z[\alpha]`$, rank 216) | Explicit construction |
| Lattices, identification | 36.8 ($`P_b\otimes A_6`$, rank 18); 39.11(1) (two extremal rank-32 lattices); 41.5(1), 41.5(3) (Harada–Östergård, Niemeier types); 41.5(5) (the 5040 twists; closed by 49.2) | Lookups and isometry tests |
| Lattices, reach | 39.11(3) (primes 11, 23; closed by 49.4); 40.6(2) (codes at $`\sqrt{-7}`$); 41.5(2) (the same over $`\mathbb Z[\omega]`$) | Literature, and a finite code classification |
| Codes | 31.5, 32.6 (a $`[72,36,16]`$ code) | A famous open problem; 32.6 lists routes that avoid brute force |
| Applications, process | 33.3 (decoder); 42.8(2) (claims index for numbers); 42.8(3) (signal decay); the human check of 46.3 | Engineering and review |

### Part B. Three crossings

**Logged 49.1 (Open 17.6 and Brocard are one kind of problem).** Let $`L=\mathop{\mathrm{lcm}}\nolimits (1..n)`$ and $`a=\lceil\sqrt L\rceil`$.
- **The reformulation.** $`a^2-L=b^2`$ if and only if $`L=xy`$ with $`x\le y`$, both even, and $`(x+y)/2=a`$. Since $`(x+y)/2-\sqrt L=(\sqrt L-x)^2/(2x)`$, this asks for a divisor $`x`$ of $`L`$ within about $`\sqrt{2f}\,L^{1/4}`$ of $`\sqrt L`$, where $`f=a-\sqrt L`$. Brocard's $`n!=x(x+2)`$ asks for a divisor of $`n!`$ within about $`1`$ of $`\sqrt{n!}`$.
- **The model.** The logarithms of the divisors of $`N`$ are roughly Gaussian. Their mean is $`\ln\sqrt N`$ and their variance is $`\sum(\ln p)^2k(k+2)/12`$ over $`p^k\,\|\,N`$. The expected number of hits is the density at the centre, times the width of the window in log scale, times the share of divisor pairs that are both even.
- **The numbers.**
  - Of the 16 jumps of $`L`$ up to $`36`$, 14 give a square, against 8.2 expected by the model.
  - After $`36`$ the model expects $`0.76`$ hits on $`37`$–$`60`$, $`0.11`$ on $`61`$–$`100`$, and $`0.002`$ on $`101`$–$`4000`$. There are none.
  - The same model for Brocard expects $`0.34`$, $`0.23`$ and $`0.11`$ solutions at $`n=4,5,7`$, and $`0.13`$ for all $`n\ge8`$ together.
- **Reading.**
  - The stop is where the divisor count, growing like $`2^{\pi(n)}`$, falls behind the window, which shrinks like $`L^{-1/4}\approx e^{-n/4}`$. So no local rule at $`37`$ is expected; that answers the question 17.6 asked, heuristically.
  - The model underestimates small $`n`$ by a factor of about $`1.7`$. Scaled up, it still expects only about $`1.5`$ hits after $`36`$, almost all before $`60`$. So the stop at $`36`$ is unremarkable rather than forced, and a hit beyond $`100`$ would be a genuine surprise.
  - The three Brocard solutions followed by none are the same phenomenon with a far narrower window.
- **Grade.** Logged (heuristic). A proof would be of the same kind as a proof of Brocard, and none is expected.

**Proposition 49.2 (the 5040 twists of no. 9 are the class $`2B`$ of $`J_2.2`$, twice).** Let $`c`$ be a twist of structure no. 9. Conjugation by $`c`$ induces on $`J_2.2`$ the conjugation by an involution $`\bar\tau`$ of class $`2B`$. The map $`c\mapsto\bar\tau`$ is two-to-one, with $`c`$ and $`-c`$ giving the same $`\bar\tau`$. So the $`5040`$ twists are $`2\times2520`$, one pair for each of the $`2520`$ involutions of class $`2B`$.

*Proof.*
- **Setting.** By Nebe's Table 1 (quoted in Supplement 28), $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\text{no. }9)=2.J_2.2`$, whose quotient by its centre $`\{\pm1\}`$ is $`J_2.2=\mathrm{Aut}(J_2)`$ (Cited).
- **An involution $`\bar\tau`$.** The twist $`c`$ normalizes $`2.J_2.2`$, so conjugation by $`c`$ induces an automorphism of $`J_2.2`$. Since $`J_2`$ is simple with outer automorphism group of order $`2`$, $`J_2.2`$ is complete. So that automorphism is conjugation by a unique $`\bar\tau\in J_2.2`$. Since $`c^2=1`$, $`\bar\tau^2=1`$, and $`\bar\tau\ne1`$ because $`C(c)`$ is not the whole group.
- **Its centralizer.** Let $`\tilde C`$ be the preimage of $`C_{J_2.2}(\bar\tau)`$. On $`\tilde C`$, $`g\mapsto cgc^{-1}g^{-1}\in\{\pm1\}`$ is a homomorphism with kernel $`C(c)`$. So $`|C(c)|`$ is $`|\tilde C|`$ or $`|\tilde C|/2`$, that is, $`|C_{J_2.2}(\bar\tau)|\in\{240,480\}`$, since $`|C(c)|=480`$ (41.4).
- **The class.** The involutions of $`J_2.2`$ have centralizer orders $`3840`$ ($`2A`$), $`480`$ ($`2B`$) and $`672`$ ($`2C`$, outer) (ATLAS, Cited). Only $`2B`$ fits, with $`|C_{J_2.2}(\bar\tau)|=480`$, so $`C(c)`$ has index $`2`$ in $`\tilde C`$.
- **The count.** The twists form one class of $`5040`$ elements (41.4), and $`c\mapsto\bar\tau`$ commutes with conjugation. So its image is the whole class $`2B`$, with $`1209600/480=2520`$ elements, and each fibre has $`5040/2520=2`$ elements: $`c`$ and $`-c`$. □

- **Checked.** `research/nebe72/f7codes/twist9_centralizer.py` builds $`C(c)`$ as the automorphism group of the Paley code (order $`480`$, centre $`\{\pm1\}`$, derived subgroup $`2\times A_5`$). The element orders of $`C(c)/\{\pm1\}`$ are those of $`2\times S_5`$, an index-2 subgroup of order $`240`$ in $`C_{J_2.2}(2B)`$, as the proof requires.
- **Where $`7!`$ comes from.** $`|J_2|=604800=5!\cdot7!`$, and $`2520=|J_2|/240`$. So $`5040=2\,|J_2|/|C_{J_2}(2B)|`$. The $`7!`$ is this arithmetic.
- **What it answers.** Open 41.5(5), and the question 41.6 left: the twist class is the class $`2B`$ of $`J_2.2`$, doubled by the sign. It is not a class of size $`5040`$ inside $`J_2.2`$, and it has no relation to the $`2{\cdot}A_7`$ of no. 8, which belongs to a different structure. No mechanism connects this $`7!`$ with Brocard's $`7!+1=71^2`$.
- **Grade.** Proposition, given Nebe's group (Cited) and the ATLAS centralizer orders (Cited). The check is exploration.

**Remark 49.3 (residue classes cannot decide Open 48.5(b)).**
- **The parity.** $`\nu_2(n!)=n-s_2(n)`$, where $`s_2`$ is the binary digit sum. So its parity is $`n+t(n)\bmod2`$, where $`t`$ is the Thue–Morse sequence. That is not eventually periodic modulo any fixed modulus.
- **In general.** $`\nu_p(n!)=(n-s_p(n))/(p-1)`$ depends on all the base-$`p`$ digits of $`n`$.
- **Consequence.** The framework's modular tools ($`\mathbb Z/5040\mathbb Z`$, the classes modulo $`210`$ and $`630`$, the Chinese remainder theorem) cannot settle 48.5(b).
- **What it really is.** A question about the joint distribution of digit sums in several bases: Gelfond (1968), and the joint distribution of $`q`$-additive functions that Berend–Kolesnik (2007) build on. Open 48.5(b) needs that uniformity while the number of bases grows with $`n`$. No known result gives it.
- **Grade.** Remark; the parity identity is exact.

**Already crossed; nothing new.**
- **Størmer–Lehmer and Brocard** (7.27–7.32, 17.1, 45.2). A Brocard solution gives the consecutive smooth pair $`((m-1)/2,(m+1)/2)`$: for $`n=7`$ it is $`(35,36)`$. The prime $`71`$ is in Theorem 17.1's list because $`71^2-1=7!`$. So the record's starting point, $`71^2\equiv1\pmod{5040}`$, and the Brocard–Pell work are one equation.
- **Genus theory (47) and Nebe's classification.** This is an analogy only. Definite lattices have mass formulas that count the classes in a genus. For the indefinite forms of discriminant $`4K_n`$, the zeta function gives only $`h^+R^+`$, and that is why 45.8 is hard. No method transfers.

### Part C. Two closures, and the quick wins left

**Corollary 49.4 (Open 39.11(3) closes in the negative).** No Hermitian $`\mathbb Z[\alpha]`$-structure on the Leech lattice has a symmetry, linear or a twist, of order $`11`$ or $`23`$.

*Proof.*
- **The nine orders.** Every such structure is one of Nebe's nine. Their groups (28, 41.4) have orders:
  - $`15600=2^43\cdot5^213`$ (no. 1);
  - $`5760=2^73^25`$ (no. 2);
  - $`4368=2^43\cdot7\cdot13`$ (no. 3);
  - $`14400=2^63^25^2`$ (nos. 4, 5);
  - $`13824=2^93^3`$ (no. 6);
  - $`7056=2^43^27^2`$ (no. 7);
  - $`846720=2^73^35\cdot7^2`$ (no. 8);
  - $`2419200=2^93^35^27`$ (no. 9).
- **None reaches them.** No order is divisible by $`11`$ or $`23`$. A twist enlarges the group by a factor $`2`$ only.
- **For $`23`$, a reason independent of the table.** An element of order $`23`$ in $`\mathrm{GL}_{12}(\mathbb Q(\sqrt{-7}))`$ would need an eigenvalue $`\zeta_{23}`$. Its degree over $`\mathbb Q(\sqrt{-7})`$ is $`22>12`$, because the only quadratic subfield of $`\mathbb Q(\zeta_{23})`$ is $`\mathbb Q(\sqrt{-23})`$. □

- **Reading.** Every element of order $`11`$ or $`23`$ in $`\mathrm{Co}_0`$ is conjugate into $`M_{24}`$, the symmetry of the Golay-code picture, and none of them respects a $`\sqrt{-7}`$ structure. No choice of $`s`$ changes that. Reaching them would take a Hermitian structure over another ring, one in which $`\zeta_{11}`$ or $`\zeta_{23}`$ has small degree, such as $`\mathbb Q(\sqrt{-11})`$ or $`\mathbb Q(\sqrt{-23})`$. Whether the Leech lattice carries such structures with those symmetries is not addressed here.
- **Grade.** Corollary of Nebe's table (Cited) and an elementary degree count. With 49.2 it closes 39.11(3) and 41.5(5).

**Open 49.5 (quick wins left).**
1. **36.8.** Look up the rank-18 lattice (determinant $`7^3`$, minimum $`4`$, kissing number $`5418`$) in the Nebe–Sloane catalogue.
2. **43.10(1), 44.8(2).** Read Naciri (2025) and Matson (2017).
3. **46.3.** The human check.
4. **The ring question of 49.4.** Does the Leech lattice carry Hermitian structures over the integers of $`\mathbb Q(\sqrt{-11})`$ or $`\mathbb Q(\sqrt{-23})`$ whose symmetries contain elements of order $`11`$ or $`23`$, and do they have an octonionic description like Wilson's $`s`$? This is a literature question first, and not quick.

### Part D. An external gap review, read against the record

**Review 49.6 (17 October 2026).** D. F. supplied a review of Masters 11 and 12 by another AI system. It names four gaps and proposes seven forward paths. Each claim was checked against the record.
- **The status lines are mostly right.**
- **No forward path is both new and workable.** Two are already in the record and do not suffice. Three fail for reasons given below. Two are too vague to test.

| Proposed path | Verdict | Why |
|---|---|---|
| Linear forms in logarithms (Baker, Shorey–Tijdeman) on $`n!=P_k(u)`$ | In the record already; insufficient (7.27) | The primes of $`n!`$ grow with $`n`$, so this is not an $`S`$-unit equation for a fixed $`S`$. Shorey–Tijdeman gives only $`P(4u^2-1)\gg\log\log u`$. |
| 2-adic and 3-adic congruences on $`u`$, modulo $`3^m`$ for large $`m`$ | Fails (45.1) | For a fixed modulus $`M`$ and large $`n`$, $`M\mid n!`$, and $`u\equiv1\pmod M`$ gives $`P_k(u)\equiv0`$. No fixed modulus excludes a large $`n`$. Moduli that grow with $`n`$ are the sieve of 44: a computation, not an asymptotic argument. |
| A reduction homomorphism $`\mathbb Z[\sqrt{n!}]\to\mathbb Z/5040\mathbb Z`$ | Exists, and sees nothing (49.7) | It is the same map for every $`n\ge7`$. |
| Heegner discriminants, CM lifts of modular curves | Too vague to test | $`\mathbb Q(\sqrt{K_n})`$ is real quadratic, not CM, and no map is named. |
| Character degrees of $`W(F_4)`$ from Dirichlet characters | Fails (49.8) | Dirichlet characters are linear; $`W(F_4)`$ has only 4 linear characters. |
| Leech constructions as modules whose prime norms reflect factorial valuations | Too vague to test | No ring and no map is named. |
| Bounds for $`L(1,\chi_D)`$, $`D=4K_n`$, to force the genus structure | In the record already; insufficient (45.8, 47.4) | An upper bound on $`L(1,\chi_D)`$ bounds $`h^+R^+`$ from above. 45.8 needs $`R^+`$ large, which is the split between $`h^+`$ and $`R^+`$, and the zeta function does not see the split. Genus theory already fixes the factor $`2^{\mu-1}`$; the open part is $`g_n`$. |

**Proposition 49.7 (reduction modulo 5040 sees no $`n`$).**
- **Statement.** Let $`n\ge7`$. The ring homomorphisms $`\mathbb Z[\sqrt{n!}]\to\mathbb Z/5040\mathbb Z`$ are exactly the maps $`\sqrt{n!}\mapsto t`$ with $`420\mid t`$. There are 12 of them, and they are the same for every $`n`$. A Brocard unit $`m+\sqrt{n!}`$ maps to $`m+t`$, where $`m`$ is one of the 32 square roots of $`1`$ modulo $`5040`$; $`71`$ is one of them. To such a map every $`n\ge7`$ looks like $`n=7`$.
- *Proof.* A homomorphism is fixed by the image $`t`$ of $`\sqrt{n!}`$. It must satisfy $`t^2\equiv n!\equiv0\pmod{5040}`$. Since $`5040=2^4\cdot3^2\cdot5\cdot7`$, this means $`2^2\cdot3\cdot5\cdot7=420`$ divides $`t`$. Then $`m^2=n!+1\equiv1`$. □
- **Reading.** This is 45.1(2) in the language of rings. The bridge the review asks for exists, but it carries only the solution at $`7`$.
- **Checked.** Both counts by enumeration, in `research/brocard/review_49_6_checks.py`.

**Remark 49.8 (no character-table bridge for $`\varphi(5040)=|W(F_4)|`$).**
- **The two groups.** $`(\mathbb Z/5040\mathbb Z)^\times`$ is abelian, with $`1152`$ linear characters and $`1152`$ classes. $`W(F_4)`$ has a derived subgroup of order $`288`$, so only $`4`$ linear characters. It has $`25`$ classes and element orders $`1,2,3,4,6,8,12`$.
- **Why there is no bridge.** Dirichlet characters are all linear, so they cannot produce the degrees $`2`$–$`16`$ of $`W(F_4)`$. The groups share only their order, as Correction 20.2 found.
- **Checked.** By generating $`W(F_4)`$ from its simple reflections (the same program).

**Corrections to the review's text.**
- **"Conductor index $`k`$".** Theorem 46.3 restricts the exponent of the unit ($`m+S_n\sqrt{K_n}=\eta^j`$). The record keeps that apart from the conductor ("cond $`k`$", Section 8 and 9.10).
- **"Type C, $`3\le k\le(n+2)/4`$, lacks an obstruction for large $`n`$."** For $`n\ge2\cdot10^6`$, which covers all of the open range, 46.3 leaves only $`k\in\{3,6\}`$. That is two fixed equations, not a range.
- **"No solution for $`8\le n\le10^{15}`$" from Epstein–Glickman and the hunter.** The hunter covers $`n\le10^9`$ and the window $`[10^{15}-10^6,10^{15}+10^8)`$. With Epstein–Glickman, there is none below $`10^{15}+10^8`$.
- **"1001 as the base-10 pattern $`10^6-1`$."** In fact $`1001=10^3+1`$, which divides $`10^6-1`$ (Identity 9.11).
- **Omitted.** The lattice track's open items, the $`[72,36,16]`$ code and the split of Open 48.5. The review also predates the closures of 49.2 and 49.4.

### Grade and scope
- **Grades.**
  - 49.1 is Logged (heuristic).
  - 49.2 is a Proposition, given Nebe's group and the ATLAS (Cited).
  - 49.3 is a Remark, exact.
  - 49.4 is a Corollary.
  - 49.5 is Open.
  - Review 49.6 is a review. 49.7 is a Proposition and 49.8 a Remark, both exact and checked.
- **New here, as far as we know:**
  - reading Open 17.6 as a divisor-near-the-root problem, with one model for it and Brocard;
  - the identification of the 5040 twists of no. 9 with the class $`2B`$ of $`J_2.2`$;
  - the closure of 39.11(3).
- **Not new.**
  - The heuristic that $`n!+1`$ is a square with probability about $`1/\sqrt{n!}`$.
  - Fermat's reading of $`N=a^2-b^2`$.
  - Legendre's formula.
  - The digit-sum literature.
  - The ATLAS data and Nebe's table.
- **For the framework.**
  - Stepping back joined one stray item, 17.6, to the main Brocard line.
  - It explained one coincidence, 41.6, and closed two lattice items, 39.11(3) and 41.5(5).
  - It confirms that the hard core is a few problems of known kinds: regulators (45.8), short intervals and digit sums (48.5), and the $`[72,36,16]`$ code. None of the framework's own tools reaches them yet.

---

## 50. Supplement, 18 October 2026: structure no. 7 and the K3 surfaces with a symmetry of order 7

Open 36.8 asked to identify $`\Lambda_-=P_b\otimes A_6`$. That is the rank-18 part of $`\Lambda_{\mathbb O}`$ on which structures no. 7 and no. 8 are Galois conjugate. A discussion of "twists" on K3 surfaces, raised by D. F. on 17 October, pointed to where it lives. In short:
- **$`\Lambda_-`$ is a K3 lattice.** It is isometric to $`\Omega_7(-1)`$, the lattice moved by a symplectic automorphism of order 7 of a K3 surface (Garbagnati–Sarti). The certificate contains the isometry explicitly. This closes the first half of Open 36.8.
- **The symmetry behind it is the octonion index shift.** $`g:i_t\mapsto i_{t+1}`$ fixes $`s`$. On $`\Lambda_{\mathbb O}`$ it has frame shape $`1^37^3`$, the order-7 type that occurs on K3 surfaces: it fixes $`\Lambda_+`$ and moves $`\Lambda_-`$. On $`\Lambda_-`$, structure no. 8 is multiplication by the Gauss period $`g^3+g^5+g^6`$, and no. 7 by $`g+g^2+g^4`$.
- **Every twist of no. 7 inverts $`g`$.** All 392 twists are found explicitly, confirming the count $`196+196`$ of 41.4 by a second method. The two classes act alike on $`\Lambda_-`$ and differ on the Barnes part $`\Lambda_+`$.
- **The K3 side.** No symplectic automorphism of a K3 surface can invert one of order 7 (Mukai, and the classes of $`M_{23}`$). So the counterpart of a twist is not symplectic. The Klein quartic K3 surface carries the whole configuration, with complex conjugation in the role of $`\sigma`$.

Certificate: `scripts/k3_order7.py` (standard library, exact, about 30 seconds, 31 checks). Exploration: `research/nebe72/k3/`.

### Part A. The order-7 symmetry

**Proposition 50.1.** Let $`g`$ be the index shift $`i_t\mapsto i_{t+1}`$ and $`d`$ the doubling $`i_t\mapsto i_{2t}`$, with indices mod 7.
1. $`g`$ and $`d`$ are automorphisms of the octonion algebra. They fix $`s`$, map $`L`$ onto $`L`$, and generate $`\langle g,d\rangle\cong7{:}3`$.
2. On $`V_-`$ (the $`A_6`$ of 36.3), $`R_s=g^3+g^5+g^6`$ and $`L_s=g+g^2+g^4`$.
3. Applied in every slot, $`g`$ and $`d`$ preserve $`\Lambda_{\mathbb O}`$ and commute with $`L_s`$ and $`R_s`$. So they lie in the symmetry groups of both structure no. 7 and structure no. 8.
4. $`\mathop{\mathrm{tr}}\nolimits g^k=3`$ on $`\Lambda_{\mathbb O}`$ for $`k=1,\dots,6`$. So the characteristic polynomial is $`(x-1)^6\Phi_7(x)^3`$, and the frame shape is $`1^37^3`$.
5. The fixed lattice of $`g`$ is $`\Lambda_+`$ (rank 6, determinant $`7^3`$). The lattice it moves, the kernel of $`1+g+\cdots+g^6`$, is $`\Lambda_-`$ (rank 18, determinant $`7^3`$).

*Proof.* Every item is an exact computation in the certificate. For 2: $`V_-\otimes\mathbb Q`$ is a one-dimensional $`\mathbb Q(\zeta_7)`$-space on which $`g`$ acts as $`\zeta_7`$. $`R_s`$ commutes with $`g`$ and satisfies $`x^2+x+2=0`$, so it is one of the two Gauss periods; the computation says which. □

- **Two notes.**
  - The frame shape $`1^37^3`$ is that of a permutation of cycle type $`1^37^3`$ in $`M_{24}`$. It is the order-7 class of $`\mathrm{Co}_0`$ with a rank-6 fixed lattice; the other class, $`1^{-4}7^4`$, fixes nothing.
  - The order-7 elements of the PSL$`_2(7)`$ factor (the Barnes side) are of that other kind (50.4 of the certificate: trace $`-4`$, no fixed vectors). So among the order-7 symmetries of no. 7, the octonionic one is the one with a fixed lattice.
- **Reading.** Corollary 36.6 said that no. 7 is no. 8 with the Galois twist applied on $`\Lambda_-`$. In terms of $`g`$, the two structures on $`\Lambda_-`$ are the two Gauss periods of one automorphism of order 7: $`g`$ and $`g^{-1}`$ give the two structures.

### Part B. Open 36.8: $`\Lambda_-`$ is $`\Omega_7`$

**Theorem 50.2.** $`\Lambda_-\cong\Omega_7(-1)`$. Here $`\Omega_7`$ is the coinvariant lattice of a symplectic automorphism of order 7 of a K3 surface: the orthogonal complement of the invariant lattice in $`H^2(X,\mathbb Z)`$.

*Proof.* Garbagnati and Sarti (*J. Algebra* 318, 2007, Prop. 4.6) give $`\Omega_7`$ as a negative definite lattice of rank 18 with Gram matrix $`M_{GS}`$ in their basis $`b_1,\dots,b_{18}`$ (Cited, as printed). Its discriminant is $`7^3`$, and its discriminant form is $`(\mathbb Z_7(4/7))^{\oplus3}`$. The certificate gives 18 vectors of $`\Lambda_-`$ with Gram matrix $`-M_{GS}`$. Since $`\det M_{GS}=343=\det\Lambda_-`$, they are a basis of $`\Lambda_-`$. □

- **How it was found.**
  - A lattice-reduction (LLL) basis of each lattice consists of 18 vectors of norm 4.
  - Both lattices have exactly 5418 vectors of norm 4 and 133056 of norm 6.
  - A backtracking search over the minimal vectors then matched the two bases.
  - The certificate checks only the result: membership, the Gram matrix, and the determinant.
- **What it adds.**
  - **An octonionic model of $`\Omega_7`$.** $`\Omega_7(-1)`$ is the part of Wilson's Leech lattice moved by the octonion index shift, that is, $`P_b\otimes_{\mathbb Z[\alpha]}A_6`$. There $`A_6`$ is $`\mathbb Z[\zeta_7]`$ with its trace form, which matches Garbagnati–Sarti's description of $`\Omega_7`$ as a $`\mathbb Z[\zeta_7]`$-lattice of rank 3.
  - **Its kissing number.** $`\Omega_7`$ has $`5418`$ vectors of norm $`-4`$ and no roots.
- **Open.** The second half of Open 36.8 is unchanged: whether this split explains the norm-6 count of no. 7 from that of no. 8.

### Part C. The twists of no. 7

**Proposition 50.3.**
1. **$`\tau`$ and $`\sigma`$.** The map $`\tau`$ of 38.1 inverts $`g`$, commutes with $`d`$, and turns $`L_s`$ into $`L_{\bar s}`$ as well as $`R_s`$ into $`R_{\bar s}`$. So $`\sigma=\kappa\otimes\tau`$ (38.3) is a twist of structure no. 7 as well as of no. 8, and $`\sigma g\sigma=g^{-1}`$.
2. **The group.** $`\mathrm{Aut}_{\mathbb Z[\alpha]}(\text{no. }7)=\pm\mathrm{PSL}_2(7)\times\langle g,d\rangle`$: the PSL$`_2(7)`$ acts on the Barnes side, and the 7056 elements are distinct and preserve the structure. The order $`7056`$ is Nebe's (Cited).
3. **All the twists.** The twists of no. 7 are the 392 maps $`\sigma pf`$. Here $`p`$ runs over the 56 Barnes-side elements with $`(\sigma p)^2=1`$, and $`f`$ over the seven powers of $`g`$.
   - They form two classes of 196 under conjugation, which confirms 41.4 by a second method.
   - Every one of them inverts $`g`$.
   - Every one is also a twist of no. 8.
4. **What they fix.** Each twist fixes a lattice of rank 12 and determinant $`2^{12}`$, the $`\sqrt2\,D_{12}^+`$ of 40.1(5). The part fixed by $`g`$ as well has rank 3. Its determinant is $`392`$ in $`\sigma`$'s class and $`56`$ in the other, so the two classes are not conjugate.

*Proof.*
- **The factorization.** $`\sigma`$ normalizes both factors: $`\kappa\,\mathrm{PSL}_2(7)\,\kappa=\mathrm{PSL}_2(7)`$, and $`\tau\langle g,d\rangle\tau=\langle g,d\rangle`$. For $`a=pf`$,
```math
(\sigma pf)^2=(\sigma p\sigma p)(\sigma f\sigma f).
```
  The first factor lies on the Barnes side and the second on the octonion side. These commute and meet only in $`1`$: a common element would be a scalar $`\pm1`$, and $`-1\notin\langle g,d\rangle`$. So $`\sigma pf`$ is an involution exactly when both factors are $`1`$.
- **The rest is computed.** The certificate finds the 56 and the 7 and checks every twist. It also computes the classes as orbits under generators of $`\mathrm{Aut}(\text{no. }7)`$, and finds the fixed lattices.
- **Why every twist inverts $`g`$, without computation.**
  - $`\langle g\rangle`$ is the only normal subgroup of order 7 of $`\pm\mathrm{PSL}_2(7)\times7{:}3`$, so every twist normalizes it.
  - A twist is antilinear, so it exchanges the two Gauss periods. Hence $`cgc=g^k`$ with $`k`$ a non-residue mod 7.
  - $`c^2=1`$ forces $`k^2\equiv1`$. So $`k=-1`$. □

- **The double twist.**
  - **Where they agree.** Both classes have octonion part a power of $`g`$, so on $`\Lambda_-=\Omega_7(-1)`$ they act alike, as inversions of $`g`$.
  - **Where they differ.** On the Barnes part $`\Lambda_+`$ they cut out real forms of determinant $`392`$ and $`56`$.
  - **Not settled here.** Which class is the $`D_{12}^+`$ row of 41.4's table and which is the $`D_{12}^-`$ row. *(Settled by Theorem 52.1: $`\sigma`$'s class is the $`D_{12}^-`$ row, the other the $`D_{12}^+`$ row.)*

### Part D. The K3 reading

**Corollary 50.4.**
1. **The automorphism and the lattice.** $`\Lambda_-`$ is $`\Omega_7(-1)`$, the lattice moved by a symplectic automorphism $`\varphi`$ of order 7 (50.2). $`g`$ moves it without fixed vectors, as $`\varphi`$ moves $`\Omega_7`$.
   - **Not checked here.** That $`g`$ corresponds to $`\varphi`$ itself, that is, that the isometry can be chosen to carry $`g`$ to $`\varphi^*`$, is expected from the K3–Conway correspondence for elements of $`M_{23}`$ (Kondo; Huybrechts). It is Open 50.6(4). *(Proved in Theorem 51.1, for every K3 surface with a symplectic automorphism of order 7.)*
   - **Where that would lead.** $`\langle g,d\rangle=7{:}3`$ would then correspond to a symplectic $`7{:}3`$, one of the groups on Mukai's list, inside $`\mathrm{PSL}_2(7)`$. *(It does: Corollary 51.3(2).)*
2. **The two structures.** They are the two $`\mathbb Z[\alpha]`$-structures that $`\varphi`$ gives $`\Omega_7`$, through $`\varphi+\varphi^2+\varphi^4`$ or through $`\varphi^3+\varphi^5+\varphi^6`$. They are exchanged by anything that inverts $`\varphi`$.
3. **No symplectic inversion.** No K3 surface has a symplectic automorphism $`\iota`$ of finite order with $`\iota\varphi\iota^{-1}=\varphi^{-1}`$.
   - The group $`\langle\varphi,\iota\rangle`$ would be a finite group of symplectic automorphisms, so by Mukai it embeds in $`M_{23}`$ (Cited).
   - In $`M_{23}`$ no element of order 7 is conjugate to its inverse: the classes $`7A`$ and $`7B`$ are inverse to each other (ATLAS, Cited).
   - So the counterpart of a twist is not symplectic.
4. **The same on the lattice side.** $`\langle g,d,\sigma\rangle=7{:}6`$ fixes only a rank-3 sublattice of $`\Lambda_{\mathbb O}`$. Groups that come from symmetries of K3 surfaces in this way fix rank at least 4 (Gaberdiel–Hohenegger–Volpato; Huybrechts 2016, Cited).

- **Grade.**
  - **Item 1.** Proved for the lattices (50.2); for the action, open (50.6(4)).
  - **Items 2 and 4.** They rest on 50.1–50.3 and the citations. Item 2 reads the structures through $`\varphi`$, so it assumes the correspondence of item 1, which Theorem 51.1 now proves.
  - **Item 3.** Classical, given Mukai and the ATLAS.

**Remark 50.5 (the Klein quartic K3 surface).** Let $`X:\ x^3y+y^3z+z^3x+w^4=0`$, Mukai's example of a K3 surface with a symplectic $`\mathrm{PSL}_2(7)`$.
- **A symplectic $`7{:}3`$.**
  - $`\varphi=\mathop{\mathrm{diag}}\nolimits (\zeta,\zeta^4,\zeta^2,1)`$, with $`\zeta=e^{2\pi i/7}`$, preserves every monomial and has determinant 1. So it is a symplectic automorphism of order 7.
  - The cyclic permutation $`\psi`$ of $`x,y,z`$ is symplectic too, and $`\psi\varphi\psi^{-1}=\varphi^2`$.
- **The antiholomorphic involutions.**
  - The coefficients are real, so complex conjugation $`c`$ is an antiholomorphic involution of $`X`$, and $`c\varphi c=\varphi^{-1}`$. So $`\langle\varphi,\psi,c\rangle`$ has the shape $`7{:}6`$, with its outer half antiholomorphic. That is the shape of $`\langle g,d,\sigma\rangle`$, and $`\sigma`$ is complex conjugation in suitable coordinates (40).
  - With $`e:w\mapsto iw`$, which is non-symplectic of order 4, $`ce`$ is a second antiholomorphic involution that inverts $`\varphi`$ and commutes with $`\psi`$.
- **The parallel.** $`c`$ and $`ce`$ agree on $`x,y,z`$, where $`\varphi`$ acts, and differ on $`w`$, which $`\varphi`$ fixes. Their real forms are $`x^3y+y^3z+z^3x\pm t^4=0`$. This parallels the two twist classes, which agree on $`\Lambda_-`$ and differ on $`\Lambda_+`$.
- **Grade.** Remark. The certificate checks the exponent arithmetic; the parallel is an analogy, not an identification. *(For the holomorphic part, Corollary 51.3(2) makes it one: $`\langle\varphi,\psi\rangle`$ acts on its coinvariant lattice as $`\langle g,d\rangle`$ on $`\Lambda_-`$.)*

**Open 50.6.**
1. Make the parallel precise. Do the two twist classes correspond to two classes of real structures on K3 surfaces with a symplectic $`7{:}3`$? Compare what each fixes.
2. The second half of Open 36.8.
3. *(Closed by Theorem 52.1.)* Match the two twist classes with the $`D_{12}^\pm`$ rows of 41.4.
4. *(Closed by Theorem 51.1.)* Show that the isometry of 50.2 can be chosen to carry $`g`$ to $`\varphi^*`$. One route is to compare $`(\Lambda_-,g)`$, as a $`\mathbb Z[\zeta_7]`$-lattice of rank 3, with Garbagnati–Sarti's description of $`\Omega_7`$ (their 4.7).

### Grade and scope
- **Grades.**
  - 50.1 is a Proposition, exact.
  - 50.2 is a Theorem: an explicit isometry, given Garbagnati–Sarti's matrix (Cited).
  - 50.3 is a Proposition, exact, with $`|\mathrm{Aut}|`$ Cited from Nebe.
  - 50.4 is a Corollary, with Mukai, the ATLAS and the K3–Conway correspondence Cited.
  - 50.5 is a Remark.
  - 50.6 is Open.
- **Checks that can fail.** Two wrong expected values were planted in a copy of the certificate: 57 Barnes-side elements, and determinant 393. Both were reported with the values found, and the run exited 1.
- **New here, as far as we know:**
  - the identification of $`\Lambda_-`$ with $`\Omega_7`$, and through it an octonionic model of $`\Omega_7`$ with its kissing number;
  - the Gauss-period description of structures no. 7 and no. 8 on $`\Lambda_-`$;
  - the explicit list of the twists of no. 7, all inverting the K3-type symmetry.
- **Not new.**
  - $`\Omega_7`$ and its properties (Garbagnati–Sarti, Nikulin).
  - Mukai's theorem and his examples.
  - The K3–Conway correspondence (Kondo, Gaberdiel–Hohenegger–Volpato, Huybrechts).
  - The automorphisms of the octonions and of the Klein quartic.
- **For the framework.** The lattice track now touches K3 geometry at a precise point. Wilson's $`s`$ sees a symplectic automorphism of order 7: its two Hermitian structures are the two Gauss periods of that automorphism, and its twists are the inversions, which a K3 surface can realize only antiholomorphically.

**Floor, 18 October 2026 (lattices).** Open 36.8, first half, is closed by Theorem 50.2. Open 50.6 is added. Opens 29.5, 31.5, 39.11(1), 40.6(2) and 41.5(1)–(3) are unchanged.

---

## 51. Supplement, 24 October 2026: the index shift is the K3 automorphism

Open 50.6(4) asked whether the isometry of Theorem 50.2 can be chosen to carry the octonion index shift $`g`$ to the symplectic automorphism itself. It can. In short:
- **$`g`$ is the K3 automorphism (Theorem 51.1).** Garbagnati and Sarti's symplectic automorphism $`\sigma^*`$ of order 7, rebuilt from their elliptic K3 surface, is carried to $`g`$ by an explicit isometry. By Nikulin's uniqueness theorem the same holds on every K3 surface with a symplectic automorphism of order 7. This closes Open 50.6(4). Items 1 and 2 of Corollary 50.4 now hold without "expected".
- **All the symmetries of $`\Omega_7`$ (Computation 51.2, with PARI).**
  - $`O(\Lambda_-)`$ has order $`14112`$. It is generated by the symmetries of structure no. 7 and the twist $`\sigma`$.
  - Its elements of order 7 fall into four classes. Only the class of $`g`$ acts trivially on the discriminant group, as a K3 automorphism must.
  - The isometries that act trivially there are exactly $`\langle g,d\rangle=7{:}3`$.
- **The symplectic $`7{:}3`$ (Corollary 51.3).** On every K3 surface with a symplectic group $`7{:}3`$, for example the Klein quartic K3 surface, that group acts on its coinvariant lattice as the octonion index maps $`i_t\mapsto i_{at+b}`$, $`a\in\{1,2,4\}`$.
- **A note on the source (51.4).** In Garbagnati and Sarti's list of basis vectors, $`b_{13}`$ must be $`C^{(1)}_6-C^{(2)}_1`$ for their matrix $`M`$ to be the Gram matrix. Theorem 50.2 cites the matrix, so it is unaffected.

Certificate: `scripts/k3_order7.py`, now covering Supplements 50 and 51 (standard library, exact, about 30 seconds). Exploration: `research/nebe72/k3/k3_action.py` (numpy; PARI through `cypari` for 51.2).

### Part A. The automorphism of Garbagnati and Sarti

Their example (GS, §3.1 and §4.6, Cited) is an elliptic K3 surface with three fibres of type $`I_7`$, three of type $`I_1`$, and a section $`t_1`$ of order 7. Write $`s`$ for the zero section, $`t_k=k\,t_1`$, $`F`$ for the fibre class, and $`C^{(j)}_i`$ ($`j=1,2,3`$, $`i\in\mathbb Z/7`$) for the components of the reducible fibres, with $`C^{(j)}_0`$ the one meeting $`s`$.
- **The configuration.** $`t_1`$ meets $`C^{(1)}_1`$, $`C^{(2)}_2`$ and $`C^{(3)}_3`$ (GS 4.6), so $`t_k`$ meets $`C^{(j)}_{kj}`$.
- **The intersection numbers.**
  - The sections are $`(-2)`$-curves meeting $`F`$ once, and they are pairwise disjoint. A torsion section has height $`0=4+2\,t_k\cdot s-\sum_j a_j(7-a_j)/7`$, where $`a_j=kj\bmod7`$ is the component it meets. The sum is $`4`$ for every $`k`$, so $`t_k\cdot s=0`$, and translation makes every pair disjoint.
  - The components of each fibre form a 7-gon of $`(-2)`$-curves and add up to $`F`$.
- **The automorphism.** $`\sigma`$ is translation by $`t_1`$: $`s\mapsto t_1\mapsto\cdots\mapsto t_6\mapsto s`$, $`F\mapsto F`$, and $`C^{(j)}_i\mapsto C^{(j)}_{i+j}`$.

**Proposition 51.0 ($`\sigma^*`$ on $`\Omega_7`$).**
1. **The basis.** The classes
   - $`b_1,\dots,b_6=s-t_1,\ t_1-t_2,\ \dots,\ t_5-t_6`$,
   - $`b_7=F-7C^{(2)}_6`$,
   - $`b_8,\dots,b_{12}=C^{(1)}_i-C^{(1)}_{i+1}`$ for $`i=1,\dots,5`$,
   - $`b_{13}=C^{(1)}_6-C^{(2)}_1`$,
   - $`b_{14},\dots,b_{18}=C^{(2)}_i-C^{(2)}_{i+1}`$ for $`i=1,\dots,5`$

   are orthogonal to $`F`$ and to $`s+t_1+\cdots+t_6`$, which span the invariant part, and their Gram matrix is $`M_{GS}`$. So they are Garbagnati and Sarti's basis of $`\Omega_7`$.
2. **The action.** In this basis $`\sigma^*`$ has an integral matrix. It is an isometry of order 7 with $`1+\sigma^*+\cdots+\sigma^{*6}=0`$ and trace $`-3`$, and it acts trivially on $`\Omega_7^\#/\Omega_7`$.

*Proof.* Exact computation from the intersection numbers (certificate). □

- **Cross-check (exploration).** Garbagnati and Sarti also describe $`\Omega_7`$ as a $`\mathbb Z[\omega]`$-lattice of rank 3 on which $`\sigma^*`$ is multiplication by $`\omega=e^{2\pi i/7}`$ (their Theorem 4.5). On the 18 classes that description names, it gives the same Gram matrix as the intersection numbers, and the same action.

**Note 51.4 (the printed basis).** Garbagnati and Sarti print $`b_{13}=C^{(1)}_1-C^{(2)}_1`$, and $`b_i=C^{(2)}_{i-13}-C^{(2)}_{i-8}`$ for $`14\le i\le18`$.
- With the first, seven entries of row 13 differ from their matrix $`M`$.
- With $`b_{13}=C^{(1)}_6-C^{(2)}_1`$, and $`b_i=C^{(2)}_{i-13}-C^{(2)}_{i-12}`$ as in their order-5 case, the Gram matrix is $`M`$ exactly.
- Theorem 50.2 uses only $`M`$ (Cited, as printed), so it is unaffected.

### Part B. The isometry

**Theorem 51.1.**
1. There is an isometry $`\iota':\Lambda_-\to\Omega_7(-1)`$ with $`\iota'\circ g=\sigma^*\circ\iota'`$.
2. Let $`X`$ be any K3 surface and $`\varphi`$ a symplectic automorphism of $`X`$ of order 7. Then there is an isometry from the coinvariant lattice $`H^2(X,\mathbb Z)_\varphi`$ onto $`\Lambda_-(-1)`$ carrying $`\varphi^*`$ to $`g`$.

*Proof.*
- **The basis.** Let $`\iota`$ be the isometry of 50.2, which sends the vector $`W_i`$ of the certificate to $`b_i`$. In the basis $`W`$ the Gram matrix of $`\Lambda_-`$ is $`Q=-M_{GS}`$. Through $`\iota`$, $`\sigma^*`$ becomes an isometry $`h`$ of $`\Lambda_-`$ with the matrix of 51.0.
- **The matrix.** The certificate gives an integer matrix $`X_{51}`$ with $`X_{51}QX_{51}^{t}=Q`$ and $`g\,X_{51}=X_{51}\,\sigma^*`$ as matrices (rows are images). So $`X_{51}`$ is an isometry of $`\Lambda_-`$ with $`X_{51}\circ g=h\circ X_{51}`$, and $`\iota'=\iota\circ X_{51}`$ proves item 1.
- **Every K3 surface.** By Nikulin's theorem (Nikulin 1979, Thm. 4.7; GS Theorem 4.1, Cited), there is an isometry $`H^2(X,\mathbb Z)\to H^2(X_{GS},\mathbb Z)`$ carrying $`\varphi^*`$ to $`\sigma^*`$. It maps coinvariant lattice onto coinvariant lattice, which gives item 2 with item 1. □

- **How $`X_{51}`$ was found** (exploration).
  - The search is the same kind as in 50.2. $`g`$ makes $`\Lambda_-`$ a free $`\mathbb Z[\zeta_7]`$-module of rank 3.
  - Three minimal vectors $`v_1,v_2,v_3`$ are chosen whose $`g`$-orbits give a basis. An isometry carrying $`g`$ to $`h`$ is fixed by the images $`w_i`$ of the $`v_i`$. These must be minimal vectors with $`\langle h^kw_i,w_j\rangle=\langle g^kv_i,v_j\rangle`$ for all $`i,j,k`$.
  - The first candidate succeeded.
  - Run to exhaustion with $`h`$ replaced by $`g`$, the same search counts the centralizer of $`g`$ in $`O(\Lambda_-)`$: $`2352`$ elements, the order of $`\pm\mathrm{PSL}_2(7)\times\langle g\rangle`$.
- **For Supplement 50.**
  - Item 1 of Corollary 50.4 is proved.
  - Item 2 holds without assumption. The two Hermitian structures on $`\Lambda_-`$ are the two structures $`\mathbb Z[\alpha]\to\mathrm{End}(\Omega_7)`$ through $`\varphi+\varphi^2+\varphi^4`$ and through $`\varphi^3+\varphi^5+\varphi^6`$. Which is which depends on the choice of $`\varphi`$ or $`\varphi^{-1}`$, and the twist $`\sigma`$ exchanges them.

### Part C. The symmetries of $`\Omega_7`$

**Computation 51.2 (with PARI).**
1. **The group.** $`|O(\Lambda_-)|=14112=2^5\cdot3^2\cdot7^2`$, by PARI's `qfauto` (Plesken–Souvignier). The group generated by $`\pm\mathrm{PSL}_2(7)`$ (the Barnes side), $`g`$, $`d`$ and the twist $`\sigma`$, restricted to $`\Lambda_-`$, has 14112 elements, so it is all of $`O(\Lambda_-)`$. In other words, every isometry of $`\Omega_7`$ comes from Wilson's lattice, as a symmetry of structure no. 7 or as one of its twists.
2. **Elements of order 7.** There are 342, in four classes:

   | Size | Trace on $`\Lambda_-`$ | Trivial on the discriminant group | Contains |
   |--:|--:|:-:|---|
   | 48 | $`-3`$ | no | the Barnes-side elements of order 7 |
   | 144 | $`4`$ | no | |
   | 144 | $`-3`$ | no | |
   | 6 | $`-3`$ | **yes** | $`g`$ and its powers; $`\sigma^*`$ |

3. **The discriminant kernel.** Exactly 21 isometries of $`\Lambda_-`$ act trivially on $`\Lambda_-^\#/\Lambda_-\cong(\mathbb Z/7)^3`$: the group $`\langle g,d\rangle\cong7{:}3`$, the octonion index maps $`i_t\mapsto i_{at+b}`$ with $`a\in\{1,2,4\}`$.

- **Checks.**
  - The closure of PARI's three generators has 14112 elements.
  - The independent search of Part B gives $`|C(g)|=2352=14112/6`$, which matches the class of size 6.
  - The certificate checks the parts that need no group computation. $`g`$ and $`d`$ act trivially on the discriminant group, and $`d`$ has trace 0 on $`\Lambda_-`$. The twist $`\sigma`$, $`-1`$ and a Barnes-side element of order 7 do not act trivially; that element has trace $`-3`$, so it also fixes no vector of $`\Lambda_-`$.
- **Grade.** Computation (PARI); the group computation is not in the standard-library certificate.

**Corollary 51.3.**
1. **Every identification.** Let $`\varphi`$ be a symplectic automorphism of order 7 of a K3 surface $`X`$. Every isometry $`H^2(X,\mathbb Z)_\varphi\to\Lambda_-(-1)`$ carries $`\varphi^*`$ to a power $`g^k`$, $`k\ne0`$.
2. **The symplectic $`7{:}3`$.** Let $`G\cong7{:}3`$ be a group of symplectic automorphisms of a K3 surface $`X`$. Such groups exist: $`\langle\varphi,\psi\rangle`$ on the Klein quartic K3 surface (50.5; Mukai, Cited). Then $`H^2(X,\mathbb Z)_G=H^2(X,\mathbb Z)_\varphi`$ for each element $`\varphi\in G`$ of order 7. Every isometry of it onto $`\Lambda_-(-1)`$ carries $`G`$ onto $`\langle g,d\rangle`$.

*Proof.*
- **The discriminant action.** A symplectic group acts trivially on the invariant lattice, and $`H^2(X,\mathbb Z)`$ is unimodular. So it acts trivially on the discriminant group of the coinvariant lattice (Nikulin, Cited).
- **Item 1.** Transported to $`\Lambda_-`$, $`\varphi^*`$ lies in the kernel of 51.2(3) and has order 7.
- **The rank, for item 2.**
  - A symplectic automorphism of order 7 has 3 fixed points, and one of order 3 has 6 (Nikulin, Cited). By the Lefschetz formula, their traces on $`H^*(X,\mathbb Q)`$, which has rank 24, are 3 and 6.
  - $`7{:}3`$ has 6 elements of order 7 and 14 of order 3. So $`\dim H^*(X,\mathbb Q)^G=(24+6\cdot3+14\cdot6)/21=6`$.
  - Hence $`H^2(X,\mathbb Z)^G`$ has rank 4, and $`H^2(X,\mathbb Z)_G`$ has rank 18.
- **Item 2.**
  - $`H^2(X,\mathbb Z)_G`$ contains $`H^2(X,\mathbb Z)_\varphi`$. Both are primitive of rank 18, so they are equal.
  - $`G`$ acts faithfully on $`H^2(X,\mathbb Z)`$ (Cited) and trivially on its invariant part. So it acts faithfully on the coinvariant lattice, and trivially on its discriminant group.
  - Transported to $`\Lambda_-`$, $`G`$ is a subgroup of order 21 of the kernel of 51.2(3), which has order 21. □

- **Reading.**
  - On the Klein quartic K3 surface, the symplectic $`7{:}3=\langle\varphi,\psi\rangle`$ acts on its coinvariant lattice exactly as the octonion index maps act on $`\Lambda_-`$.
  - So the holomorphic half of Remark 50.5 becomes an identification. The antiholomorphic half (Open 50.6(1)) remains open.
  - Every other isometry of $`\Omega_7`$ acts nontrivially on the discriminant group, so none extends to $`H^2(X,\mathbb Z)`$ by the identity on the invariant lattice. Examples are the Barnes-side $`\mathrm{PSL}_2(7)`$, $`-1`$ and the twists.
- **Grade.** Corollary of 51.2 (PARI), with Nikulin and Mukai (Cited).

### Part D. Review, 28 October 2026

**Review 51.5.** D. F. supplied a review of Supplements 50 and 51 by another AI system. It made one concrete claim and one general point.

- **The claim: the common fixed lattice in 50.3.** The review read the certificate's line `int_kernel([a + b for a, b in zip(sub(c, I24), sub(G, I24))])` as $`\ker(c+g-2)`$, the kernel of an entrywise sum, rather than $`\ker(c-1)\cap\ker(g-1)`$. It called this the most urgent defect.
  - **Not a defect.** The rows are Python lists, and `+` on lists concatenates them. So the matrix is $`24\times48`$, namely $`[\,c-1\mid g-1\,]`$, and $`x[\,c-1\mid g-1\,]=0`$ says $`xc=x`$ and $`xg=x`$. The kernel is the intersection, as the text states.
  - **The other reading gives the same lattice anyway.** $`c`$ and $`g`$ are isometries of a positive definite lattice. If $`xc+xg=2x`$, then $`|xc+xg|=2|x|=|xc|+|xg|`$. Equality in the triangle inequality forces $`xc=xg=x`$, so $`\ker(c+g-2)`$ is the intersection too.
  - **Checked.** Rerun both ways, the rank is 3 and the determinants are 392 and 56 for each class.
  - **What changed.** The line could be misread, so the certificate now names it: a function `common_fixed` builds $`[\,c-1\mid g-1\,]`$ and asserts 48 columns. A new check computes the lattice a second way, as the part of $`\Lambda_+=\Lambda_{\mathbb O}^g`$ fixed by $`c`$, and finds the same lattice: same rank and determinant, and each vector fixed by both. A copy with that route deliberately computed wrong fails, as it should.
- **The general point: exact arithmetic is not faithfulness.** This is right. Exact arithmetic certifies a computation on the matrices it is given. It does not show that a cited matrix was copied correctly, or that the code represents the intended object. The record's position on each input:
  - **$`M_{GS}`$.** 51.0 rebuilds it entry by entry from Garbagnati and Sarti's surface, which checks the transcription. That check is how the misprint of Note 51.4 was found; it is in their list of basis vectors, not in their matrix.
  - **$`\Lambda_-`$ and the identification of 50.2.** They rest on explicit vectors that the certificate checks lie in $`\Lambda_{\mathbb O}`$, with the Gram matrix checked against $`M_{GS}`$.
  - **The K3 automorphism.** It is rebuilt from the surface and checked against Garbagnati and Sarti's Hermitian model (51.0).
  - **Conventions.** The certificate uses rows as images throughout. The PARI check of 51.2 works with columns, and confirms $`X_{51}gX_{51}^{-1}=\sigma^*`$ in that convention.
  - **Still cited, not verified:** Nebe's group orders (though 50.3 regenerates $`|\mathrm{Aut}(\text{no. }7)|=7056`$), the ATLAS, Mukai, and Nikulin.
- **Agreed:** Theorem 51.1, the explicit intertwining isometry, is the main result of 51.
- **Second round, the same day.** The reviewer withdrew the claim about 50.3 and made two further points.
  - **Both routes use the same integer-kernel routine.** That is true, so the lattice is now also identified with no kernel routine at all.
    - The twist inverts $`g`$, so $`\langle c,g\rangle`$ is dihedral of order 14.
    - The traces of $`g^k`$ are 24 and then six times 3. Each $`cg^k`$ is a twist, of frame shape $`2^{12}`$, so its trace is 0.
    - So the common fixed space has dimension $`(24+6\cdot3+7\cdot0)/14=3`$.
    - The three basis vectors are fixed by $`c`$ and $`g`$, and the gcd of their $`3\times3`$ minors is 1, so they span a primitive sublattice. Hence they span all of $`\Lambda_{\mathbb O}^c\cap\Lambda_{\mathbb O}^g`$.
  - **Silent truncation.** The certificate built its integer Gram matrix as `int(dot(a, b) / 2)`, and `int` truncates a fraction instead of rejecting it.
    - Now the exact values come first, and their integrality is a check.
    - **The same pattern elsewhere.** Silent floor division appeared in four more certificates (`s_twist.py`, `s_to_monster.py`, `co1_maximal.py`, `octoleech_symmetry.py`), in products of doubled $`8\times8`$ matrices, and in the labels of `lab_certify.py`. There an odd entry now raises an error.
    - The model-lattice generators of `twist_codes.py` and `twisted_structures.py` are checked to be integral before conversion.
    - **Tested.** A copy with one basis entry changed by $`\tfrac18`$ fails the new check, and an odd product raises the error.
  - **No result changed.** The certificate for 50 and 51 now has 42 checks. The whole workflow was rerun locally at that commit, under Python 3.11: all 37 steps pass, in 30 minutes.
- **Grade.** Review; the record's statements are unchanged.

### Grade and scope
- **Grades.**
  - 51.0 is a Proposition, exact, given the configuration of Garbagnati and Sarti's surface (Cited).
  - 51.1 is a Theorem: an explicit isometry (certificate), with Nikulin's uniqueness theorem (Cited) for item 2.
  - 51.2 is a Computation (PARI), cross-checked as stated. The parts in the certificate are exact.
  - 51.3 is a Corollary of 51.2, with Nikulin and Mukai (Cited).
  - 51.4 is a note on the source.
  - Review 51.5 is a review. It changes no statement. It adds two more computations of the common fixed lattice of 50.3, and integrality checks in eight certificates.
- **Checks that can fail.** Two wrong values were planted in a copy of the certificate: trace $`-4`$ for $`\sigma^*`$, and one changed entry of $`X_{51}`$. Both were reported with the values found, and the run exited 1 A third copy, with the second route of 51.5 computed from $`g`$ instead of $`c`$, also failed.
- **New here, as far as we know:**
  - the explicit isometry carrying the octonion index shift to the K3 automorphism;
  - $`|O(\Omega_7)|=14112`$, and its generation by the symmetries of structure no. 7 and the twist;
  - the identification of the discriminant kernel with the octonion $`7{:}3`$.
- **Not checked against the literature.** Hashimoto (*Nagoya Math. J.* 206, 2012) classifies the symplectic actions of finite groups on the K3 lattice. We have not checked whether 51.2 or 51.3 is stated there. *(Checked in Review 56.11: his tables imply $`O_0(\Omega_7)=7{:}3`$ and $`|O(\Omega_7)|=21\cdot672=14112`$, neither printed as such; 51.3(2) is implied by his Corollary 4.3.)*
- **Not new.**
  - Nikulin's uniqueness theorem and his fixed-point counts.
  - Mukai's theorem and the Klein quartic example.
  - Garbagnati and Sarti's surface and lattice.
  - The expectation from the K3–Conway correspondence (Kondo, Huybrechts) that $`g`$ is a K3 symmetry.
- **For the framework.** The octonion side now matches the K3 side exactly, for the holomorphic symmetries.
  - The index shift $`g`$ is the K3 automorphism.
  - The index maps $`\langle g,d\rangle`$ are the symplectic $`7{:}3`$.
  - The rest of $`O(\Omega_7)`$, which these generate together with the Barnes-side $`\mathrm{PSL}_2(7)`$ and the twists, cannot be realized this way.

**Floor, 24 October 2026 (lattices).** Open 50.6(4) is closed by Theorem 51.1. Open 50.6(1)–(3), the second half of Open 36.8, and Opens 29.5, 31.5, 39.11(1), 40.6(2) and 41.5(1)–(3) are unchanged.

---

## 52. Supplement, 28 October 2026: the two twist classes of no. 7 are the two glues

Open 50.6(3) asked which of the two classes of twists of structure no. 7 (Proposition 50.3) is the $`(D_{12}^+,C)`$ row of Theorem 41.4 and which is the $`(D_{12}^-,C)`$ row. In short:
- **$`\sigma`$'s class is the $`D_{12}^-`$ row; the other class is the $`D_{12}^+`$ row (Theorem 52.1).** Both classes have the same code, the code $`C_{39}`$ of 41.4, with minimum distance 4. They differ only in the glue of $`D_{12}^\pm`$ relative to that code.
- **Explicit isometries.** For each class, the certificate builds an isometry from $`\Lambda_{\mathbb O}`$, with the structure $`L_s`$ and the twist, onto the model lattice $`\Lambda(D_{12}^\mp,C_{39})`$ of `scripts/twisted_structures.py`. It carries $`L_s`$ to $`\alpha`$ and the twist to complex conjugation. Aimed at the model with the other glue, the same map fails.
- **What tells the classes apart (Proposition 52.2).** Two invariants do, with proofs: the parity of the glue relative to the code, and $`\det(\Lambda^c\cap\Lambda^g)`$, which is 392 or 56. Two do not: the code itself, and the numbers of short vectors in the fixed and anti-fixed lattices.
- **With 40.3.** The twist $`\sigma`$ is the $`D_{12}^-`$ row for both structures it twists, no. 8 and no. 7.

Certificate: `scripts/k3_order7.py`, now covering Supplements 50–52 (standard library, exact, 44 checks, about 40 seconds). Exploration: `research/nebe72/k3/twist_rows.py`.

### Part A. The code and the glue of each class

Theorem 40.1 is applied with $`\alpha=L_s`$ (structure no. 7) and a twist $`c`$. Its ingredients are the fixed lattice $`F=\Lambda_{\mathbb O}^c`$; $`E=(F,\tfrac12b)\cong D_{12}^+`$ by 40.1(5); $`w=1+2\alpha`$; and the code $`C=\{u\bmod7F:\ u\in F,\ w^{-1}u\in\Lambda_{\mathbb O}\}`$. For one representative of each class ($`\sigma`$, and the first twist $`\sigma pf`$ of the other class in the certificate's order), the steps are:
1. **The frame.**
   - The 264 vectors of $`F`$ with $`b`$-norm 4 are $`\sqrt2`$ times the roots $`\pm e_i\pm e_j`$ of $`D_{12}`$.
   - The sums of two orthogonal roots whose products with every root lie in $`\{0,\pm4\}`$ are the 24 vectors $`\pm2e_i`$.
   - The exploration finds them. The certificate is given 12 of them, $`a_1,\dots,a_{12}`$, and checks that they are fixed by $`c`$ and satisfy $`b(a_i,a_j)=8\delta_{ij}`$.
2. **The coordinates.** Put $`x_i(v)=b(v,a_i)/4`$. The signs are chosen so that the glue is $`(\tfrac12)^{12}`$. The certificate checks that $`x`$ maps $`F`$ onto $`D_{12}^+`$, isometrically for $`\tfrac12b`$:
   - each basis vector goes to a vector with all coordinates in $`\mathbb Z`$, or all in $`\mathbb Z+\tfrac12`$, with even sum;
   - inner products are preserved;
   - $`\det(F,\tfrac12b)=1`$, so the image is all of $`D_{12}^+`$.
3. **The code.** $`C=\{x(u)\bmod7:\ u\in F,\ uw\equiv0\bmod7\Lambda_{\mathbb O}\}`$, read with $`\tfrac12\mapsto4`$ as in 41.2. It is self-dual of dimension 6.
4. **The match.** A signed permutation carries $`C`$ onto $`C_{39}`$. For $`\sigma`$'s class it has an odd number of sign changes; for the other class, an even number.

**Theorem 52.1.** Up to isometry of pairs (40.1(4)):
1. $`(\Lambda_{\mathbb O},L_s,\sigma)\cong(\Lambda(D_{12}^-,C_{39}),\alpha,\text{complex conjugation})`$. So $`\sigma`$'s class is the $`D_{12}^-`$ row of 41.4.
2. For a twist $`c`$ of the other class, $`(\Lambda_{\mathbb O},L_s,c)\cong(\Lambda(D_{12}^+,C_{39}),\alpha,\text{complex conjugation})`$.

*Proof.*
- **The pair.** In the coordinates of step 2, $`E=D_{12}^+`$ and $`(E,C)`$ is the pair of Theorem 40.1.
- **The permutation.** Applying the signed permutation $`\pi`$ of step 4 to the coordinates carries $`C`$ onto $`C_{39}`$, and carries $`D_{12}^+`$ onto $`D_{12}^{\pm}`$ with the sign of $`\pi`$'s parity. Changing the sign of one coordinate exchanges the two glues, since $`(\tfrac12)^{12}-((\tfrac12)^{11},-\tfrac12)=e_{12}\notin D_{12}`$. An even number of sign changes preserves both. By 40.1(4) the pairs are isometric.
- **The explicit map.** Write $`v=f+\alpha g`$ with $`f,g\in F\otimes\mathbb Q`$. Since $`c(f+\alpha g)=f+\bar\alpha g`$, we get $`g=w^{-1}(v-cv)`$ and $`f=v-\alpha g`$. Put $`\Phi(v)=(\pi x(f),\pi x(g))`$ in the coordinates of `twisted_structures.py`.
- **What the certificate checks for $`\Phi`$.** $`\Phi(\Lambda_{\mathbb O})=\Lambda(D_{12}^\pm,C_{39})`$: the coefficients over a Hermite-normal-form basis of the model are integral, with determinant $`\pm1`$. $`\Phi`$ is an isometry. $`\Phi\circ L_s=\alpha\circ\Phi`$, and $`\Phi\circ c`$ is complex conjugation after $`\Phi`$. □

- **Checks that can fail.**
  - Aimed at the model with the other glue, $`\Phi`$ is not onto, for both classes.
  - With one sign of $`\sigma`$'s permutation flipped, the code no longer matches.
  - In each case the run exited 1.

### Part B. What tells them apart

**Proposition 52.2.**
1. **The glue relative to the code.** Take a twisted structure whose code is equivalent to $`C_{39}`$, and work in a frame where $`E=D_{12}^+`$. The parity of a signed permutation carrying $`C`$ onto $`C_{39}`$ is an invariant of the pair under isometry. It is odd for $`\sigma`$'s class and even for the other.
2. **The determinant.** $`D(c)=\det(\Lambda_{\mathbb O}^c\cap\Lambda_{\mathbb O}^g)`$ is constant on each class of twists of no. 7. It is 392 for $`\sigma`$'s class and 56 for the other.
3. **What does not tell them apart.**
   - Both classes have the code $`C_{39}`$.
   - Their fixed lattices and $`(-1)`$-eigenlattices have the same numbers of vectors of norm 4, 6 and 8 in both classes: 264, 2048 and 7944 (exploration).

*Proof.*
- **1.**
  - An isometry of pairs restricts to an isometry $`E\to E'`$ carrying $`C`$ onto $`C'`$ (40.1(4)).
  - The frame of $`D_{12}`$ is determined by its roots. So two frames in which $`E=D_{12}^+`$ differ by an automorphism of $`D_{12}^+`$: a permutation with an even number of sign changes, because an odd number exchanges the glues.
  - Two signed permutations carrying $`C`$ onto $`C_{39}`$ differ by an automorphism of $`C_{39}`$. By 41.4, certified in `twisted_structures.py`, every automorphism of $`C_{39}`$ has an even number of sign changes.
  - So the parity depends on none of the choices.
- **2.**
  - An isometry of pairs between two twists of no. 7 is an element $`a\in\mathrm{Aut}(\text{no. }7)`$ with $`c'=aca^{-1}`$. Then $`\Lambda^{c'}=a\Lambda^c`$.
  - $`\langle g\rangle`$ is normal in $`\mathrm{Aut}(\text{no. }7)`$, so $`a\Lambda^g=\Lambda^{aga^{-1}}=\Lambda^g`$. Hence $`\Lambda^{c'}\cap\Lambda^g=a(\Lambda^c\cap\Lambda^g)`$, with the same determinant.
  - $`\langle g\rangle`$ is also the only normal subgroup of order 7 of $`\mathrm{Aut}(\text{no. }7)=\pm\mathrm{PSL}_2(7)\times7{:}3`$. A normal subgroup of order 7 maps to a normal subgroup of $`\pm\mathrm{PSL}_2(7)`$ of order 1 or 7. There is none of order 7, because $`\mathrm{PSL}_2(7)`$ is simple and $`\pm1`$ has order 2. So the subgroup lies in $`7{:}3`$, whose only subgroup of order 7 is $`\langle g\rangle`$. So $`D`$ does not depend on how $`g`$ is chosen.
  - The values are certified three ways in 50.3 and Review 51.5. □

- **Reading.** The two classes share their code, and their fixed and anti-fixed lattices have the same short-vector counts. They differ in one sign of the glue, and in how the twist meets the order-7 symmetry: its fixed lattice cuts $`\Lambda_+`$ in determinant 392 or 56.

### Grade and scope
- **Grades.**
  - 52.1 is a Theorem: explicit isometries (certificate), given Theorem 40.1 and the model lattices of 41.
  - 52.2 is a Proposition. Items 1 and 2 are proved, with 41.4's certified fact about $`\mathrm{Aut}(C_{39})`$ and Nebe's $`|\mathrm{Aut}(\text{no. }7)|`$ (Cited, regenerated in 50.3). Item 3 is exploration.
- **New here, as far as we know:** which twist class is which glue, with explicit isometries.
- **Not new.** The classification of 41 rests on Harada and Östergård's codes and Nebe's table.
- **For the framework.** The twist $`\sigma`$ of Supplement 38, built from $`\tau`$ (reflect in $`s`$, then reverse the indices), is the $`D_{12}^-`$ row both for no. 8 (40.3) and for no. 7 (52.1).

**Floor, 28 October 2026 (lattices).** Open 50.6(3) is closed by Theorem 52.1. Open 50.6(1), the second half of Open 36.8, and Opens 29.5, 31.5, 39.11(1), 40.6(2) and 41.5(1)–(3) are unchanged.

---

## 53. Supplement, 8 November 2026: Adinkra codes, the lattices they build, and what 1152 does and does not do

The Adinkra programme of S. J. Gates and collaborators (one-dimensional supersymmetry) classifies its graph topologies by doubly-even binary codes $`C`$ of length $`N`$: the graph is the Cayley graph of $`\mathbb F_2^N/C`$ with the $`N`$ unit vectors as generators (Doran–Faux–Gates–Hübsch–Iga–Landweber, arXiv 0806.0051, §2.2). The same codes build lattices by Construction A. This supplement computes what that dictionary gives and tests the 1152 and 675 coincidences that came up with it. In short:
- **Classification facts (Computational Results 53.1–53.3).** A doubly-even code of dimension $`\kappa(N)`$ exists for every $`N\le 24`$ ($`\kappa=0`$ for $`N<4`$; $`\lfloor (N-4)^2/4\rfloor+1`$ for $`4\le N\le 7`$; $`\kappa(N-8)+4`$ beyond), matching Eq. (13) of the paper; maximal codes are self-dual only when $`8\mid N`$. Doubly-even self-dual codes: one class at $`N=8`$ (Hamming; 30 labelled codes), two at $`N=16`$ ($`e_8\oplus e_8`$ and $`d_{16}^+`$; 9 845 550 labelled codes, exhausted by the two classes by the mass formula), nine at $`N=24`$ (cited, Pless–Sloane; the explicit Golay, $`e_8^3`$ and $`d_{24}^+`$ codes are built). The root count of Construction A is $`2n+16A_4`$; at $`N=24`$ it gives $`24h`$ for nine of the 24 Niemeier lattices.
- **$`N=16`$: cospectral and not isomorphic (Computational Result 53.4).** The two Adinkra graphs for $`e_8\oplus e_8`$ and $`d_{16}^+`$ have 256 vertices, 16-regular, and the same spectrum $`\{16-2\,\mathrm{wt}(c)\}`$ (all 256 characters checked as exact eigenvectors); they are not isomorphic (distance layers $`1,16,78,112,49`$ versus $`1,16,57,112,70`$). The $`E_8\oplus E_8`$ and $`D_{16}^+`$ lattices that the codes build are the two even unimodular lattices of rank 16, which is the shared classification. It is a structural dictionary, not a physical bridge: 16 supercharges and lattice rank 16 arise for different reasons (see Refuted).
- **$`N=4`$ is the framework's $`D_4`$ (Computational Result 53.5).** Construction A of $`\{0000,1111\}`$ is the Hurwitz order doubled, 24 roots, $`|\mathrm{Aut}|=1152=|W(F_4)|`$ with the element census of Logged 1.8. The 4-cube lattice (code $`\{0\}`$) has stabiliser $`W(B_4)`$ of order 384, so $`D_4`$ has exactly 3 frames. The framework's $`W`$, right multiplication by $`q_H=(1+i+j+k)/2`$, has order 6, $`W^3=-1`$, and permutes the 3 frames cyclically (it lies outside $`W(B_4)`$, its cube inside).
- **$`N=8`$ (Computational Result 53.7).** $`E_8`$ has 2025 frames (sets of 8 mutually orthogonal root pairs), $`2025=3^4 5^2=45^2=135\cdot15`$; $`W(E_8)`$ is transitive on them with stabiliser $`2^8\cdot1344`$.
- **The 1152 on both sides is arithmetic, not a group link (Logged 53.8; Correction 20.2 stands).** $`\varphi(5040)=1152=|W(F_4)|=|\mathrm{Aut}(K_{4,4})|`$, but $`W(F_4)\not\cong\mathrm{Aut}(K_{4,4})`$ (centres 2 and 1). The match is explained by 3-smoothness: $`p-1`$ is 3-smooth for $`p=2,3,5,7`$, and $`\varphi(m!)`$ is 3-smooth exactly for $`m\le 9`$ (5 enters $`10!`$ squared and brings a factor 5). $`\varphi(m!)`$ equals an irreducible Weyl order only at $`m=3,4,6,7`$ ($`A_1,B_2,D_4,F_4`$). $`9216=8\cdot1152`$ is $`|F_4+3A_1|`$, one of 13 reducible matches; 53 of the 101 numbers $`2^a3^b\le10^5`$ are Weyl orders of rank $`\le8`$, so this is a weak coincidence.
- **The dual-module twist (Proposition 53.6, Observation 53.6.1).** $`W(D_4)=E\rtimes S_4`$ ($`E`$ = even-weight vectors of $`\mathbb F_2^4`$) and the colour-permuting Adinkra group $`Q\rtimes S_4`$ ($`Q=\mathbb F_2^4/\langle1111\rangle`$, the dual module) have the same order census $`\{1\!:\!1,2\!:\!43,3\!:\!32,4\!:\!84,6\!:\!32\}`$ but not the same centre (2 versus 1) or class structure (13 versus 14 classes). Proposition: for faithful $`V\rtimes S_4`$ with $`Z(S_4)=1`$, the centre is $`V^{S_4}`$; $`E^{S_4}=\{0,1111\}`$, $`Q^{S_4}=0`$. Observation: $`Q\rtimes S_4`$ and the stabiliser in $`\mathrm{Aut}(\text{Hamming})`$ of one complementary pair of weight-4 words (order $`1344/7=192`$) agree in census, centre and class sizes; isomorphism is not proved. The dual twist does not explain the order-1152 groups.
- **The octavian replication and its control (Computational Result 53.8–53.9).** For the 56 units of real part $`\tfrac12`$ of an octavian ring (7 of the 30 labelled Hamming codes close under the octonion product), right multiplication $`R_q`$ has order 6 and every one of them has frame orbits $`\{3:675\}`$. That is generic: three of the four order-3 classes of $`W(E_8)`$ (traces 5, $`-1`$, $`-4`$; products of 1, 3, 4 reflections-pairs in orthogonal $`A_2`$'s) fix no frame and give $`\{3:675\}`$ with $`675=2025/3`$. The fourth, $`2A_2`$ (trace 2), fixes exactly 27 frames. Anatomy: the fixed roots are two $`A_2`$ (6+6, no orthogonal pair inside an $`A_2`$); each fixed frame has exactly 2 pairs in the fixed lattice, forced by $`a+3b=8`$, $`a\le 2`$; $`27=9`$ anchors (a pair from each $`A_2`$, $`3\times3`$) $`\times\,3`$ completions each (computed, not derived).

Certificate: `scripts/adinkra_codes.py` (standard library, exact, 81 checks, about 10 seconds). Checks that can fail are included (a code with a weight-2 word; an octonion table with one sign flipped).

### Addendum, 12–13 November 2026: results from the week of 8 November, now certified

These were chat-only until now. Each is a Computational Result with a check in the certificate (sections 53.11–53.15) unless marked Logged.

- **$`Q\rtimes S_4\cong`$ the Hamming stabiliser (Proposition 53.11; closes Open 3).** The colour-permuting Adinkra group $`Q\rtimes S_4`$ (order 192, centre 1) is isomorphic to the stabiliser, in $`\mathrm{Aut}(\mathrm{Hamming})=2^3{:}\mathrm{GL}(3,2)`$, of a complementary pair of weight-4 words (order 192). The certificate maps two generators of orders 4 and 4 into the stabiliser, extends the map over the whole Cayley graph, and verifies bijectivity and the homomorphism law on all $`192\times192`$ products. The twist of 53.6 is therefore a statement about $`W(D_4)`$ versus this group, not about the Adinkra group versus the code side. For a faithful $`V\rtimes S_4`$ the centre is $`V^{S_4}`$ because $`Z(S_4)=1`$, which is why the centres are 2 and 1.
- **$`\langle R_q\rangle=W(E_8)^+`$ (Computational Result 53.12; closes Open 2).** The 240 right multiplications $`R_q`$ by the octavian units permute the 240 roots, each has determinant $`+1`$ (computed exactly), and a randomised Schreier–Sims run reaches order $`348{,}364{,}800=|W(E_8)|/2`$. That number is the proved upper bound (det $`+1`$, index exactly 2 since $`W(E_8)`$ contains reflections), so the group is the whole rotation subgroup. The run gives a lower bound by construction, and the upper bound closes it.
- **The 3 completions are derived (Computational Result 53.13; closes Open 1).** For each of the 9 $`2A_2`$ anchors ($`27=9\cdot3`$) the roots orthogonal to the anchor form $`D_6`$ (30 root pairs, 15 frames through the anchor); the order-3 element $`u`$ moves the 30 pairs in ten 3-cycles and acts on the 6 axes as $`(123)(456)`$. A frame is $`u`$-invariant exactly when its matching of the two triples commutes with the 3-cycle, and there are 3 such bijections. So the 3 is the number of bijections between two 3-cycles commuting with the cycle, and the 27 is $`9\times3`$ by counting. It is not an octonion fact (see Refuted).
- **An order-7 element of $`\mathrm{Aut}(\mathrm{Hamming})`$ (Computational Result 53.13).** It acts as $`1+7`$ on the 8 coordinates, as two 7-cycles on the 14 weight-4 words, with 2 fixed points and 34 seven-cycles on the 240 roots, and fixes exactly 2 of the 2025 frames ($`2025\equiv2\bmod7`$).
- **$`\chi(T^4/W(F_4))=1`$ (Computational Result 53.14).** Four reflections generate a group of order 1152 that permutes the 24 Hurwitz units, so it acts on $`\mathbb R^4/\text{Hurwitz order}`$. By $`\chi=\tfrac1{|W|}\sum_g|\det(1-g)|`$ (fixed sets of positive dimension contribute 0) the sum is 1152 and $`\chi=1`$: the quotient is the 4-simplex alcove, with 5 corners (the nodes of affine $`F_4`$), not a sphere. This refutes the idea that the quotient costs "$`+2`$" in the Euler characteristic or that 12 or 14 is forced by it.
- **The 71×71 grid (Computational Result 53.15).** $`71^2=7!+1`$. Numbered from 0, exactly 1152 squares are coprime to 5040 (1153 numbered from 1, where the lane set is not transpose-symmetric). The 0-based lane set is invariant under transpose, half-turn and anti-diagonal reflection, and not under quarter-turn or the two axis flips. Multiplication by 71 mod 5040 sends square $`71r+c`$ to $`71c+r`$, the transpose, on all squares $`0..5039`$; the centre is 2520. $`|\mathrm{PSL}(2,71)|=71\cdot5040/2=178920`$.
- **What remains after the lanes (Computational Result 53.15).** 3889 squares remain; by how many of the gear primes 2, 3, 5, 7 divide the number they split 2208, 1344, 312, 25 (the 25 are the multiples of 210). The 5041st prime is 49037 and the 5041st composite is 5803; the only primes not coprime to 5040 are 2, 3, 5, 7. Of the composites up to 5803, 568 are coprime to 5040 and 4473 are not (least prime factor 2, 3, 5, 7: 2900, 966, 386, 221), with the identity $`1326=1+757+568`$ for the numbers up to 5803 coprime to 5040. The reason a number remains is its least prime factor, which is arithmetic and not a new structure.
- **720720 (Logged 53.15).** $`\mathrm{lcm}(1..n)`$ first becomes a multiple of $`7!`$ at $`n=16`$, where it is $`720720=7!\cdot143=7!\cdot11\cdot13`$; $`720720\equiv-1\bmod71`$ and $`\varphi(143)=120`$. The coincidences with 13 and 31 as Fibonacci and Euler primes are not tested.
- **Bridge growth (Logged; numerical, not in the certificate).** On the grid, the bridge slope $`s=(P-C)/(2k)`$ fits $`0.582\ln k-0.67`$ ($`R^2\approx0.9994`$), close to the prime-number-theorem model $`(\ln k+\ln\ln k-2)/2`$. The angle never reaches $`90^\circ`$; reaching $`80^\circ`$ is projected near $`k\approx10^{4.7}`$–$`10^{4.8}`$ from the fit and the model, which is an extrapolation.
- **A generator test, recorded as a null result (Computational Result 53.15 for the part certified).** Testing $`p\cdot c\pm1`$ for primality over grid squares $`c`$: an odd composite $`c`$ never gives a prime (0 of 2141, forced by parity), even $`c`$ gives a prime at 23.0% of 2900 squares. Rotations of the grid match a random control (12.8% ± 0.4% against 13.0–13.2%), and lane squares against blocked squares is noise. The lane structure does not produce primes; the test is closed.
- **Literature check, 15 November (both papers read; Logged).** (i) *Codes and Supersymmetry in One Dimension* (Doran–Faux–Gates–Hübsch–Iga–Landweber–Miller, arXiv 1108.4124): its $`\kappa(N)`$ (Eq. 1.2) is the recursion certified in 53.1; Theorem 4.3 (a connected chromotopology is the quotient of the colored $`N`$-cube by its code), Theorem 4.4 (the code is doubly even) and Theorem 7.1 (one-hooked Adinkras of different codes give non-isomorphic supermultiplets) are the setting of the whole supplement. It names the lattices $`e_7,e_8,d_N`$ by Construction A (its Ref. 20, Conway–Sloane). Its Table 2 lists 30 labelled copies of $`e_8`$, matching 53.2, and its Table 6 lists the minimal $`N=8,16,24`$ topologies as 1, 2 ($`E_{16}`$ and $`E_8\times E_8`$) and 9, matching 53.2. It states that whether non-equivalent codes can give the same uncoloured Adinkra topology is "not clear" (§5.2); the pair $`e_8\oplus e_8`$, $`d_{16}^+`$ of 53.4 gives non-isomorphic graphs, so for that one pair the answer is no. In the pages returned it does not go beyond the root lattices $`e_7,e_8,d_N`$ and does not mention Niemeier lattices, $`W(F_4)`$ or $`W(E_8)`$ (the reader returned selected pages only). (ii) *Error correcting codes and heterotic Narain CFTs* (Mizoguchi–Oikawa, arXiv 2602.16269): the heterotic Narain lattice of signature $`(16+d,d)`$ is the Construction A lattice of a doubly-even self-dual $`[2d+16,d+8]`$ binary code with generator $`\begin{pmatrix}I_d&B^T-\tfrac12A'A'^T&A'\\0&0&G_{16}\end{pmatrix}`$, with $`G_{16}`$ the generator of $`e_8\oplus e_8`$ ($`E_8\times E_8`$ string) or of the indecomposable $`d_{16}^+`$ (Spin(32)/$`\mathbb Z_2`$; Pless's $`E_{16}`$ code, Appendix A.2). They note the two codes share a weight enumerator and hence a theta function but give different lattices; Appendix A ties the codes to NSR fermions with GSO (all 16 fermions for $`d_{16}^+`$, two groups of 8 for $`e_8\oplus e_8`$). The paper does not mention Adinkras (none in its reference list). **Reading:** the two programs meet at the same pair of length-16 codes, since the doubly-even self-dual codes of length 16 are exactly these two, and the shared weight enumerator is the reason the two Adinkra graphs of 53.4 are cospectral. The 16 there are supercharge colours and here are internal left-moving fermions, so this is a coincidence of the classification and not a physical identification. No mechanism linking the two is claimed. The reader returned all but a few pages of 2602.16269 (pages 9, 10, 13 and 16 of the PDF were not in the result), so the statement that it never mentions Adinkras rests on the pages and reference list seen.
- **Order 7 in $`\mathrm{PSL}(2,71)`$ (Computational Result 53.16; closes Open 4).** $`z\mapsto az`$ with $`a`$ of order 7 (a square, since $`7\mid35=(71-1)/2`$) has cycle type $`1^2\,7^{10}`$ on the 72 points of the projective line. It sits in the split torus and is forced by $`72=2+7\cdot10`$. The order-7 element of $`\mathrm{Aut}(\mathrm{Hamming})`$ is $`1+7`$ on 8 points, where 7 equals $`p`$ (for $`\mathrm{PSL}(2,7)`$), so the two 7's play different roles and no identification follows.
- **Pisano periods (Computational Result 53.16; closes Open 3).** $`\pi(11)=10`$, $`\pi(13)=28`$, $`\pi(31)=30`$, $`\pi(71)=70`$, $`\pi(143)=140`$, $`\pi(5040)=240`$, $`\pi(720720)=1680=\mathrm{lcm}(24,20,16,10,28)`$. They follow the standard rules ($`p\equiv\pm1\bmod5`$: divides $`p-1`$; $`p\equiv\pm2`$: divides $`2(p+1)`$). The Fibonacci and golden-ratio connection of 13 and 31 is ordinary and gives no link to 720720.
- **The half-turn pairing is null (Computational Result 53.16; closes Open 5).** The lane set is closed under $`r\mapsto-r`$ because the gcd is unchanged; that is the whole of the half-turn symmetry. The test $`p_k+p_{5042-k}`$ in a lane carries no information (two odd primes sum to an even number: 2 of 5041 hit, the pairs containing 2). Primes in residue $`r`$ against $`-r`$ give $`\chi^2=319.5`$ on 576 pairs, below the Poisson value because each residue has at most 10 chances (binomial under-dispersion); there is no imbalance. Logged, not certified: after removing the slope fit, the residuals at $`k`$ and $`5042-k`$ correlate at $`-0.098`$, within what their strong autocorrelation (0.92 at lag 1, 0.20 at lag 100, $`-0.007`$ at lag 1000) produces.

### Refuted or not supported
- The 3 frames of $`D_4`$ as chiral, vector and tensor multiplets: the symmetry argument does not support it (no group-theoretic reason distinguishes the three).
- "Triality scales natively to $`E_8`$ as an octonion-specific fact": the 675 is generic to order-3 elements of $`W(E_8)`$ without a fixed frame; $`R_q`$ shows nothing the control does not.
- Links of 675 or 9216 to the 5040 mod-9 and mod-7 gears: none found; 675 is forced by counting, 9216 by 3-smoothness.
- A "full sweep" of a group of order 9216: only Weyl products and computed orders were checked.
- An Euler-characteristic "cost" of $`+2`$ (or 12 to 14) for the quotient by $`W(F_4)`$: $`\chi=1`$ exactly (53.14).
- Prime generation by the lane structure ($`p\cdot c\pm1`$): null against random control (53.15).
- A review's claim that dual modules give the same census in general: false for the centre and classes (53.6). A review's claim that 3-smoothness lasts to $`m=10`$: false, $`m\le 9`$.

### Open
None from this supplement. The two reading items (Open 53.4 and 53.5 of 8 November) were done on 15 November; see the literature bullet in the addendum.

### Grade and scope
- **New here:** the exact checks 53.1–53.16 as one certificate (including the isomorphism $`Q\rtimes S_4\cong`$ Hamming stabiliser, $`\langle R_q\rangle=W(E_8)^+`$, the derivation of the 3, $`\chi(T^4/W(F_4))=1`$, the grid facts, order 7 in $`\mathrm{PSL}(2,71)`$, Pisano periods and the half-turn null result); the $`N=4`$ identification of the Adinkra code $`\{1111\}`$ with the Hurwitz order and the framework's $`W`$ with an order-3 map on its 3 frames; the cospectral non-isomorphic pair at $`N=16`$; the centre proposition 53.6; the control showing 675 is generic.
- **Not new:** the codes, Construction A, the mass formula, the Niemeier classification, and the $`N=16`$ remark that $`E_8\times E_8`$ and $`D_{16}`$ arise (cited to 0806.0051 §2.2).
- **For the framework:** the $`N=4`$ tie is the only structural one. The 1152 and 675 matches are arithmetic; the grid facts ($`71^2=7!+1`$, transpose as multiplication by 71, $`\chi=1`$) are exact but arithmetic or topological, and the generator test is null. Medical or physical claims are not made.

**Floor, 8 November 2026 (Adinkra codes).** The dictionary between Adinkra topologies and Construction A lattices is exact and certified, and it meets the framework at $`D_4`$ and $`W`$. The 1152 and 675 coincidences are explained by 3-smoothness and by counting, and do not link the two sides.

**Floor, 15 November 2026 (addendum).** The three algebraic gaps left on 8 November are closed (isomorphism, generation, the 3), and the five open items raised since are settled: order 7 in PSL(2,71), Pisano periods and the half-turn pairing give standard arithmetic or null results. The grid, bridge and 720720 observations are recorded as exact arithmetic or as numerical fits; none of them generated primes. The two reading items are done: the Adinkra and heterotic programs share the same two length-16 codes by classification, with no mechanism found. Nothing is open from this supplement.

---

## 54. Supplement, 15 November 2026: the Logged entries of Master 11, regenerated with controls

D. F. asked for the open and next routes under the whole master. The largest pile is the registry: 86 of its 157 numbered entries had no regeneration check in Master 12. The first batch is the 14 entries graded Logged (12 Logged, 2 Logged+Refuted), because each one is a coincidence with a base rate that can be computed. Certificate: `scripts/registry_logged_sweep.py` (standard library, exact except for one seeded estimate, 31 checks, about 2 seconds). The sets quoted from Master 11 (the anchors $`11,17,29,41,53,71,83`$, the cell gap set $`\{12,18,30,42\}`$, the list of supersingular primes) are inputs, not regenerated. In short:
- **Every number recorded in Master 11 for these entries reproduces.** The facts are as recorded.
- **Three statements in Master 11 are wrong or incomplete and are corrected below** (Corrections 54.1, 54.2, 54.3): the claim that $`m\equiv5\bmod6`$ follows for Brown numbers (Registry 87), the stated explanation of the $`73^2-5040=17^2`$ count (Registry 97), and the base rate for 561 (Registry 98).
- **One entry gets an explanation** (Proposition 54.4, Registry 123): the remainder 24 is $`744\equiv24\bmod720`$, plus a cubic residue modulo 7.
- **Six entries have base rates that show no evidence either way** (Registry 36, 100, 101, 125, and the corrected 97 and 98).
- **No entry is promoted, and none is refuted beyond what Master 11 already recorded.**

### Part A. The entries, with controls

| Registry | What was regenerated | Control or base rate | Reading |
|---|---|---|---|
| 36, the 53 tell | The 15 supersingular primes (Cited) sit among the 20 primes up to 71; five of the six anchors at most 71 are supersingular, 53 is not, and 83 exceeds 71. | Six primes drawn from the 20 primes up to 71 are at least 5-of-6 supersingular with probability $`1001/1938=0.517`$. | Five of six is the typical outcome, so 53 failing is expected. The tell does not discriminate. |
| 58, 911 → 1823 → 196884 | $`196884=2^23^3\cdot1823=108\cdot1823`$; $`1823=2\cdot911+1`$; $`911\equiv71`$, $`1823\equiv143\bmod210`$; the Sophie Germain primes below 4000 that are $`71\bmod210`$ are $`281,491,911,3851`$, and only 911 has its safe prime dividing 196884. | For $`N\in[190000,200000]`$, a safe-prime factor with Germain prime $`\equiv71\bmod210`$ occurs for 47 of 10001 (0.47%); any safe-prime factor for 3644 (36.4%). | As Master 11 said: the rule that selects 911 is chosen after seeing 196884. The control puts a number on it. Stays Logged. |
| 80, the lanes race | Primes below $`10^7`$: 664579, of which 664575 are in the 1152 lanes. Mean 576.9, range 537–616, standard deviation 12.2. Anchor counts $`603,552,567,572,556,590,584`$ for $`11,17,29,41,53,71,83`$; ranks $`21,1130,890,736,1098,162,310`$ of 1152. The latest lane to open its first prime does so at 75539. | The 36 lanes with 32 square roots modulo 5040 average 569.8, the other 1116 average 577.1 (the Chebyshev direction, exact). Every anchor is a non-square lane. Seven random lanes average at least the anchors' 574.9 with probability about 0.67 (seeded estimate). | The record is right (11, 71, 83 above the mean; 17, 29, 41, 53 below; "spread $`\sim50`$" is a range of 79 and a standard deviation of 12.2). The anchors are an ordinary sample of the lanes. A Poisson count would have standard deviation 24; the observed 12.2 is the binomial effect of about ten candidates per prime and lane. |
| 87, the sandwich | $`7!-1=5039`$ and $`4!-1=23`$ are prime, $`5!-1=119=7\cdot17`$ is not ($`11^2\equiv2\bmod7`$); $`\sum_{n\ge8}1/\sqrt{n!}=7.4\times10^{-3}`$. | See Correction 54.1. | Facts as recorded; one inference is not forced. |
| 97, $`73^2-5040=17^2`$ | $`n^2-5040`$ is a square for $`n=71,72,73,81,83,88`$. | See Correction 54.2. | Master 11's explanation does not hold. |
| 98, 561 | Carmichael numbers below 5041: $`561,1105,1729,2465,2821`$. Of the 60 divisors of 5040 only 560 has $`d+1`$ Carmichael. | See Correction 54.3. | Unique among the divisors, but not rare among divisor-rich numbers. |
| 99, 13 and Carmichael numbers | 43 Carmichael numbers below $`10^6`$; 13 divides 22, 7 divides 17, 17 and 19 divide 10 each, 31 divides 7. | None needed; this is a census. | As recorded. Mechanism only partial, as Master 11 said. |
| 100, Coxeter overlap | $`\{12,18,30,42\}\cap\{6,12,18,30\}=\{12,18,30\}`$, both sets inside the 7 multiples of 6 up to 42. | Exactly 3 shared: $`12/35=34\%`$; at least 3: $`13/35=37\%`$. | Not significant, as recorded. |
| 101, 17, 53, 71 mod 9 | The anchor residues mod 9 are $`2,8,2,5,8,8,2`$. | Seven primes in six unit classes put at least three in one class with probability $`701/1296=54\%`$. Classes 2 and 8 both hold three. | Ordinary. |
| 122, 123, $`640320`$ and 24 | $`640320=2^6\cdot3\cdot5\cdot23\cdot29`$; $`c^3+744\equiv24\bmod5040`$ for $`d=-43,-67,-163`$ and for no other of the nine Heegner values. | See Proposition 54.4. | Explained apart from one divisibility. |
| 124, Mills | $`P=2,11,1361,2521008887`$; $`w=1361`$ is the CRT solution of $`1,2,1,3`$ modulo $`16,9,5,7`$ and $`1361=17\cdot80+1`$. | None computable: the number of targets the framework would count as a hit is not defined. | Arithmetic as recorded; no mechanism either way. |
| 125, 167 | $`41\to83\to167`$ is a Sophie Germain chain; 167 is a Wagstaff exponent (probable prime, matching the published list). | 17 of the 45 odd primes below 200 (37.8%) are Wagstaff exponents. | Ordinary. |
| 135, Chaitin and Liouville | Nothing to test: the Chaitin entry is refuted as a geometric map, and $`L`$ has a 1 at every position $`n!`$ by definition. | | Definitional. |

### Part B. Corrections and one proposition

**Correction 54.1 (Registry 87: "lands on $`5\bmod6`$").** Master 11 argues that for $`n\ge3`$, $`6\mid n!`$ forces $`m^2\equiv1\bmod6`$, "hence $`m\equiv\pm1\bmod6`$, and oddness with $`m>3`$ lands them on $`5\bmod6`$". The first step is right and the second does not follow: $`m`$ odd and prime to 3 allows both 1 and 5. What is forced is $`m\equiv\pm1\bmod6`$. The three Brown numbers $`5,11,71`$ are all $`5\bmod6`$, which is an observation, and three of three has probability $`1/8`$ if the two classes were equally likely. The registry line (the sandwich) is unaffected. The statement that the sandwich is a consequence of a Brocard solution and not evidence about how many there are stands. *Checked in 54.4.*

**Correction 54.2 (Registry 97: the explanation of $`6/18`$).** Master 11 reads the six hits among $`n=71,\dots,88`$ as "a generic consequence of sitting adjacent to $`71^2=5041`$" and the base rate as "not rare". Both are wrong for a random $`N`$. The same count for the 18 values starting at $`\lceil\sqrt N\rceil`$, over all $`N\in[4000,6000]`$, is 0, 1, 2, 3, 4, 5, 6 for 1487, 381, 89, 33, 6, 4, 1 values of $`N`$; 5040 is the only one with six. The cause is the number of divisor pairs $`(d,e)`$, both even, with $`de=N`$ and $`e-d`$ small. Among the 12 numbers in that range with at least 48 divisors the counts are 3, 5, 2, 3, 6, 5, 3, 2, 3, 5, 3, 2 (for $`N=4200,\ldots,5940`$); 5040 is the extreme of a divisor-rich family and nothing about $`71^2`$ enters. The entry stays Logged and explained by divisor richness, not by the adjacency to $`71^2`$. *Checked in 54.5.*

**Correction 54.3 (Registry 98: the base rate of 561).** Master 11 gives about 6% (Poisson, five Carmichael numbers below 5041 against 60 divisors). For numbers with at least 48 divisors the proportion that have some divisor $`d`$ with $`d+1`$ Carmichael is 316 of 2652 (11.9%) over $`[1000,100000]`$, and 5 of 33 over $`[3000,8000]`$ ($`N=3360,5040,6600,6720,7392`$). The reason the Poisson figure is low is that $`C-1`$ is divisible by $`\mathop{\mathrm{lcm}}\nolimits (p-1)`$ over the prime factors $`p`$ of $`C`$ (Korselt), so $`C-1`$ leans towards numbers with many small divisors, and $`560=2^4\cdot5\cdot7`$ divides $`5040`$. The uniqueness among the 60 divisors is true and the coincidence is ordinary. *Checked in 54.6.*

**Proposition 54.4 (Registry 123: the remainder 24).** Let $`c`$ be divisible by 240 and write $`c=240k`$. Then $`c^3+744\equiv24\pmod{720}`$, and $`c^3+744\equiv24\pmod{5040}`$ if and only if $`k^3\equiv1\pmod7`$.

*Proof.*
- **Modulo $`720=16\cdot9\cdot5`$.** $`240=2^4\cdot3\cdot5`$, so $`240^3`$ is divisible by $`16`$, $`9`$ and $`5`$, hence so is $`c^3`$. Then $`c^3+744\equiv744=24+720\equiv24`$.
- **Modulo 7.** $`240\equiv2`$, so $`c^3\equiv8k^3\equiv k^3`$, and $`744\equiv2`$. So $`c^3+744\equiv k^3+2`$, which is $`24\equiv3`$ exactly when $`k^3\equiv1`$. □

- **Applied.** The nonzero values $`c=|j|^{1/3}`$ (Cited) at the nine Heegner discriminants that are divisible by 240 are exactly $`960=240\cdot4`$, $`5280=240\cdot22`$ and $`640320=240\cdot2668`$, for $`d=-43,-67,-163`$. Their $`k`$ are $`4,1,1\bmod7`$, so $`k^3\equiv1`$ in all three. The other six values ($`c=0`$ for $`d=-3`$, and $`12,15,20,32,96`$) give remainders other than 24. If $`k\not\equiv0`$, the chance that all three have $`k^3\equiv1`$ is $`1/8`$.
- **What is left.** Why $`240\mid c`$ for $`d=-43,-67,-163`$ and not for $`-19`$ or $`-11`$ is not explained here.
- **Grade.** Proposition, exact, given the Heegner values (Cited). The registry entry stays Logged: the arithmetic is now explained, and the "map from $`j`$ to the 24-cell" is not supported by it. *Checked in 54.10.*

### Grade and scope
- **Grades.** Part A rows are Computational Results (exact) with their controls. Corrections 54.1–54.3 correct statements of Master 11. Proposition 54.4 is exact. The anchor sample in the lanes row is a seeded estimate and is marked as such.
- **New here, as far as we know:** the base rates and controls themselves; the correction of three Master 11 statements; Proposition 54.4.
- **Not new:** the Chebyshev bias direction, Korselt's criterion, $`744=24+720`$, and the Wagstaff exponent list.
- **For the framework.** Of the 14 entries, none gains support. Three lose a stated explanation, one gains a real one, and the rest are shown to be ordinary at their base rate. This is the same result as for the 1152 and 675 coincidences in Supplement 53: what looked like structure was counting and smoothness.
- **Not done.** The other 72 untested registry entries (47 Computational, 11 Correction, 9 Refuted and a few mixed); regenerating the cell gap set and the anchor list from their definitions; the human check of Theorem 46.3.

**Floor, 15 November 2026 (registry).** The 14 Logged entries of Master 11 are regenerated with controls (31 checks). Registry 87, 97 and 98 carry corrections; 123 is explained by $`744=24+720`$ and a cubic residue modulo 7; the others are ordinary at their base rates.

## 55. Supplement, 29 November 2026: the 71/127 lock tested to $`n=55`$, and what it adds to the Brocard route

D. F. asked whether the route through $`n!+1=m^2`$ (the pronic form, the Pell unit, $`5040`$) is a common area of research, and then to run "the 127 test" and add it. This supplement records the test. It is a consistency check of Proposition 43.7 on a larger range than Computation 2.9, and a comparison with the constraints already in the master and in the literature. **It adds no new way to exclude an $`n`$**: the conductor bound of Proposition 45.2 is stronger than the lock on every $`n`$ tested. Certificate: `scripts/brocard_lock127.py` (standard library, exact, 260 checks, about 5 seconds). The divisor-lattice, spiral and nested-box discussion of the same days is not filed (exploratory; nothing in it is needed here).

### Part A. What is tested

For $`n\ge 4`$ write $`n!=S^2K`$ with $`K`$ square-free, and let $`\varepsilon=u+v\sqrt K`$ be the least unit of $`\mathbb{Z}[\sqrt K]`$. With $`\varepsilon^k=U_k+V_k\sqrt K`$ and $`k`$ least with $`S\mid V_k`$, the Pell unit of $`\mathbb{Z}[\sqrt{n!}]`$ is $`x+y\sqrt{n!}`$, $`x=U_k`$, $`y=V_k/S`$ (Theorem 4.1, 43.2). $`n!+1`$ is a square iff $`y=1`$. So **for a Brocard solution and every prime $`p>n`$, $`p\nmid y`$.** By Proposition 43.7, $`p\mid y`$ iff the rank $`r`$ of $`p`$ divides $`k`$. Say the *lock fires* at $`(n,p)`$ when $`p\mid y`$. Firing at $`p=71`$ or $`p=127`$ excludes $`n`$ (both exceed $`n`$ for $`n\le 55`$).

**Proposition 55.1 (the rank divides $`p\mp1`$).** Let $`p>n`$ be prime, so $`p\nmid K`$. The rank $`r`$ of $`p`$ divides $`p-1`$ if $`K`$ is a square modulo $`p`$, and $`p+1`$ if not.

*Proof.* If $`K`$ is a square, $`\mathbb{F}_p[\sqrt K]\cong\mathbb{F}_p^2`$ and $`\varepsilon^{p-1}=1`$, so $`V_{p-1}\equiv0`$. If not, $`\mathbb{F}_p[\sqrt K]\cong\mathbb{F}_{p^2}`$ and $`\varepsilon^{p+1}=N(\varepsilon)=\pm1\in\mathbb{F}_p`$, so $`V_{p+1}\equiv0`$. The set of $`k`$ with $`p\mid V_k`$ is the preimage of the subgroup $`\mathbb{F}_p^\times`$ in $`\langle\varepsilon\rangle`$, hence the set of multiples of $`r`$, and $`r`$ divides $`p\mp1`$. □ (Classical, Lucas.) *Checked in 55.4.*

The conductor $`k`$ is computed as the lcm of the ranks of the prime powers $`q^e\parallel S`$ (same argument), which makes $`n\le55`$ instant. This fast method is checked against direct iteration for $`4\le n\le25`$ and $`n=29`$, and against the exact Pell unit of $`n!`$ (integer continued fraction, no modular shortcut) for $`4\le n\le16`$. For every $`n\le55`$ it is also checked minimal by a second route: $`S\mid V_k`$, and $`S\nmid V_{k/\ell}`$ for each prime $`\ell\mid k`$ (valid because the set of $`k`$ with $`S\mid V_k`$ is the set of multiples of one number). The hypotheses of Proposition 43.7 ($`p>n`$, $`p\nmid v`$) are asserted on every row. These two additions and the integer form of the 45.2 comparison ($`4j\le n+2`$) follow an outside review of this supplement (29–30 November).

### Part B. The census

| $`n`$ | $`K_n`$ | $`k`$ | rank of 71, fires (sign of $`x`$) | rank of 127, fires (sign of $`x`$) |
|---|---|---|---|---|
| 8 | 70 | 4 | 36, no | 63, no |
| 9 | 70 | 12 | 36, no | 63, no |
| 10 | 7 | 6 | 9, no | 4, no |
| 11 | 77 | 2 | 5, no | 16, no |
| 12 | 231 | 24 | 35, no | 63, no |
| 13 | 3003 | 48 | 12, yes (+1) | 9, no |
| 14 | 858 | 12 | 7, no | 16, no |
| 15 | 1430 | 30 | 35, no | 8, no |
| 16 | 1430 | 60 | 35, no | 8, no |
| 17 | 24310 | 1440 | 36, yes (+1) | 32, yes (-1) |
| 18 | 12155 | 2880 | 9, yes (+1) | 32, yes (+1) |
| 19 | 230945 | 1080 | 36, yes (+1) | 64, no |
| 20 | 46189 | 144 | 2, yes (+1) | 21, no |
| 21 | 969969 | 362880 | 35, yes (+1) | 63, yes (+1) |
| 22 | 176358 | 362880 | 36, yes (+1) | 63, yes (+1) |
| 23 | 4056234 | 241920 | 35, yes (+1) | 64, yes (+1) |
| 24 | 676039 | 290304 | 35, no | 21, yes (+1) |
| 25 | 676039 | 1451520 | 35, yes (+1) | 21, yes (+1) |
| 26 | 104006 | 14515200 | 4, yes (+1) | 21, yes (+1) |
| 27 | 312018 | 43545600 | 36, yes (+1) | 32, yes (+1) |
| 28 | 44574 | 87091200 | 35, yes (+1) | 7, yes (+1) |
| 29 | 1292646 | 2332800 | 35, no | 64, yes (+1) |
For $`30\le n\le55`$, both primes fire at every $`n`$ (the table of the certificate, computed exactly; $`K_n`$ reaches $`1.4\cdot10^{14}`$ at $`n=55`$, where the continued fraction becomes slow in Python, so the census stops there).

- **Reproduces the master.** The entries for $`13\le n\le23`$ are those of Computation 2.9 (including the single $`-1`$ sign, $`n=17`$, $`p=127`$, and the rank 63 of 127 at $`n=21`$).
- **The three Brown numbers pass.** At $`n=4,5,7`$, neither prime divides $`y`$ and $`x\equiv m`$ modulo both primes ($`x=5,11,71`$). At $`n=6`$, not a solution, the lock also passes, so passing excludes nothing.
- **40 of the 48 values $`8\le n\le55`$ are excluded.** The values that pass are exactly $`n=8,\dots,12`$ and $`14,15,16`$. Prime 71 fires at 38 values and 127 at 37.
- **When a prime fires, $`x\equiv\pm1`$.** (Proposition 2.5.) $`x\equiv-1\pmod{127}`$ occurs only at $`n=17`$.
- **The only non-firing cases with $`n\ge17`$ are four.** $`(n,p)=(19,127),(20,127),(24,71),(29,71)`$. In each the rank has a prime-power factor that $`k`$ lacks: $`64`$ against $`k=1080=2^3\cdot135`$; $`21`$ against $`k=144`$; $`35`$ against $`k=290304=2^9\cdot3^4\cdot7`$; $`35`$ against $`k=2332800=2^8\cdot3^6\cdot5^2`$.

### Part C. Why it fires so often, and what it is compared with

**Reading (Census, not proved).** By 55.1 the rank of 71 divides 70 or 72, and the rank of 127 divides 126 or 128. The numbers $`70,72,126`$ divide $`5040`$; 128 does not; and $`\mathop{\mathrm{lcm}}\nolimits (70,72,126,128)=40320=8!`$. Once $`k`$ is divisible by high powers of 2 and 3 and by 5 and 7, the rank divides $`k`$ and the lock fires. That is why 71 and 127 recur in Computation 2.9: they are primes with $`p\mp1`$ smooth, not primes with a special relation to $`7!+1`$ or to $`M_7`$. A prime with $`p\mp1`$ not 8!-smooth would not behave this way. It is a statement about the size of $`k`$, not about arithmetic at 127.

**Against Proposition 45.2.** A solution needs $`j\in\{1,2\}`$ or $`3\le j\le(n+2)/4`$, where $`j`$ is the conductor of the $`+1`$ unit ($`j=k`$ if $`\varepsilon`$ has norm $`+1`$, $`k/2`$ if $`-1`$). On $`8\le n\le55`$ the only $`n`$ that survives 45.2 is $`n=11`$ ($`j=2`$); every $`n`$ the lock excludes is excluded by 45.2. At $`n=11`$ the lock passes, and $`11!+1=39916801`$ is not a square (it is a non-residue modulo 13). So **the lock is strictly weaker than 45.2.**

**Against the quadratic-residue sieve** (Berndt–Galway 2000, Matson 2017, Epstein–Glickman 2020; Supplement 44). For every $`n`$ in $`8\le n\le55`$ there is a prime $`q>n`$ with $`q\le71`$ for which $`n!+1`$ is a non-residue; the sieve at 71 alone excludes 23 of the 48 values and at 127 alone 28 of 48, against 38 and 37 for the lock. The sets differ in both directions. The sieve needs one factorial modulo $`q`$ and a Jacobi symbol per $`n`$; the lock needs a unit of $`\mathbb{Z}[\sqrt K]`$, whose cost grows with $`\sqrt{K_n}`$.

**Against the local constraint modulo 5040.** For $`n\ge7`$, $`5040\mid n!`$, so a solution has $`m^2\equiv1\pmod{5040}`$. This has exactly 32 solutions (1 of order 1 and 31 of order 2 in $`(\mathbb{Z}/5040)^\times`$; Registry 157), and 71 is one of them. 127 is not ($`127^2\equiv1009`$, order 4). The 32 classes $`\lambda=m-71\bmod5040`$ listed in Table 1 of Cerdá (arXiv:1504.06694) are exactly $`\{m-71: m^2\equiv1\}`$ (checked, all 32 residues). That paper is recorded as withdrawn in `PROGRAM.md`; this session could not re-read its arXiv page, and nothing here depends on its argument, only on its list of residues, which the certificate regenerates. The pronic form $`n!/4=b(b+1)`$, equivalently $`n!=8T_b`$ with $`b=(m-1)/2`$, appears there and in Peixoto (arXiv:2606.23485, June 2026, unrefereed); it is elementary and is not claimed here. Peixoto's argument that $`b`$ and $`b+1`$ are coprime and $`n`$-smooth is, as far as the abstract shows (the paper itself was not read in full here), the $`\pm1`$ rule at each prime $`p\le n`$ ($`m\equiv\pm1\bmod p^{\nu_p(n!)}`$) in other words; the lock is not part of it, and the paper does not mention divisor counts, Ulam spirals or 5040.

### Grade and scope
- **Grades.** 55.1 is a Proposition (classical, proved above). The census, the comparison with 45.2 and the QR sieve, and the 32 classes are Computational Results (exact, certificate). The smoothness reading is a Census, not a proof.
- **New here, as far as we know:** the census to $`n=55`$, the identification of the four non-firing cases, and the comparison that shows the lock is weaker than 45.2.
- **Not new:** Proposition 43.7, Lucas rank divisibility, the quadratic-residue sieve, the pronic and triangular forms (Cerdá, Peixoto), $`5040\mid n!`$.
- **Not done.** The census beyond $`n=55`$; the lock at primes $`p\le n`$ (127 divides $`n!`$ from $`n=127`$, where the statement changes); a proof that the lock fires for all $`n\ge30`$; the stronger question of whether any prime $`p>n`$ with rank at most $`(n+2)/4`$ can add to 45.2 for large $`n`$.

**Floor, 29 November 2026 (71/127 lock).** The lock was run for $`4\le n\le55`$ (260 checks): it reproduces Computation 2.9, passes the three Brown numbers, excludes 40 of the 48 values of $`n`$ in $`8\le n\le55`$, and fires mostly because $`p\mp1`$ divides $`8!`$-smooth numbers. It is weaker than Proposition 45.2 and adds no exclusion.

---

## 56. Supplement, 2 December 2026: the quaternionic side — Wilson's Hurwitz Leech lattice, $`W`$ as a scalar, and the Hurwitz order inside $`2{\cdot}A_7`$

D. F. asked to build out the quaternion side, then to run the open questions this raised before filing. Everything below is computed in exact arithmetic except where marked Cited. In short:
- **$`\Lambda_{\mathbb H}`$ certified.** Wilson's quaternionic Leech lattice, built from the congruences printed by Basak, is the Leech lattice (56.1). Reduced modulo powers of $`\mathfrak p=(1+i)`$ it gives the repetition code, the hexacode and the sum-zero code over $`\mathbb F_4`$; the middle one is Registry 45's hexacode under an explicit monomial map (56.2).
- **$`W`$ is a Hurwitz scalar.** $`W=R_{q_H}`$ (Registry 12), applied in every slot, is an automorphism of $`\Lambda_{\mathbb H}`$ with frame shape $`1^{12}6^{12}/2^{12}3^{12}`$. Its square fixes no vector, so $`W`$ generates the centre of a $`6{\cdot}\mathrm{Suz}`$ (56.3, identification Cited). Exactly 288 of the 1152 elements of $`W(F_4)`$ act slotwise: the maps $`x\mapsto axb`$ (56.4). That is a count in Basak's coordinates; with signs and slot permutations all 1152 occur (Correction 57.1.1).
- **The same class on $`\Lambda_{\mathbb O}`$.** $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ has 5040 elements. Its 70 elements with minimal polynomial $`\Phi_6`$ all act diagonally on $`\Lambda_{\mathbb O}`$ with the traces of $`W`$ (56.5). They are the lifts of the 35 three-cycles of $`A_7`$ on the letters $`i_0,\dots,i_6`$. A Fano line gives a right multiplication on its own quaternion subalgebra; a triangle gives a left multiplication on the subalgebra of the one line disjoint from it (56.6).
- **$`E_8`$ over the Hurwitz order.** The three-cycles on the four letters off a line generate a $`2{\cdot}A_4`$ whose integral span is the Hurwitz order $`\mathcal H`$. It commutes with $`R_s`$, and $`L`$ is free of rank 1 over $`\mathcal H\otimes\mathbb Z[s]`$ and free of rank 2 over the integers of $`\mathbb Q(\sqrt{-3},\sqrt{-7})`$ (56.7).
- **An explicit dictionary.** An isometry $`\varphi:\Lambda_{\mathbb H}\to\Lambda_{\mathbb O}`$ carries right multiplication by $`\mathcal H`$ to that Hurwitz order acting diagonally, and carries $`W`$ to the lift of the three-cycle $`(i_4\,i_5\,i_6)`$ (56.8).
- **Corrections.** The closing sentence of Registry 51 is reversed (56.9). A convention note fixes which $`2{\cdot}G_2(4)`$ the $`6{\cdot}\mathrm{Suz}`$ of $`W`$ contains (56.10).
- **Literature.** Review 56.11 records an external literature check. Two-sided closure, uniqueness of the Hurwitz structure, $`\Lambda_{24}`$ as a trace of $`P_b\otimes P_c`$, and one example each of the line and triangle cases are in print. The counts and 56.6–56.8 were not found. The check also closes the Hashimoto item left open in Supplement 51.

Certificate: `scripts/quaternionic_leech.py` (standard library, exact, 33 checks, about 3 minutes). Four planted copies (`PLANT=1` a weakened congruence, `PLANT=2` a wrong kissing number, `PLANT=3` a wrong conjugation verdict, `PLANT=4` one dictionary vector moved) each exit 1.

### Part A. The lattice

**Setting.** $`\mathcal H`$ is the Hurwitz order, $`\mathfrak p=(1+i)\mathcal H`$ (two-sided), $`\omega=\tfrac12(-1+i+j+k)`$, $`q_H=\tfrac12(1+i+j+k)=-\bar\omega`$. Following Basak (arXiv:math/0511650, §2.3; after Wilson, *J. Algebra* 77, 1982), $`\Lambda_{\mathbb H}`$ is the set of $`(v_\infty,v_0,\dots,v_4)\in\mathcal H^6`$ with
- $`v_2\equiv v_3\equiv v_4\pmod{\mathfrak p}`$;
- $`(v_1+v_4)\bar\omega+(v_2+v_3)\omega\equiv(v_0+v_1)\omega+(v_2+v_4)\bar\omega\equiv0\pmod 2`$;
- $`-v_\infty(i+j+k)+v_0+v_1+v_2+v_3+v_4\equiv0\pmod{2+2i}`$,

with the form $`\langle x,y\rangle=\tfrac12\mathop{\mathrm{Re}}\nolimits \sum\bar x_ty_t`$. (Cited: the definition.)

**Computation 56.1 ($`\Lambda_{\mathbb H}`$ is the Leech lattice).**
- The solution lattice has rank 24 and its Gram matrix is integral, even, of determinant 1.
- Its vectors with $`\sum N(v_t)\le8`$ are $`0`$ and exactly $`196560`$ vectors with $`\sum N(v_t)=8`$, that is, of norm 4. So it is even, unimodular and rootless: the Leech lattice (Conway 1969).
- The same holds with the coefficients $`\omega,\bar\omega,i+j+k`$ placed on the left.
- **Method.** Each condition is additive across the six slots, so a vector's residue state is the sum of six slot states. The count is a meet-in-the-middle join over states. The state test agrees with direct membership on 1500 test vectors.

**Computation 56.2 (the filtration by powers of $`\mathfrak p`$).** For $`k=0,1,2`$, the image of $`\Lambda_{\mathbb H}\cap\mathfrak p^k\mathcal H^6`$ in $`(\mathfrak p^k/\mathfrak p^{k+1})^6\cong\mathbb F_4^6`$ is:
- $`k=0`$: the repetition code $`[6,1,6]`$;
- $`k=1`$: a $`[6,3,4]`$ code with weights $`0^1\,4^{45}\,6^{18}`$;
- $`k=2`$: the sum-zero code $`[6,5,2]`$, weights $`0^1\,2^{45}\,3^{120}\,4^{315}\,5^{360}\,6^{183}`$.

The dimensions add to $`9=\log_4[\Lambda_{\mathbb H}:(2\mathfrak p)^6]`$. The $`k=1`$ code is exactly Registry 45's hexacode after exchanging the last two coordinates and scaling by $`(1,\bar\omega,1,\bar\omega,\bar\omega,1)`$. So Registry 44 ($`\mathcal H/\mathfrak p\cong\mathbb F_4`$) and Registry 45 (the hexacode) are the middle layer of $`\Lambda_{\mathbb H}`$.

### Part B. $`W`$ on $`\Lambda_{\mathbb H}`$

**Proposition 56.3 ($`W`$ generates the centre of a $`6{\cdot}\mathrm{Suz}`$).**
1. $`W=R_{q_H}`$, applied in every slot, maps $`\Lambda_{\mathbb H}`$ onto itself. $`W^3=-1`$, and the traces of $`W^n`$, $`n=1,\dots,6`$, are $`12,-12,-24,-12,12,24`$. The frame shape is $`1^{12}6^{12}/2^{12}3^{12}`$.
2. $`W^2=R_{q_H^2}=R_\omega`$ fixes no nonzero vector ($`\det(W^2-1)\ne0`$).
3. $`\mathrm{Co}_0`$ has exactly four classes of elements of order 3, and only one acts without fixed vectors. That class, $`3A`$, defines the complex Leech lattice, whose automorphism group is $`6{\cdot}\mathrm{Suz}`$ (Cited: ATLAS; Conway–Sloane, *Trans. AMS* 280 (1983), p. 472). So $`C(W^2)\cong6{\cdot}\mathrm{Suz}`$.
4. $`W=-(W^2)^2`$ is a polynomial in $`W^2`$, so it is central in $`C(W^2)`$. It has order 6, so it generates the centre.

*Proof.* Items 1 and 2 are exact computations on the lattice basis (certificate). Item 3 is cited. Item 4: $`q_H^2=\omega`$ and $`q_H^3=-1`$ give $`q_H=-\omega^{-1}=-\omega^2`$. □

- **Grade.** Proposition: computation exact, identification Cited.
- **For the framework.** Registry 12's operator, defined on one copy of $`\mathcal H`$ ($`D_4`$), is a scalar of the Leech lattice in Hurwitz coordinates. No map from the residue-side $`w=1361`$ to this lattice is claimed (Registry 158 stands).

**Computation 56.4 (which of the 1152 act slotwise).** All 24 left and all 24 right unit multiplications preserve $`\Lambda_{\mathbb H}`$. Of the 1152 automorphisms of $`\mathcal H`$ (the group $`W(F_4)`$), applied in every slot, exactly the 288 maps $`x\mapsto axb`$ ($`a,b`$ units) preserve $`\Lambda_{\mathbb H}`$. Conjugation $`x\mapsto\bar x`$ does not, and no element of determinant $`-1`$ does. *Correction 57.1.1: true for uniform, unsigned, unpermuted maps only; with one sign flip, conjugation preserves $`\Lambda_{\mathbb H}`$ (57.1).*
- **Credit.** Two-sided closure is stated by Conway–Sloane (1983, §2.6, p. 469) for their MOG model of the Hurwitz Leech lattice (Cited). It is verified here for Basak's model. "Exactly 288" and the failure of conjugation are new as far as we know (withdrawn, 57.1.1).

**Note 56.10 (which $`2{\cdot}G_2(4)`$).**
- In Basak's convention the coefficients sit on the right. So the left multiplications are the scalars, and the Hermitian group $`2{\cdot}G_2(4)`$ (Nebe–Sloane catalogue, entry "LAMBDA24 (The Leech lattice as a Hurwitzian lattice)") consists of maps commuting with them. It contains the right multiplications, so it contains $`W=R_{q_H}`$.
- The $`6{\cdot}\mathrm{Suz}=C(W^2)`$ of 56.3 therefore does **not** contain that $`2{\cdot}G_2(4)`$, whose centre is $`\pm1`$.
- Since $`\Lambda_{\mathbb H}`$ is two-sided (56.4), it is also a right $`\mathcal H`$-lattice. For that structure $`W`$ is a scalar, and $`C(W^2)`$ contains the group of right-$`\mathcal H`$-linear maps. By uniqueness of the Hurwitz structure (Cited, 56.11) that group is also a $`2{\cdot}G_2(4)`$; it contains the left multiplications.
- **Rule for write-ups.** Name the module structure before naming the $`2{\cdot}G_2(4)`$. The statement "$`2{\cdot}G_2(4)\subset6{\cdot}\mathrm{Suz}`$" (Wilson 2011, §5) refers to the $`6{\cdot}\mathrm{Suz}`$ of a left scalar in Basak's convention.

### Part C. The same class on $`\Lambda_{\mathbb O}`$

**Computation 56.5 (the $`\Phi_6`$-elements of $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$).** In the convention of Supplement 23, with the octonion lines $`\{t,t+1,t+3\}`$:
1. **The lattice.** $`\Lambda_{\mathbb O}`$ is even, unimodular and rootless. Counted again through the classes of $`L/2L`$, it has exactly 196560 minimal vectors. $`R_s`$ and $`L_s`$ preserve it, which reproduces Supplement 36.
2. **The group.** $`\mathrm{Aut}_{\mathbb Z[s]}(L)=\{g\in\mathrm{Aut}(L):gR_s=R_sg\}`$ has 5040 elements, by backtracking on the images of four roots. That is the order of $`2{\cdot}A_7`$ (Bachoc–Nebe 1998, Cited in 35.2; Hentschel–Krieg–Nebe give the order 5040, Cited). Element census by (order, trace on $`\mathbb R^8`$):
   - order 1 or 2: $`(1,8)^1`$, $`(2,-8)^1`$;
   - order 3: $`(3,-4)^{70}`$, $`(3,2)^{280}`$;
   - order 4 to 7: $`(4,0)^{210}`$, $`(5,-2)^{504}`$, $`(6,-2)^{280}`$, $`(6,4)^{70}`$, $`(7,1)^{720}`$;
   - order 8 to 14: $`(8,0)^{1260}`$, $`(10,2)^{504}`$, $`(12,0)^{420}`$, $`(14,-1)^{720}`$.
3. **The 70 $`\Phi_6`$-elements.** The 70 elements of type $`(6,4)`$ satisfy $`M^2-M+1=0`$, the minimal polynomial of $`W`$. All 70 act diagonally on $`\Lambda_{\mathbb O}`$. The traces of the diagonal action are $`12,-12,-24,-12,12,24`$, as for $`W`$ on $`\Lambda_{\mathbb H}`$.
4. **Not single products.** None of the 70 is $`x\mapsto ux`$ or $`x\mapsto xu`$ on all of $`\mathbb O`$, consistent with Computation 23.0.1.

- **Reading.** By Conway's uniqueness and the uniqueness of the class $`3A`$, these 70 and $`W`$ lie in one class of $`\mathrm{Co}_0`$. Computation 56.8 shows it without the citation, for one of them.

**Computation 56.6 (the line/triangle rule).** Group the 70 into 35 cyclic subgroups $`\langle M\rangle`$, and let $`T=M^2`$ be the element of order 3 in each.
1. **The seven letters.** Two of the 35 commute iff their $`T`$'s commute. The commuting graph is 4-regular. There are exactly 7 families of 15 pairwise non-commuting subgroups, and each subgroup lies in exactly 3 of them. Call the families letters, so that each subgroup gets a 3-set of letters.
2. **The labelling.** The index shift $`g:i_t\mapsto i_{t+1}`$ permutes the letters in one 7-cycle. Exactly one letter is fixed by the doubling $`d:i_t\mapsto i_{2t}`$; call it 0 and call $`g^t(0)`$ letter $`t`$. Then $`d`$ acts as $`t\mapsto2t`$.
3. **Three-cycle relations.** Two subgroups commute iff their 3-sets are disjoint. If the 3-sets meet in one letter, $`T_aT_b`$ has order 5 modulo $`\pm1`$; if they meet in two, it has order 2 or 3. These are the relations of 3-cycles in $`A_7`$, so the labelling is the action of $`2{\cdot}A_7`$ on the letters $`i_0,\dots,i_6`$.
4. **The rule.** Each subgroup preserves exactly one quaternion subalgebra $`Q_\ell=\langle1,i_a,i_b,i_c\rangle`$, $`\ell=\{a,b,c\}`$ a Fano line, and on it acts as one-sided multiplication by $`u=M(1)`$, with $`\mathop{\mathrm{Re}}\nolimits u=\tfrac12`$.
   - **A line $`\ell`$.** The subgroup preserves $`Q_\ell`$ and acts there as $`x\mapsto xu`$. There are 7 such subgroups, 14 elements.
   - **A triangle $`\Delta`$.** The subgroup preserves $`Q_\ell`$ for the unique line $`\ell`$ disjoint from $`\Delta`$, and acts there as $`x\mapsto ux`$. There are 28 such subgroups, 56 elements.
   - **Per line.** $`\ell`$ is preserved by its own 3-cycle and by the 3-cycles on the four triangles inside its complementary oval. That is $`2+8`$ elements.

- **Grade.** Computation, exact (certificate C1). Proved as Theorem 57.2.
- **Credit.** Wilson ("Conway's group and octonions", *J. Group Theory* 14, 2011, §§2, 4, 5) labels the letters of $`A_8\supset A_7`$ by $`1,i_0,\dots,i_6`$. He has $`2{\cdot}A_7`$ act diagonally on his octonionic Leech lattice, and gives one triangle that becomes a left multiplication and one line that becomes a right multiplication, in the $`\mathcal H^6`$ coordinates of his 1982 paper (Cited). The classification of all 70 is new as far as we know.

**Computation 56.7 ($`E_8`$ over $`\mathcal H\otimes\mathbb Z[s]`$).** Let $`\tau`$ be the element of order 3 on the line $`\{0,1,3\}`$.
1. **The centralizer.** $`C(\tau)`$ in $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ has 72 elements.
2. **The $`2{\cdot}A_4`$.** The 3-cycles on the four letters of the oval $`\{2,4,5,6\}`$ generate a group $`G`$ of order 24. It commutes with $`\tau`$ and with $`R_s`$.
3. **The Hurwitz order.** The integral span of $`G`$ is a ring of rank 4 with basis $`1,I,J,\tfrac12(1+I+J+K)`$, where $`I^2=J^2=-1`$, $`IJ=-JI=K`$, and its 24 units are exactly $`G`$. So it is the Hurwitz order $`\mathcal H`$, with $`G=2{\cdot}A_4=\mathrm{SL}_2(3)`$ its unit group. In the certificate's choice, $`I`$ and $`J`$ are signed permutations of the basis $`1,i_0,\dots,i_6`$. On $`Q_{013}`$ they are left multiplication by $`-i_3`$ and by $`i_0`$.
4. **$`E_8`$ is free over $`\mathcal H\otimes\mathbb Z[s]`$.** $`L`$ is free of rank 1 over $`\mathcal H\otimes\mathbb Z[s]`$, acting through $`G`$ and $`R_s`$. 144 of the 240 roots generate it.
5. **$`E_8`$ is free over $`\mathcal O_K`$.** $`\tau`$ and $`R_s`$ commute, with $`\tau^2+\tau+1=0`$ and $`R_s^2+R_s+2=0`$. So $`\mathbb Z[\tau,R_s]\cong\mathbb Z[\omega]\otimes\mathbb Z[\alpha]`$. That is the ring of integers $`\mathcal O_K`$ of $`K=\mathbb Q(\sqrt{-3},\sqrt{-7})`$, the discriminants $`-3`$ and $`-7`$ being coprime. $`L`$ is free of rank 2 over $`\mathcal O_K`$, with explicit generators.

- **Remark.** $`2{\cdot}A_7`$ is transitive on 4-subsets. So conjugation gives 35 Hurwitz orders in $`\mathrm{End}(L)`$ commuting with $`R_s`$, one for each 4-subset of the letters.
- **With 35.2.** $`\Lambda_{\mathbb O}=P_b\otimes_{\mathbb Z[\alpha]}(E_8,R_s)`$, so as a right $`\mathcal H`$-module $`\Lambda_{\mathbb O}\cong P_b\otimes_{\mathbb Z}\mathcal H`$. Computation 56.8 makes this an explicit isometry with $`\Lambda_{\mathbb H}`$.
- **Grade.** Computation, exact (certificate C2). New as far as we know; Kirschmer's habilitation (Ch. 8–9) and Elkies–Gross (1996) were not read. The trace form and the Hermitian group are Proposition 57.3; existence is probably folklore.

**Computation 56.8 (the dictionary $`\varphi:\Lambda_{\mathbb H}\to\Lambda_{\mathbb O}`$).** Let $`\rho(i)=I`$, $`\rho(j)=J`$ as in 56.7, extended to a ring map $`\rho:\mathcal H\to\mathrm{End}(L)`$.
1. **Definition.** The certificate lists six minimal vectors $`v_1,\dots,v_6`$ of $`\Lambda_{\mathbb H}`$ and six minimal vectors $`w_1,\dots,w_6`$ of $`\Lambda_{\mathbb O}`$. Define $`\varphi(v_mb)=w_m\rho(b)`$ for $`b=1,i,j,k`$, and extend linearly.
2. **An isometry onto.** $`\varphi`$ maps a basis of $`\Lambda_{\mathbb H}`$ into $`\Lambda_{\mathbb O}`$, preserves the form, and has $`|\det|`$ equal to that of a basis of $`\Lambda_{\mathbb O}`$. So it is an isometry onto $`\Lambda_{\mathbb O}`$. The entries of its matrix have denominators 1, 2 and 4.
3. **Equivariance.** $`\varphi(xh)=\varphi(x)\rho(h)`$ for all $`h\in\mathcal H`$.
4. **Where $`W`$ goes.** $`\varphi\circ W=\rho(q_H)\circ\varphi`$. $`\rho(q_H)=\tfrac12(1+I+J+IJ)`$ lies in $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ and generates the $`\Phi_6`$-subgroup of the triangle $`\{4,5,6\}`$. By 56.6 it acts on $`Q_{013}`$ as a left multiplication.

- **How it was found** (exploration).
  - All 196560 minimal vectors of both lattices were enumerated through residue states.
  - The $`v_m`$ were chosen in turn with the rarest inner-product signature against the earlier ones. The multiplicities were 40, 32, 2, 2 and 1.
  - A backtracking search for the $`w_m`$ under the constraints $`\langle w_m\rho(b),w_n\rangle=\langle v_mb,v_n\rangle`$ succeeded after 10 nodes.
  - The certificate checks only the result.
- **Reading.** $`W`$ on the quaternionic Leech lattice and the three-cycle $`(i_4\,i_5\,i_6)`$ of $`2{\cdot}A_7`$ on the octonionic one are the same automorphism of $`\Lambda_{24}`$, carried by an explicit map. Registry 12 now has an octonionic form that Registry 53 and Computation 23.0.1 could not reach with single products.
- **Not settled.** With this $`\varphi`$, $`\varphi^{-1}\tau\varphi`$ commutes with right multiplication by $`\mathcal H`$ but is not a left unit multiplication of $`\Lambda_{\mathbb H}`$ (Open 56.12(2)). *Closed by 57.4: it is a diagonal left multiplication by conjugates of $`\omega`$, and $`\varphi'=\varphi\circ D`$ turns it into $`L_\omega`$.*
- **Grade.** Computation, exact (certificate C3). New as far as we know.

### Part D. Corrections and review

**Correction 56.9 (Registry 51, its closing sentence).** Master 11 concludes that quaternionic structure "cannot be retrofitted onto the binary coordinates; it requires the native octavian coordinates".
- **Not the octavian coordinates.** No slotwise unit multiplication acts on $`\Lambda_{\mathbb O}`$ (Registry 53, Computation 23.0.1). The Hurwitz order acts there only through $`2{\cdot}A_4\subset2{\cdot}A_7`$ (56.7, 56.8).
- **The Hurwitz coordinates do.** Quaternionic structure is native to Hurwitz coordinates $`\mathcal H^6`$, where both one-sided unit actions hold (56.1–56.4).
- **MOG coordinates.** Conway–Sloane (1983, §2.6) give a MOG-based model in which the Leech lattice is a two-sided Hurwitz module (Cited; their map was not checked here). Registry 51's test covered the 384 uniform signed-unit row assignments only, so its conclusion is wider than its test.
- **Status.** The refutation as tested stands; the conclusion is replaced by the three points above.

**Review 56.11 (literature check, 2 December 2026).** A literature report was obtained on 56.1–56.8 and on the Hashimoto item of Supplement 51. Verdicts:

| Item | Verdict | Source |
|---|---|---|
| Two-sided unit closure (56.4) | Known | Conway–Sloane, *Trans. AMS* 280 (1983), §2.6, p. 469 |
| Exactly 288; conjugation fails (56.4) | Not found; withdrawn as new (57.1.1) | — |
| The three-code filtration (56.2) | Hexacode use known; the chain not found | Wilson 1982 not read; Bachoc, *JCTA* 78 (1997) seen as a snippet only |
| $`W`$ and $`6{\cdot}\mathrm{Suz}`$ (56.3) | Known in substance; see 56.10 | Wilson 2011 §5; Conway–Sloane 1983, pp. 468, 472 |
| Uniqueness of the Hurwitz structure on $`\Lambda_{24}`$ | Known (secondary chain) | Nebe–Sloane catalogue, citing Bachoc–Nebe, *Exp. Math.* 6 (1997), and Quebbemann |
| $`\Lambda_{24}`$ as a trace of $`P_b\otimes_{\mathbb Z[\alpha]}P_c`$ | Known | Nebe, Oberwolfach 2012 slides; Nebe, *Crelle* 673 (2012), Remark 2.7 (already 35.1) |
| Letters $`i_0,\dots,i_6`$; one line and one triangle example (56.6) | Partially known | Wilson 2011, §§2, 4, 5 |
| The 70 = 56 + 14 classification (56.6) | Not found | — |
| $`E_8`$ free over $`\mathcal H\otimes\mathbb Z[\alpha]`$ or over $`\mathcal O_K`$ (56.7) | Not found | Kirschmer habilitation, Elkies–Gross not read |
| Supplement 51: $`O_0(\Omega_7)=7{:}3`$ and $`\lvert O(\Omega_7)\rvert=14112`$ | Implied, not printed | Hashimoto, *Nagoya Math. J.* 206 (2012), Table 10.2 (#8, #33), Cor. 4.3, Thm. 5.1 |

- **For Supplement 51.** Hashimoto's tables give $`O_0(\Omega_7)\cong7{:}3`$, and his Theorem 5.1 gives $`|O(\Omega_7)|=21\cdot|O_3(\mathbb F_7)|=21\cdot672=14112`$. Neither number is printed as such. Computation 51.2 agrees with both. Its grade stays Computation, now with that derivation as a cross-check. The coinvariant lattice of a symplectic $`7{:}3`$ being $`\Omega_7`$ (51.3(2)) is implied by his Corollary 4.3.
- **Not read in full** by the report: Wilson 1982, SPLAG, the ATLAS, Bachoc 1997, Bachoc–Nebe 1997, Elkies–Gross 1996, Kirschmer's habilitation. Verdicts resting on them are marked.

**Open 56.12.**
1. Read Wilson (1982) for 56.2, and Kirschmer's habilitation (Ch. 8–9) and Elkies–Gross (1996) for 56.7.
2. Identify $`\varphi^{-1}\tau\varphi`$. It is an $`\mathcal H`$-linear automorphism of $`\Lambda_{\mathbb H}`$ of order 3 without fixed vectors. Is it conjugate, under maps commuting with right multiplication, to a left unit multiplication? *Closed by 57.4: yes.*
3. Write the form of $`E_8`$ on the free generator of 56.7 as a trace form on $`\mathcal H\otimes\mathbb Z[\alpha]`$. *Closed by 57.3.*

### Grade and scope
- **Grades.**
  - 56.1, 56.2, 56.4, 56.5, 56.6, 56.7 and 56.8 are Computations, exact.
  - 56.3 is a Proposition; its class identification is Cited.
  - 56.9 is a Correction to Registry 51, and 56.10 a convention note.
  - Review 56.11 is a review. Open 56.12 is open.
- **New here, as far as we know:**
  - the exact slotwise stabilizer, 288 of 1152 (56.4) — a coordinate count, Correction 57.1.1;
  - the three-code filtration of $`\Lambda_{\mathbb H}`$ with Registry 45's hexacode in the middle (56.2), pending Wilson 1982;
  - the line/triangle classification of the 70 $`\Phi_6`$-elements of $`2{\cdot}A_7`$ (56.6);
  - $`E_8`$ free of rank 1 over $`\mathcal H\otimes\mathbb Z[s]`$ and of rank 2 over $`\mathcal O_{\mathbb Q(\sqrt{-3},\sqrt{-7})}`$ (56.7);
  - the explicit isometry $`\varphi`$ carrying $`W`$ to $`(i_4\,i_5\,i_6)`$ (56.8).
- **Not new.**
  - Wilson's lattice and its $`2{\cdot}G_2(4)`$; two-sided closure.
  - The complex Leech lattice and $`6{\cdot}\mathrm{Suz}`$; the four classes of order 3 in $`\mathrm{Co}_0`$.
  - $`\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)`$ of order 5040.
  - Uniqueness of the Hurwitz structure; $`\Lambda_{24}=\mathop{\mathrm{Tr}}\nolimits (P_b\otimes P_c)`$.
  - The 5040 here is $`2\lvert A_7\rvert=7!`$, arithmetic; no link to Brocard's $`7!`$ is claimed, as in 49.2.
- **For the framework.**
  - The quaternionic and octonionic tracks are one picture. Registry 12's $`W`$ is a Hurwitz scalar of $`\Lambda_{24}`$.
  - On $`\Lambda_{\mathbb O}`$ the Hurwitz order sits inside $`2{\cdot}A_7=\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)`$, one copy for each 4-set of imaginary units.
  - The explicit $`\varphi`$ translates between the two.

**Floor, 2 December 2026 (quaternions).** The quaternion side is built and certified (33 checks). Registry 51's conclusion is corrected, and the Hashimoto item of Supplement 51 is closed as implied. Opens 56.12(1)–(3) are added. Opens 29.5, 31.5, 36.8 (second half), 39.11(1), 40.6(2), 41.5(1)–(3) and 50.6(1) are unchanged.

---

## 57. Supplement, 3 December 2026: the four "new as far as we know" items of Supplement 56, examined

D. F. asked to examine the four items Supplement 56 marked new as far as we know: the count 288, the 56/14 classification, $`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$, and the explicit isometry. Everything below is exact arithmetic unless marked Cited. In short:
- **The 288 is a count in Basak's coordinates (Correction 57.1.1).** Allow a sign pattern and a permutation of the six slots, and every one of the 1152 elements of $`W(F_4)`$ is the slot action of a monomial automorphism of $`\Lambda_{\mathbb H}`$. Conjugation needs one sign flip. The slot permutations form $`\mathrm{PGL}_2(5)`$ on $`\mathbb P^1(\mathbb F_5)`$ (57.1).
- **The 56/14 split is a theorem.** Each oval carries a Hurwitz order acting on the quaternion subalgebra of its complementary line by left multiplication; a line's own 3-cycle commutes with it and so acts on the right (57.2).
- **$`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$, written as a trace form.** The form is $`\mathop{\mathrm{Tr}}\nolimits _{K/\mathbb Q}\mathop{\mathrm{trd}}\nolimits (c\,x\,y^*)`$ for an explicit Hermitian $`c`$ with $`\mathop{\mathrm{nrd}}\nolimits (c)=1/14`$, and the Hermitian group is cyclic of order 6 (57.3). This closes Open 56.12(3).
- **The dictionary made two-sided.** $`\varphi^{-1}\tau\varphi`$ is a diagonal left multiplication by conjugates of $`\omega`$, and an explicit diagonal automorphism turns it into $`L_\omega`$. Under the new $`\varphi'`$, the octonion $`s`$ becomes a block matrix of Eisenstein units (57.4). This closes Open 56.12(2).
- **Novelty re-graded** item by item (57.5).

Certificate: `scripts/quaternionic_leech.py`, now 46 checks (Part D adds 13), about 3 to 4 minutes. Three new planted copies (`PLANT=5` the old reading that conjugation fails in every sign pattern, `PLANT=6` a wrong trace-form constant, `PLANT=7` the diagonal automorphism with $`k`$ in place of $`j`$) each exit 1, as do `PLANT=1`–`4`.

### Part A. The count 288

**Setting.** The slots $`(v_\infty,v_0,v_1,v_2,v_3,v_4)`$ are labelled by $`\mathbb P^1(\mathbb F_5)=\{\infty,0,1,2,3,4\}`$. Let $`\theta`$ be an automorphism of $`\mathcal H`$, applied in every slot, and let $`P`$ be a signed permutation of the slots. Write $`\sigma(x)=(1+i)x(1+i)^{-1}`$, an orientation-preserving automorphism of $`\mathcal H`$ not of the form $`x\mapsto axb`$; $`\sigma(i)=i`$, $`\sigma(j)=k`$.

**Computation 57.1 (monomial automorphisms of $`\Lambda_{\mathbb H}`$).**
1. **Counts.** For each $`\theta\in\{\mathrm{id},\ x\mapsto\bar x,\ \sigma,\ \sigma\circ\bar{\ }\}`$, exactly 1920 signed slot permutations $`P`$ make $`v\mapsto P(\theta(v))`$ an automorphism of $`\Lambda_{\mathbb H}`$: 60 permutations, each with 32 sign patterns.
2. **The permutations.** They are $`\mathrm{PSL}_2(5)`$, acting on $`\mathbb P^1(\mathbb F_5)`$, for $`\theta=\mathrm{id}`$ and $`\theta=\bar{\ }`$. They are the other coset $`\mathrm{PGL}_2(5)\setminus\mathrm{PSL}_2(5)`$ for $`\theta=\sigma`$ and $`\theta=\sigma\circ\bar{\ }`$.
3. **Conjugation.** $`(v_\infty,\dots,v_4)\mapsto(\bar v_\infty,\bar v_0,\bar v_1,\bar v_2,\bar v_3,-\bar v_4)`$ is an automorphism. No permutation is needed, only one sign.
4. **A $`\sigma`$-semilinear automorphism.** $`g(v)=(\sigma v_\infty,\ \sigma v_0,\ \sigma v_3,\ \sigma v_1,\ \sigma v_4,\ -\sigma v_2)`$ is an automorphism with $`g(xh)=g(x)\,\sigma(h)`$ for all $`h\in\mathcal H`$. Its slot permutation is $`x\mapsto2x`$ on $`\mathbb P^1(\mathbb F_5)`$; 2 is a non-square mod 5.
5. **All of $`W(F_4)`$.** Composing with the 288 maps $`x\mapsto axb`$, which preserve $`\Lambda_{\mathbb H}`$ slotwise (56.4), every one of the $`1152=4\cdot288`$ elements of $`W(F_4)`$ is the slot action of some monomial automorphism.
6. **Non-uniform units.** Diagonal automorphisms with different units in different slots also exist, for example $`\mathop{\mathrm{diag}}\nolimits (L_i,L_i,1,L_j,L_j,1)`$ (57.4).

- **Grade.** Computation, exact (certificate D1: all $`4\cdot720\cdot32`$ candidates tested, up to the global sign).
- **Reading.**
  - $`g`$ realizes the outer $`.2`$ of $`(2{\cdot}A_4\circ2{\cdot}G_2(4)).2`$, the normalizer of the Hurwitz structure (Cited: the maximal subgroup $`(A_4\times G_2(4)){:}2`$ of $`\mathrm{Co}_1`$, ATLAS), by an explicit monomial map.
  - The conjugation-type automorphism of item 3 sends right multiplication by $`h`$ to left multiplication by $`\bar h`$. So it conjugates the right-linear $`2{\cdot}G_2(4)`$ to the left-linear one: the two groups of Note 56.10 are conjugate in $`\mathrm{Co}_0`$ by an explicit signed conjugation.
  - The $`\mathrm{PSL}_2(5)`$ here comes from labelling the slots by $`\mathbb P^1(\mathbb F_5)`$, which Wilson and Basak do. No link to the Brocard solution $`m=5`$ is claimed (58.5).

**Correction 57.1.1 (to Computation 56.4 and Review 56.11).** 56.4 is true as written: among maps that act the same way in every slot, with no sign change and no slot permutation, exactly the 288 maps $`x\mapsto axb`$ preserve $`\Lambda_{\mathbb H}`$. Its last sentence, "Conjugation $`x\mapsto\bar x`$ does not, and no element of determinant $`-1`$ does", holds only in that sense; with one sign flip conjugation preserves $`\Lambda_{\mathbb H}`$ (57.1(3)). The count is a property of the coordinates, not of the lattice. The mark "new as far as we know" on "exactly 288; conjugation fails" is withdrawn.

### Part B. The 56/14 split

**Theorem 57.2 (the line/triangle rule).** Let $`2{\cdot}A_7=\mathrm{Aut}_{\mathbb Z[s]}(L)`$ act on the letters $`0,\dots,6`$ as in 56.6. For a 4-set $`C`$ of letters let $`G_C`$ be the group generated by the 3-cycle elements $`T`$ whose 3-sets lie in $`C`$.
1. **The 35 groups.** $`|G_C|=24`$ for every $`C`$. The $`\mathrm{SL}_2(3)`$ subgroups of $`2{\cdot}A_7`$ whose elements of order 3 fix no vector are exactly the 35 groups $`G_C`$, and $`2{\cdot}A_7`$ permutes them transitively.
2. **Ovals.** Let $`O`$ be an oval, the complement of a line $`\ell`$, and $`\mathcal H_O`$ the integral span of $`G_O`$, a Hurwitz order (56.7(3)). Then $`\{h(1):h\in\mathcal H_O\}`$ is a Hurwitz order in the quaternion subalgebra $`Q_\ell=\langle1,i_a,i_b,i_c\rangle`$, $`h\mapsto h(1)`$ is a ring anti-isomorphism, and every $`h\in\mathcal H_O`$ acts on $`Q_\ell`$ as left multiplication by $`h(1)`$.
3. **The other 28 four-sets** (a line plus a point). The span of the $`h(1)`$ is 4-dimensional but not closed under multiplication, and $`G_C`$ does not act on it by left multiplication.
4. **Lines.** The 3-cycle element $`\tau_\ell`$ of a line commutes with $`\mathcal H_{O}`$ for the complementary oval $`O`$, maps 1 into $`Q_\ell`$, and acts on $`Q_\ell`$ as $`x\mapsto x\,\tau_\ell(1)`$.
5. **The rule.** A triangle $`\Delta`$ misses exactly one line $`\ell'`$, so $`\Delta\subset O_{\ell'}`$, and its 3-cycle, a unit of $`\mathcal H_{O_{\ell'}}`$, acts on $`Q_{\ell'}`$ by left multiplication. Hence the 70 $`\Phi_6`$-elements split as $`28\times2=56`$ left and $`7\times2=14`$ right, as in 56.6.

*Proof.* Items 1–3 and the facts "$`\tau_\ell`$ commutes with $`\mathcal H_O`$" and "$`\tau_\ell(1)\in Q_\ell`$" in item 4 are exact computations (certificate D2: all 35 four-sets, all 7 lines). In item 4, write $`u=h(1)`$ for $`h\in\mathcal H_O`$. Then $`\tau_\ell(u)=\tau_\ell h(1)=h\,\tau_\ell(1)=u\,\tau_\ell(1)`$ by item 2, since $`\tau_\ell(1)\in Q_\ell`$. The $`u`$ span $`Q_\ell`$, so $`\tau_\ell`$ is right multiplication by $`\tau_\ell(1)`$ there. In item 5, the lines through at least one point of a triangle number $`3\cdot3-3=6`$ of the 7, so exactly one misses it. □

- **Grade.** Theorem; items 1–3 and the two facts in item 4 are exact computations (certificate D2). Computation 56.6 becomes its corollary.
- **Census, for the record** (exploration, not certified). $`2{\cdot}A_7`$ has 210 subgroups $`\mathrm{SL}_2(3)`$: the 35 above and 175 whose elements of order 3 have trace 2. It also has 35 subgroups $`Q_8\times C_3`$, the $`Q_8`$ of a 4-set with the 3-cycle on the complementary three letters.
- **Credit.** Not found in print (56.11). New as far as we know, now with a proof.

### Part C. $`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$

**Setting.** $`K=\mathbb Q(\sqrt{-7})`$, $`\alpha=s`$ acting as $`R_s`$, $`\sqrt{-7}=2s+1`$. $`B=(-1,-1)_{\mathbb Q}`$, $`A=\mathcal H\otimes\mathbb Z[\alpha]`$ with basis $`\{1,\rho(i),\rho(j),\rho(q_H)\}\otimes\{1,R_s\}`$ as in 56.7, and $`\rho(k)=\rho(i)\rho(j)`$. The involution $`x\mapsto x^*`$ is quaternion conjugation together with complex conjugation; on $`\mathrm{End}(L)`$ it is the transpose. $`T(x)=\mathop{\mathrm{Tr}}\nolimits _{K/\mathbb Q}\mathop{\mathrm{trd}}\nolimits (x)`$, which is half the trace of $`x`$ on $`L`$.

**Proposition 57.3 (the trace form).**
1. **A maximal order.** $`A`$ is a maximal order of $`B\otimes K`$, which is ramified exactly at the two primes of $`K`$ over 2.
2. **The form.** At the free generator $`v=(-1,0,0,-1,0,0,0,0)`$ of 56.7(4), for all $`x,y\in A`$,
```math
b(vx,vy)=T(c\,x\,y^*),\qquad c=\tfrac12+\sqrt{-7}\,w,\qquad w=-\tfrac1{14}\bigl(2\rho(j)+\rho(k)\bigr).
```
   $`c^*=c`$, $`T(c)=2`$, $`\mathop{\mathrm{nrd}}\nolimits (w)=5/196`$, $`\mathop{\mathrm{nrd}}\nolimits (c)=\tfrac14-7\cdot\tfrac5{196}=\tfrac1{14}`$, and $`cA=A^{\#}`$, the dual of $`A`$ under $`T(xy^*)`$.
3. **$`c`$ cannot be central.** The form $`T(xy^*)`$ on $`A`$ is the tensor product of $`\mathop{\mathrm{trd}}\nolimits (x\bar y)`$ on $`\mathcal H`$ (determinant 4) and $`\mathop{\mathrm{Tr}}\nolimits (x\bar y)`$ on $`\mathbb Z[\alpha]`$ (determinant 7), so its determinant is $`4^2\cdot7^4=38416`$. Unimodularity forces $`\mathop{\mathrm{nrd}}\nolimits (c)^4=1/38416`$, so $`\mathop{\mathrm{nrd}}\nolimits (c)=1/14`$. A Hermitian central $`c`$ lies in $`\mathbb Q`$ and would need $`c^2=1/14`$.
4. **The Hermitian group.** The centralizer of $`G_{\{2,4,5,6\}}`$ in $`\mathrm{Aut}_{\mathbb Z[s]}(L)`$ is $`\{\pm1,\pm\tau,\pm\tau^2\}`$, cyclic of order 6, with $`\tau`$ the 3-cycle element of the complementary line $`\{0,1,3\}`$. So $`E_8`$ is a module over $`\mathbb Z[\tau]\otimes A\cong\mathbb Z[\omega]\otimes\mathcal H\otimes\mathbb Z[\alpha]`$, in agreement with 56.7(5).
5. **Uniqueness up to $`2{\cdot}A_7`$.** There are 35 such structures, one for each 4-set, permuted transitively (57.2(1)).

*Proof of 1.* $`-7\equiv1\pmod8`$, so 2 splits in $`K`$, and $`B\otimes K_{\mathfrak q}=B\otimes\mathbb Q_2`$ is a division algebra at both primes $`\mathfrak q`$ over 2. At odd $`p`$, $`\mathcal H\otimes\mathbb Z_p\cong M_2(\mathbb Z_p)`$. So the discriminant of $`A`$ over $`\mathbb Z[\alpha]`$ is $`2\,\mathbb Z[\alpha]`$, the product of the two ramified primes, which is the discriminant of a maximal order. Items 2 and 4 are exact (certificate D3); item 3 is the computation shown. □

- **Grade.** Proposition: items 1 and 3 proved, items 2 and 4 exact computations (certificate D3). Closes Open 56.12(3).
- **Credit.** Existence is a few lines from $`2{\cdot}A_7=\mathrm{Aut}_{\mathbb Z[\alpha]}(E_8)`$ (Cited, 56.7), and is probably folklore. The nearest printed analogue found: Nebe, "The unreasonable effectiveness of the tensor product" (arXiv:1201.1832, §4), a Hermitian Leech lattice over $`\mathbb Q(\sqrt{-11})`$ with automorphism group $`2{\cdot}G_2(4)`$ and endomorphism algebra the maximal order of $`\mathbb Q_{\infty,2}`$ (Cited, read 3 December 2026). The explicit $`c`$ and the group of order 6 were not found; explicit form new as far as we know.

### Part D. The dictionary made two-sided

**Computation 57.4 ($`\varphi^{-1}\tau\varphi`$, and $`\varphi'`$).** $`\varphi`$ is the isometry of 56.8; $`\tau`$ acts on $`\Lambda_{\mathbb O}`$ diagonally; slots are ordered $`(\infty,0,1,2,3,4)`$.
1. **$`\varphi^{-1}\tau\varphi`$.** It is left multiplication by $`\mathop{\mathrm{diag}}\nolimits (i\omega i^{-1},\ i\omega i^{-1},\ \omega,\ j\omega j^{-1},\ j\omega j^{-1},\ \omega)`$. All six entries are conjugate to $`\omega`$ in the unit group.
2. **The conjugator.** $`D=\mathop{\mathrm{diag}}\nolimits (L_i,L_i,1,L_j,L_j,1)`$ is an automorphism of $`\Lambda_{\mathbb H}`$. Of the $`6^6`$ diagonal maps $`\mathop{\mathrm{diag}}\nolimits (L_{g_a})`$ with $`g_a\omega g_a^{-1}`$ equal to the entries in item 1, exactly 96 are automorphisms.
3. **$`\varphi'=\varphi\circ D`$.** $`\varphi'(\omega x)=\tau\,\varphi'(x)`$ and $`\varphi'(xh)=\varphi'(x)\rho(h)`$ for all $`h\in\mathcal H`$. So left $`\omega`$ corresponds to $`\tau`$ and right $`\mathcal H`$ to $`\rho(\mathcal H)`$. This answers Open 56.12(2): yes.
4. **The octonion $`s`$ in Hurwitz coordinates.** $`\varphi'^{-1}R_s\varphi'`$ is left multiplication by the block matrix $`S=S_{\infty0}\oplus S_{13}\oplus S_{24}`$ on the slot pairs $`(\infty,0)`$, $`(1,3)`$, $`(2,4)`$, with rows indexing the output slot:
```math
S_{\infty0}=S_{24}=\begin{pmatrix}\bar\omega&-\omega\\ \bar\omega&\omega\end{pmatrix},\qquad
S_{13}=\begin{pmatrix}\omega&\bar\omega\\ -\omega&\bar\omega\end{pmatrix}.
```
   Each block has trace $`-1`$ and determinant 2, and $`S^2+S+2=0`$. All entries are Eisenstein units.

- **Reading.** In Basak's coordinates the Leech lattice is a module over $`\mathbb Z[\omega]\otimes\mathbb Z[\alpha]\otimes\mathcal H`$: $`\omega`$ acts on the left in every slot, $`\alpha`$ as the block matrix $`S`$, and $`\mathcal H`$ on the right.
- **How it was found** (exploration). $`\varphi^{-1}\tau\varphi`$ was computed from $`\varphi`$ directly, and $`D`$ read off its diagonal. A blind search over three generators of $`\mathbb Z[\omega]\otimes\mathcal H`$ was started first and stopped once the direct route worked.
- **Grade.** Computation, exact (certificate D4). Existence of some such $`\varphi'`$ follows from uniqueness of the Hurwitz structure (Cited, 56.11). The explicit $`\varphi`$, $`\varphi'`$ and $`S`$ are new as far as we know.

### Part E. Novelty, re-graded

**Review 57.5.**

| Item of 56 marked new | Status now |
|---|---|
| Exactly 288; conjugation fails (56.4) | Correction 57.1.1: a coordinate count; conjugation works with one sign flip. Withdrawn as new; 57.1 enters the Highlights instead |
| The 70 = 56 + 14 classification (56.6) | Theorem 57.2, with proof. New as far as we know |
| $`E_8`$ over $`\mathcal H\otimes\mathbb Z[\alpha]`$ (56.7) | Proposition 57.3. Existence probably folklore; the explicit $`c`$ and the group of order 6 new as far as we know |
| The isometry $`\varphi`$ (56.8) | Computation 57.4. Existence follows from uniqueness; the explicit $`\varphi'`$ and $`S`$ new as far as we know |

**Open 57.6.**
1. Carried from 56.12(1): read Wilson (1982), Kirschmer's habilitation (Ch. 8–9) and Elkies–Gross (1996).
2. Identify the structure of 57.4 over the integers of $`\mathbb Q(\sqrt{-3},\sqrt{-7})`$ on $`\Lambda_{24}`$: its automorphism group, the centralizer of $`\langle L_\omega,S\rangle`$ in $`\mathrm{Co}_0`$.
3. The full monomial automorphism group of $`\Lambda_{\mathbb H}`$ in Basak's coordinates, with non-uniform units: its order and structure.

### Grade and scope
- **Grades.** 57.1 Computation; 57.1.1 Correction to 56.4; 57.2 Theorem; 57.3 Proposition; 57.4 Computation; 57.5 review; 57.6 open.
- **Opens closed.** 56.12(2) by 57.4; 56.12(3) by 57.3. 56.12(1) carried as 57.6(1).
- **Not new.** $`\mathrm{PGL}_2(5)`$ acting on $`\mathbb P^1(\mathbb F_5)`$; the normalizer $`(A_4\times G_2(4)){:}2`$ in $`\mathrm{Co}_1`$; maximal orders of $`B\otimes K`$.

**Floor, 3 December 2026 (quaternions, second pass).** The four items of 56 are examined and re-graded; the certificate has 46 checks, all passing, and seven planted copies, all failing. Opens 56.12(2) and (3) are closed. Opens 29.5, 31.5, 36.8 (second half), 39.11(1), 40.6(2), 41.5(1)–(3), 50.6(1) and 57.6(1)–(3) are open.

---

## 58. Supplement, 3 December 2026: the prime word in the modular group

D. F. brought a side project: a visualizer engine that walks $`n=1,2,\dots`$ and treats prime steps differently. A parallel session audited the engine and proposed reading it in the modular group. This supplement checks that audit, tests whether 71, 5040 or 24 play any role, and ties the result to the twin-admissible box (Registries 14–15), the twin splitting law (Registry 90) and the Hardy–Littlewood conjecture. In short:
- **The engine** (58.1). Its $`+`$ mode has a closed form; its flip does nothing in $`\times/\div`$ mode; one reported census is corrected.
- **The prime word** (58.2). With $`B=1`$, a prime step is $`S:x\mapsto-1/x`$ and any other step is $`T:x\mapsto x+1`$. Between primes with gap $`g`$ the state moves by $`ST^{g-1}`$. Gap 1 gives $`S`$ (order 2), gap 2 gives $`ST`$ (order 3), gaps $`\ge4`$ are hyperbolic.
- **Twins are where the relations fire** (58.3). The pile-ups that would collapse the word have a full axis in the twin-admissible box. Each twin gap is absorbed into its neighbours by $`(ST)^3=1`$, and the extra absorptions are exactly the prime quadruplets, quintuplets and sextuplets.
- **A boundary point** (58.4). The backward limit $`\xi=0.72954836537051\ldots`$ has a continued fraction read off the reduced gap list.
- **71, 5040 and 24** (58.5). They were inputs to the engine, not outputs (Refuted). Brocard gives the honest bridge: modulo $`m=5,11,71`$ the vector state space has $`4!,5!,7!`$ elements. The word does not notice it.
- **Hardy–Littlewood** (58.6). With the box constants, the constellation counts and the absorption count agree with prediction to $`10^8`$.

Certificate: `scripts/prime_word_psl2z.py` (standard library; exact for every promoted claim; 22 checks; about 20 seconds). Three planted copies (`PLANT=1` a wrong absorption rule, `PLANT=2` the step $`n=1`$ read as prime and 18 merges expected, `PLANT=3` 71 recorded as an outlier) each exit 1.

### 58.1 The engine

**Computation 58.1 (audit of the engine).** $`B`$ is the engine's scale; a normal step adds or multiplies by $`n/B`$; a flipped step uses $`B/n`$ instead.
1. **$`\times/\div`$ mode.** Dividing by $`B/n`$ equals multiplying by $`n/B`$, so the flipped and normal paths agree at every step, for every $`B`$ and every trigger. The engine's "symmetry" note is this identity. (Identity.)
2. **$`+`$ mode.** A flipped step changes the result by $`-(n/B+B/n)`$. With the prime trigger,
```math
\Delta_N=-\frac1B\sum_{p\le N}p\;-\;B\sum_{p\le N}\frac1p .
```
   At $`B=71`$, $`N=24`$ this is $`-107.8343`$. The second sum is Mertens'; the first grows like $`N^2/(2\log N)`$, so the flipped path at $`B=71`$, started at 1, turns negative and returns to $`\ge0`$ at $`n=154`$ (at $`n=155`$ from 0).
3. **A prime $`B`$.** $`n/B+B/n\ge2`$, with equality only at $`n=B`$. So a prime $`B`$ matters at one step; otherwise $`B`$ sets the scale. Over $`60\le B\le80`$ the return point divided by $`B`$ runs smoothly between 2.145 and 2.188; $`B=71`$ gives 2.169 (exploration).
4. **Mode 3.** The audit described mode 3 two ways: "flips everything except multiples of $`B`$" and "fires exactly when $`n/\gcd(n,B)`$ is prime". These disagree. The second rule fires 3213 times per period at $`B=5040`$, not the 3220 reported. By firing rate, 5040 ranks 36th among $`B\le12000`$; 120 is first, then 360, 240, 180. *Correction 58.1.1.*
5. **Steps of $`1/B`$.** $`z\mapsto z+1/B`$ and $`z\mapsto-1/z`$ generate the Hecke group $`G(1/B)`$. For $`\lambda<2`$, $`G(\lambda)`$ is discrete only at $`\lambda=2\cos(\pi/q)\ge1`$ (Hecke, Cited), so not for $`B\ge2`$. Keep $`B=1`$.
6. **Interface bugs** reported by the audit (Step Shift column cumulative; values below $`10^{-9}`$ rounded to 0; a floating symmetry test; a parser crash on `1e3`) were not re-checked here; the code was not available. Logged.

- **Grade.** Identities (1, 3, 5) and Computation (2, 4), exact (certificate 58.1).

### 58.2 The prime word

**Proposition 58.2.** Take $`B=1`$, the projective state $`(p:q)`$, $`T=\begin{pmatrix}1&1\\0&1\end{pmatrix}`$ at a step $`n`$ that is not prime (including $`n=1`$), and $`S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}`$ at a prime step.
1. **Letters.** Between consecutive primes with gap $`g`$, the state moves by $`A_g=ST^{g-1}=\begin{pmatrix}0&-1\\1&g-1\end{pmatrix}`$, that is $`x\mapsto-1/(x+g-1)`$. Its trace is $`g-1`$.
2. **Types.** Gap 1 (only $`2\to3`$) gives $`S`$, of order 2 in $`\mathrm{PSL}_2(\mathbb Z)`$, the rotation about $`i`$. Gap 2 gives $`ST:z\mapsto-1/(z+1)`$, of order 3, the rotation about its fixed point $`\omega=e^{2\pi i/3}`$. Gaps $`g\ge4`$ give hyperbolic elements. $`S`$ and $`ST`$ generate $`\mathrm{PSL}_2(\mathbb Z)\cong C_2*C_3`$.
3. **Start.** The steps $`n=2,3`$ cancel ($`S^2=-I`$). From the state 1 the state first reaches $`\infty`$ at $`n=17`$, so plain fractions fail and projective coordinates are needed.
4. **Twin absorption.** $`ST^b\cdot ST\cdot ST^a=\pm\,ST^{b-1}\cdot ST^{a-1}`$, from $`(ST)^3=\pm I`$. In the notation of minus continued fractions, $`[[a_1,a_2,\dots]]=a_1-1/(a_2-1/(\cdots))`$, with entries $`a=g-1`$:
```math
[[\dots,b,1,a,\dots]]=[[\dots,b-1,a-1,\dots]],\qquad [[\dots,b,0,a,\dots]]=[[\dots,b+a,\dots]].
```

- **Grade.** Proposition, proved by the matrix identities; items 3 and 4 also checked exactly (certificate 58.2).
- **What the word adds.** It is written letter by letter from the gap list, so on its own it is a re-encoding. What is new are its relations (58.3) and the limit point of its backward products (58.4); both are functions of the gaps.

### 58.3 Reduction and prime constellations

**Theorem 58.3.1 (blocked pile-ups are full axes of the box).**
1. Two gap-1 letters in a row need $`n,n+1,n+2`$ prime. The pattern $`\{0,1,2\}`$ fills the mod-2 axis, so its admissible set is empty for every even modulus.
2. Two twin letters in a row need $`p,p+2,p+4`$ prime. The pattern $`\{0,2,4\}`$ fills the mod-3 axis; this happens only at $`3,5,7`$.
3. So neither $`S^2`$ nor $`(ST)^3`$ ever collapses a run of letters past the start. Registry 90's Eisenstein half (the lower twin is $`\equiv2\pmod3`$) is the same mod-3 axis with one admissible tick, $`A_{\{0,2\}}(3)=\{2\}`$.

*Proof.* Lemma 1.2 of the twin-box note (Registries 14–15): the axis at $`p`$ has length $`p^{a-1}(p-\nu_p(H))`$, which is 0 when $`H`$ meets every class mod $`p`$. □

**Computation 58.3.2 (the reduction below $`10^7`$).** Reduce the word for the gaps from $`7\to11`$ on by the two rules of 58.2(4).
1. **Absorptions.** There are 58,978 twin gaps and 60,178 absorptions.
2. **The extras are constellations.** The 1,200 extra absorptions equal 898 quadruplets (gaps $`2,4,2`$) plus 161 and 159 quintuplets ($`4,2,4,2`$ and $`2,4,2,4`$) minus 18 sextuplets ($`4,2,4,2,4`$).
3. **Merges.** There are exactly 17 zero entries, hence 17 merges. They are exactly the 17 prime sextuplets that start above 7.
4. **After reduction** every interior entry is $`\ge2`$.
5. **An example.** The sextuplet $`97,101,103,107,109,113`$ fuses the gaps $`89\to97`$ and $`113\to127`$ into one reduced entry $`19=7+13-1`$.

- **Grade.** Computation, exact (certificate 58.3). Item 2 is an identity of counts below $`10^7`$; whether it holds for all $`x`$ is Open 58.7(4).

**Identity 58.3.3 (box counts on 5040).** By the product formula of Registry 14, $`\varphi_H(5040)`$ is: twin 360 ($`8\cdot3\cdot3\cdot5`$), quadruplet 72 ($`8\cdot3\cdot1\cdot3`$), each quintuplet 48 ($`8\cdot3\cdot1\cdot2`$), sextuplet 24 ($`8\cdot3\cdot1\cdot1`$); and 0 for $`\{0,1,2\}`$ and $`\{0,2,4\}`$. The 72 and 24 come from the mod-5 and mod-7 axes shrinking. They are not Registry 91's twin-pivot 72 or the Leech dimension 24.

### 58.4 The boundary point $`\xi`$

**Computation 58.4.1.** Let $`a_k=g_k-1`$ for the gaps from $`3\to5`$ on, so $`(a_k)=(1,1,3,1,3,1,3,5,1,5,\dots)`$, and $`\xi=\lim_K[[a_1,\dots,a_K]]`$.
1. $`\xi=0.72954836537051\ldots`$. The truncations at 200 and 400 terms agree to $`10^{-25}`$, whatever tail is appended.
2. Its regular continued fraction begins $`[0;1,2,1,2,3,3,1,2,1,2,2,2,1,1,1,3,1,17,\dots]`$. The 17 is the sextuplet of 58.3.2(5).

**Proposition 58.4.2 (the continued fraction from the gaps).** If $`[[c_1,c_2,\dots]]`$ has $`c_k\ge2`$ for $`k\ge2`$, its regular continued fraction is $`[c_1-1;\,1,\,c_2-2,\,1,\,c_3-2,\,\dots]`$, with each $`0`$ merged into its neighbours ($`[\dots,x,0,y,\dots]=[\dots,x+y,\dots]`$).

*Proof.* $`a-1/y=(a-1)+\cfrac1{1+\cfrac1{y-1}}`$, and $`y-1=[[c-1,\dots]]`$ when $`y=[[c,\dots]]`$. Induct. □

- **Use.** Fully reduce the gap word (58.3.2), then read the regular continued fraction of $`\xi`$ off it. Checked exactly on 78 tails (certificate 58.4).
- **Irrationality.** $`\xi`$ is irrational if the reduced entries are not eventually all 2. Gaps are unbounded and each reduction changes an entry by an amount bounded by the local constellation, which admissibility mod 3 and 5 limits. That is a sketch, not a proof (Open 58.7(1)).
- **Grade.** 58.4.1 Computation, exact (certificate 58.4); 58.4.2 Proposition (classical form).

### 58.5 The word mod $`m`$, and the numbers 71, 5040, 24

**Identity 58.5.1 (Brocard's bridge).** The solutions of $`n!+1=m^2`$ have $`m=5,11,71`$, all prime. So $`|\mathbb F_m^2\setminus0|=m^2-1=n!`$: the vector state of the word modulo $`m`$ has exactly $`4!=24`$, $`5!=120`$ or $`7!=5040`$ values, and $`|\mathrm{SL}_2(\mathbb F_{71})|=71\cdot7!`$. This is Brocard's equation restated.

**Computation 58.5.2 (the word mod $`m`$).** Run the word modulo $`m`$ from $`(1,1)`$ and record the state after each of the 664,579 prime steps below $`10^7`$. Every state is visited, and $`\chi^2`$ per degree of freedom (1 for uniform) is:

| $`m`$ | states | primes | random model |
|---|---|---|---|
| 5 | 24 | 0.802 | 1.013 |
| 7 | 48 | 0.873 | 0.755 |
| 11 | 120 | 0.992 | 1.000 |
| 13 | 168 | 1.086 | 1.046 |
| 67 | 4488 | 0.978 | 0.994 |
| **71** | **5040** | **0.990** | **0.976** |
| 73 | 5328 | 0.992 | 0.984 |
| 79 | 6240 | 1.027 | 1.022 |

The random model declares $`n\ge3`$ prime with probability $`1/\ln n`$ (seed 1). The word spreads evenly for every $`m`$; 71 is ordinary.

**Refuted 58.5.3 ("71, 5040 and 24 came out of the engine").** They were the engine's settings: $`B=71`$, $`N=24`$, and $`B=5040`$ for mode 3. The return point and the mode-3 rate are smooth in $`B`$ (58.1), and the word modulo 71 behaves like the word modulo 67 or 73 (58.5.2).

- **Cautions** (Logged). 5, 11 and 71 are all supersingular, which is not significant: 15 of the 20 primes up to 71 are. The modular group's own 24 (the $`\eta`$ multiplier is a 24th root of unity; $`\eta^{24}=\Delta`$) is the same for every word and every $`N`$. The $`\mathrm{PSL}_2(5)`$ of 57.1 comes from the coordinate labels.
- **Grade.** 58.5.1 Identity; 58.5.2 Computation (counts exact, $`\chi^2`$ recorded to three places); 58.5.3 Refuted.

### 58.6 Hardy–Littlewood with the box constants

**Computation 58.6.1.** For a pattern $`H`$ of size $`k`$, the Hardy–Littlewood constant is the product over all primes of the box's local factors, $`(1-\nu_p(H)/p)(1-1/p)^{-k}`$. The prediction for $`(x_1,x_2]`$ is that constant times $`\int_{x_1}^{x_2}dt/\log^kt`$.
1. **Constants.** 1.3203 (twins), 4.1512 (quadruplets), 10.1318 (each quintuplet), 17.2986 (sextuplets), matching the published values (Cited).
2. **Counts in $`(10^7,10^8]`$.**

| Pattern | Count | Count ÷ prediction |
|---|---|---|
| Twin | 381,332 | 0.999 |
| Quadruplet $`2,4,2`$ | 3,869 | 0.999 |
| Quintuplet $`2,4,2,4`$ | 537 | 0.999 |
| Quintuplet $`4,2,4,2`$ | 525 | 0.976 |
| Sextuplet | 64 | 1.223 |
| Extra absorptions (58.3.2) | 4,867 | 0.994 |

   The sextuplet excess is 1.6 standard deviations, ordinary for about 52 expected.
3. **Method note.** Count over intervals. Measured from 2, the integral over-weights small $`t`$ for dense patterns; sextuplets then come out at 0.07 and 0.24 of prediction below $`10^6`$ and $`10^7`$.
4. **The box ladder.** The constant truncated at the primes of $`N`$, $`\varphi_H(N)N^{k-1}/\varphi(N)^k`$, as a multiple of the true one:

| Pattern | 5040 | 55440 | 720720 | 12252240 |
|---|---|---|---|---|
| Twin | 1.035 | 1.025 | 1.018 | 1.014 |
| Quadruplet | 1.261 | 1.175 | 1.120 | 1.092 |
| Quintuplet | 1.507 | 1.324 | 1.215 | 1.162 |
| Sextuplet | 1.930 | 1.554 | 1.353 | 1.260 |

- **Reading.** The box's shape is exact at every level; its volume at 5040 stands in well only for twins. The denser the pattern, the more the primes from 11 on matter. This agrees with Proposition 4.1 of the twin-box note, where the truncated products decrease to $`2C_2`$.
- **Grade.** Computation: counts exact; constants and predictions floating, so recorded, not promoted (certificate 58.6).

**Open 58.7.**
1. Write the irrationality proof of $`\xi`$ (bound the reduction cascades by admissibility).
2. Compare the partial quotients of $`\xi`$ with the Gauss–Kuzmin law.
3. Extend 58.6 to $`10^9`$ with a segmented sieve; sextuplets would then number in the hundreds.
4. Prove that the extra absorptions equal quadruplets plus quintuplets minus sextuplets for all $`x`$, or find the first denser constellation that breaks it.

*Status after Supplement 59:* (1) closed by Theorem 59.3.1; (3) closed by Computation 59.4.1; (4) closed by Theorem 59.2.1; (2) carried as Open 59.7(3). The interface bugs of 58.1(6) are confirmed and fixed (Correction 59.0).

### Grade and scope
- **Grades.** 58.1 Identities and Computation, with Correction 58.1.1; 58.2 Proposition; 58.3.1 Theorem; 58.3.2 Computation; 58.3.3 Identity; 58.4.1 Computation; 58.4.2 Proposition; 58.5.1 Identity; 58.5.2 Computation; 58.5.3 Refuted; 58.6.1 Computation; 58.7 open.
- **New here, as far as we know:** reading the twin-admissible box as the obstruction to collapsing the prime word in $`\mathrm{PSL}_2(\mathbb Z)`$, with the absorption count split by constellation type (58.3), and the boundary point $`\xi`$ with its continued fraction read off the reduced gaps (58.4). Both are statements about the gap list, and their rates are those Hardy–Littlewood predicts (58.6).
- **Not new.** $`\mathrm{PSL}_2(\mathbb Z)\cong C_2*C_3`$; minus continued fractions and their conversion; Hecke's discreteness criterion; the Hardy–Littlewood constants; Brocard's three solutions.

**Floor, 3 December 2026 (prime word).** The side project is filed with a 22-check certificate, all passing, and three planted copies, all failing. The claim that 71, 5040 and 24 came out of the engine is refuted. Opens 58.7(1)–(4) are added.

---

## 59. Supplement, 3 December 2026: the twin-admissible box closes three opens, and its second moment

D. F. asked to dig into the twin-admissible side of Supplement 58. This supplement closes Opens 58.7(1), (3) and (4), tests the walk of 58.2 against null models, and corrects Remark 4.2 of the twin-box note (Registries 14–15). It then derives the spread of twins over the box from the Hardy–Littlewood conjecture and tests it with no free parameters. In short:
- **The walk sees local constellations, and nothing new** (59.1). Its growth is $`2\sum\log(g-1)`$ to within 2.5%. The residual tracks the sizes of twin neighbours and the mod-5 constraint on quadruplets. A direct count finds both faster.
- **The reduction identity holds for every $`x`$** (59.2). Mod 3 and mod 5 leave nine short runs of gaps from $`\{2,4\}`$; every gap $`\ge6`$ is a wall that the reduction never collapses. Open 58.7(4) is closed.
- **$`\xi`$ is irrational** (59.3). The same bound keeps every reduced entry $`\ge2`$ and every gap $`\ge10`$ at $`\ge3`$. Open 58.7(1) is closed.
- **Hardy–Littlewood to $`10^9`$** (59.4). The sextuplet excess of 58.6 was noise. Open 58.7(3) is closed.
- **The box's first and second moments** (59.5). The mean occupancy is uniform, as the box note says. The spread is not: twins fill the box more evenly than random placement, and more so when $`q`$ is smooth. Correction 59.5.4 to Remark 4.2.
- **The twin variance law** (59.6). The spread is a sum of 4-tuple Hardy–Littlewood constants over $`h\equiv0\pmod q`$. At each $`p\mid q`$ those constants collapse onto the twin box's own axis. With no free parameters the prediction matches all ten moduli tested, at $`10^8`$ and $`10^9`$.

Certificate: `scripts/twin_box_variance.py` (standard library; exact for every promoted claim; 18 checks, about 20 seconds; `FULL=1` adds the $`10^9`$ counts, 19 checks, about 75 seconds). Three planted copies (`PLANT=1` a wrong absorption count for the run $`2,4,2`$, `PLANT=2` the mod-5 admissibility test switched off, `PLANT=3` the box's axis factors dropped from the variance prediction) each exit 1.

### 59.0 The engine's interface (closes 58.1(6))

The four interface bugs logged in 58.1(6) are confirmed in the engine's code and fixed in its published version: the Step Shift column was the running total; values below $`10^{-9}`$ were rounded to 0 (24!/71²⁴ ≈ 2.304e−21 read as 0); the symmetry note tested a float, not the exact difference; and `1e3` crashed the parser. A fifth: the base $`B`$ was capped at 2000, so the mode-3 setting at $`B=5040`$ could not be entered. With the cap raised, mode 3 at $`B=5040`$ fires 390 times in the first 500 steps. The page now carries an exact check of the closed form of 58.1(2) and the walk of 58.2. *Correction 59.0.*

### 59.1 The walk against null models

**Computation 59.1.1 (what the walk's residual detects).** Let $`R(N)=\log\|M_N\|^2-2\sum_{g\le N}\log(g-1)`$, the walk's growth minus its gap-size prediction (sum over gaps $`g>2`$). Compare the real gap list with re-orderings of it (200 runs each, $`N\le10^7`$).
1. **Size.** At $`10^6`$: $`\log\|M\|^2=314{,}670.6`$, prediction $`322{,}813.3`$, $`R=-8{,}142.7`$ ($`-2.5\%`$). Exact big-integer check at $`10^5`$ and $`10^6`$: $`\det M=1`$, and the float walk agrees to six decimals.
2. **Against shuffles.** The real $`R`$ is less negative than for gaps shuffled within blocks of 100: $`z=+9.6`$ at $`10^6`$, $`+35.3`$ at $`10^7`$. Blocks of 100 keep the slow growth of gaps, so the signal is local order.
3. **R is the weakest detector.** Same null, $`N=2\cdot10^4`$: forbidden mod-3 pairs $`z=-24`$, equal consecutive gaps $`-10.6`$, twin-neighbour size $`+7.9`$, lag-1 correlation $`-5.3`$, $`R`$ $`-1.9`$ (wrong sign). $`R`$ first passes $`z=3`$ near $`2\cdot10^5`$.
4. **Mechanism.** At $`10^6`$ the real and shuffled $`R`$ differ by $`+573`$; the twin-absorption part of the reduction (58.2(4)) accounts for $`+632`$, the rest for $`-59`$. So $`R`$ measures how large the gaps next to twins are.
5. **Beyond pairs.** Against a Markov-1 chain on gap values (adjacent-pair statistics kept), $`z`$ climbs from 0.2 at $`10^5`$ to $`+2.9`$ at $`10^7`$. A Markov-1 chain refit every 20,000 gaps gives $`+3.0`$, so drift in gap sizes is not the cause. A Markov-2 chain (triples kept) gives $`+0.5`$. The excess is the mod-5 constraint on triples: $`(2,4,2)`$ needs $`p\equiv1\pmod5`$ (one class; all 898 below $`10^7`$ comply) and occurs at 0.71 of the Markov-1 rate; $`(4,2,4)`$ has two classes and occurs at 1.31. Fewer $`(2,4,2)`$ means fewer second absorptions, hence the less negative $`R`$. Counting $`(2,4,2)`$ directly gives $`z=-9.7`$.

- **Reading.** The walk's statistics are those of local prime constellations, and a direct count of each constellation detects it faster. Equal consecutive gaps run at 0.44 of the local-shuffle rate at $`10^6`$ (mod-3 exclusions, and $`(6,6)`$ at 0.83), consistent with the consecutive-prime residue bias of Lemke Oliver–Soundararajan (Cited).
- **Grade.** Computation (floating, recorded, not promoted); certificate 59.1 rechecks item 1 and the block and Markov-2 nulls at $`10^6`$. Refuted as a source of new structure at this scale.

### 59.2 The reduction identity for all $`x`$

**Theorem 59.2.1.** Reduce the word of 58.2 for the gaps from $`7\to11`$ on by the two rules of 58.2(4). Let $`T,Q,Q_a,Q_b,S`$ count twin gaps and the windows $`(2,4,2)`$, $`(4,2,4,2)`$, $`(2,4,2,4)`$, $`(4,2,4,2,4)`$ starting above 7. For every $`x`$ at which the cut falls on a gap $`\ge6`$,
```math
\#\text{absorptions}=T+Q+Q_a+Q_b-S,\qquad \#\text{merges}=S .
```
No denser constellation breaks the identity, because none is admissible.

*Proof.*
1. **Runs.** Call a maximal block of consecutive gaps from $`\{2,4\}`$ a run. Gaps $`2,4`$ are $`2,1\pmod3`$. A pattern with two equal nonzero gaps in a row, $`\{0,g,2g\}`$, meets every class mod 3, so a run alternates. Offsets of $`(2,4,2,4,2)`$ and $`(4,2,4,2,4,2)`$ meet every class mod 5. So a run has at most 5 gaps, and the admissible runs are the nine $`(2),(4),(2,4),(4,2),(2,4,2),(4,2,4),(2,4,2,4),(4,2,4,2),(4,2,4,2,4)`$.
2. **Each run.** Between two large entries, each run reduces to the same word in every order of applying the rules (all orders enumerated). Absorptions are $`1,0,1,1,3,1,4,4,4`$, equal to the formula's count of its windows; only the sextuplet merges (once). The run takes this many units off its left/right neighbour: $`(2)`$ 1/1; $`(2,4)`$ 1/0; $`(4,2)`$ 0/1; $`(2,4,2)`$ 2/2; $`(4,2,4)`$ 0/0; $`(2,4,2,4)`$ 3/1; $`(4,2,4,2)`$ 1/3. So no run takes more than 3 from a side.
3. **Walls.** A gap $`g\ge6`$ gives the entry $`g-1\ge5`$. It can absorb or merge only if worn to $`\le1`$, which needs at least 4 units from its two neighbouring runs, and $`g-1-6\ge3`$ once $`g\ge10`$. For $`g=6`$ the only ways to reach 4 are $`(4,2,4,2\mid6\mid4,2,4,2)`$ and $`(2,4,2,4\mid6\mid2,4,2,4)`$; both meet every class mod 5. For $`g=8`$ the mod-3 alternation across the wall leaves at most $`1+1`$. So walls never move, and runs reduce independently.
4. **Sextuplets.** A sextuplet fuses its two walls into one entry $`\ge(5-3)+(5-3)-1=3`$.
5. **Sum.** Adding (2) over the runs gives the stated counts, since a window of the formula lies inside one run. A sextuplet at the very start of the list has no left wall and does not merge, which is why the merges count windows starting above 7. □

- **Checks.** Below $`10^7`$ only the nine runs occur and the per-run sums give 60,178 absorptions and 17 merges, reproducing 58.3.2. To $`10^9`$: 3,424,504 twin gaps, 3,459,794 absorptions, 35,290 extras, 316 merges (317 sextuplet runs, one at the start). Independently, all 8,239,614 admissible clusters with gaps $`\le12`$ and length $`\le13`$ obey the identity, with no order dependence.
- **Grade.** Theorem, unconditional; it uses only that a constellation of primes above 5 is admissible mod 3 and mod 5. Closes Open 58.7(4). The theorem also proves 58.3.2(4) for all $`x`$: after reduction every interior entry is $`\ge2`$.

### 59.3 $`\xi`$ is irrational

**Theorem 59.3.1.** $`\xi=0.72954836537051\ldots`$ of 58.4.1 is irrational.

*Proof.*
1. **Reduced entries.** By 59.2 the fully reduced word for the gaps from $`7`$ on has every interior entry $`\ge2`$. A gap $`g\ge10`$ is a wall and loses at most 6, so it leaves an entry $`\ge3`$. Gaps $`\ge10`$ occur infinitely often (the average gap tends to infinity). So the reduced sequence $`(c_k)`$ has $`c_k\ge2`$ for $`k\ge2`$ and $`c_k\ge3`$ infinitely often.
2. **Tails.** Let $`x_k=[[c_k,c_{k+1},\dots]]`$. Since $`[[2,2,2,\dots]]=1`$ and entries $`\ge3`$ recur, $`x_k>1`$ for every $`k`$, and $`x_k=c_k-1/x_{k+1}`$.
3. **Descent.** If $`x_1`$ were rational, every $`x_k`$ would be, say $`x_k=u_k/v_k`$ in lowest terms. Then $`x_{k+1}=v_k/(c_kv_k-u_k)`$, still in lowest terms, so $`v_{k+1}=v_k/x_{k+1}<v_k`$. Positive integers cannot decrease forever.
4. **Back to $`\xi`$.** The reduction rules preserve the value of every finite truncation ending at a wall (58.2(4)), and walls recur. The head $`3\to5\to7`$ is a fixed integer Möbius map. So $`\xi`$ is irrational with its tail. □

- **Grade.** Theorem (convergence of minus continued fractions with entries $`\ge2`$, Cited; 58.4.2). Closes Open 58.7(1). Open 58.7(2) (Gauss–Kuzmin) is carried as 59.7(3).

### 59.4 Hardy–Littlewood to $`10^9`$

**Computation 59.4.1.** Counts of windows starting in $`(10^8,10^9]`$, against the constant of 58.6.1 times $`\int dt/\log^kt`$:

| Pattern | Count | Expected | Count ÷ prediction | $`z`$ |
|---|---|---|---|---|
| Twin | 2,984,194 | 2,984,940 | 1.000 | −0.43 |
| Quadruplet $`2,4,2`$ | 23,620 | 23,662 | 0.998 | −0.27 |
| Quintuplet $`2,4,2,4`$ | 2,936 | 2,904 | 1.011 | +0.59 |
| Quintuplet $`4,2,4,2`$ | 2,902 | 2,904 | 0.999 | −0.04 |
| Sextuplet | 235 | 250 | 0.942 | −0.92 |

- **Reading.** The sextuplet ratio 1.223 of 58.6 on $`(10^7,10^8]`$ was noise. The $`(10^7,10^8]`$ counts of 58.6 are reproduced exactly.
- **Grade.** Computation: counts exact, predictions floating, recorded (certificate 59.4 with `FULL=1`). Closes Open 58.7(3).

### 59.5 The box: first and second moments

**Computation 59.5.1 (support and mean).** All 440,310 twin pairs with $`7<p<10^8`$ lie in the 360 classes of the 5040 box (Registry 14). Along the CRT axes mod 16, 9, 5, 7 the shares are uniform over the admissible ticks, every $`|z|<1.6`$. The first moment is what the box note says: the volume decides the mean.

**Computation 59.5.2 (spread).** Write $`\chi^2/\mathrm{dof}`$ for the spread of counts over the admissible classes; 1 is random placement. Twins ($`p>13`$) and primes:

| $`q`$ | twins $`10^8`$ | twins $`10^9`$ | primes $`10^9`$ | Friedlander–Goldston |
|---|---|---|---|---|
| 5040 | 0.589 | 0.541 | 0.199 | 0.200 |
| 4620 | 0.518 | 0.526 | 0.194 | 0.184 |
| 6006 | 0.561 | 0.513 | 0.195 | 0.206 |
| 55440 | 0.685 | 0.673 | 0.308 | 0.304 |
| 720720 | 0.786 | 0.747 | 0.435 | 0.417 |
| 5039 | 0.755 | 0.731 | 0.306 | 0.295 |
| 5041 $`=71^2`$ | 0.753 | 0.731 | 0.301 | 0.292 |
| 4096 $`=2^{12}`$ | 0.746 | 0.678 | 0.269 | 0.251 |
| 10007 | 0.781 | 0.745 | 0.348 | 0.328 |
| 100003 | 0.857 | 0.824 | 0.459 | 0.439 |

1. **Both are under-dispersed** for every modulus: counts per class are more even than random placement gives.
2. **Primes follow a known law.** The last column is $`(\log q-\gamma-\log2\pi-\sum_{p\mid q}\log p/(p-1))/\log x`$, the Friedlander–Goldston form of Hooley's variance (Cited). It matches to within 0.01–0.04 for all ten moduli.
3. **Smooth moduli are more even.** Twins at $`10^9`$: 0.51–0.54 for 5040, 4620, 6006 against 0.68–0.73 for 5039, 5041, 4096. 5040 is not special among smooth moduli (Registry 88 test passed as a smooth-modulus effect).

**Correction 59.5.4 (to Remark 4.2 of the twin-box note).** The remark says the product-grid shape is "invisible to the density". It is invisible to the mean, but not to the spread: the primes dividing $`q`$, the axes of the box, set the second moment (59.6.1(3)).

- **Grade.** 59.5.1 Computation (membership exact); 59.5.2 Computation (floating, recorded); 59.5.4 Correction.

### 59.6 The twin variance law

Weights $`w_n=\log n\log(n+2)`$ on lower twins $`n\le x`$. For an admissible class $`a\bmod q`$ let $`\Psi_2(x;q,a)=\sum_{n\equiv a}w_n`$, and
```math
V_2(x;q)=\sum_{a\in A_2(q)}\Bigl(\Psi_2(x;q,a)-\frac{\Psi_2(x)}{\varphi_2(q)}\Bigr)^2,\qquad D(x)=\sum_n w_n^2 .
```

**Proposition 59.6.1 (the law, from Hardy–Littlewood).**
1. **Identity.** $`V_2=D\,(1-1/\varphi_2)+2\sum_{h\ge1}C(h)\,(1_{q\mid h}-1/\varphi_2)`$, where $`C(h)=\sum_n w_nw_{n+h}`$. Exact.
2. **Hardy–Littlewood.** With $`C(h)\sim\mathfrak S(H_h)(x-h)`$ for $`H_h=\{0,2,h,h+2\}`$, and $`\mathfrak S(H_h)=\mathfrak S_2^2\prod_pg_p(h)`$, $`\mathfrak S_2=2C_2`$:
```math
g_p(h)=\frac{p\,(p-\nu_p)}{(p-2)^2}\ (p\ge5),\qquad \nu_p=\begin{cases}2,&p\mid h\\3,&p\mid h\mp2\\4,&\text{otherwise,}\end{cases}
```
with $`g_2=2`$ or 0 and $`g_3=3`$ or 0 by whether $`2\mid h`$, $`3\mid h`$. Each $`g_p`$ has mean 1 over $`h\bmod p`$. The prediction is
```math
V_2\approx D\,(1-\tfrac1{\varphi_2})+2\mathfrak S_2^2\Bigl[\sum_{k\le x/q}F(qk)(x-qk)-\frac{x^2}{2\varphi_2(q)}\Bigr]-\frac{2W_1(x)}{\varphi_2(q)},
```
with $`F=\prod_pg_p`$ and $`W_1`$ the $`q`$-independent remainder of $`\sum_{h\le x}\mathfrak S(H_h)(x-h)`$.
3. **The box's axes.** Along $`h=qk`$, every $`p\mid q`$ has $`\nu_p=2`$: the 4-tuple collapses onto the twin pattern there, and $`\prod_{p\mid q}g_p(0)=q/\varphi_2(q)`$, the inverse density of the box. The leading terms cancel exactly. The spread is what remains, and the box's axes enter through those fixed local factors.

**Computation 59.6.2 (no free parameters).** $`F(qk)`$ evaluated exactly ($`qk`$ and $`qk\pm2`$ fully factored); $`C_4=\prod_{p\ge5}p(p-4)/(p-2)^2=0.39688036`$; $`W_1`$ is at most 0.5% of $`V_2`$. Ratio $`R=V_2/(D(1-1/\varphi_2))`$, observed and predicted; $`z`$ uses the sampling scatter $`\sqrt{2/(\varphi_2-1)}`$:

| $`q`$ | $`\varphi_2`$ | $`10^8`$ obs / pred | $`z`$ | $`10^9`$ obs / pred | $`z`$ |
|---|---|---|---|---|---|
| 5040 | 360 | 0.613 / 0.602 | +0.25 | 0.543 / 0.589 | −1.04 |
| 55440 | 3240 | 0.695 / 0.695 | −0.02 | 0.681 / 0.674 | +0.39 |
| 720720 | 35640 | 0.790 / 0.786 | +0.55 | 0.751 / 0.758 | −1.17 |
| 4620 | 270 | 0.528 / 0.573 | −0.91 | 0.540 / 0.564 | −0.48 |
| 6006 | 495 | 0.577 / 0.607 | −0.79 | 0.518 / 0.594 | −2.00 |
| 5039 | 5037 | 0.764 / 0.751 | +0.85 | 0.741 / 0.724 | +1.19 |
| 5041 | 4899 | 0.758 / 0.747 | +0.74 | 0.735 / 0.720 | +1.07 |
| 4096 | 2048 | 0.747 / 0.713 | +1.53 | 0.686 / 0.689 | −0.12 |
| 10007 | 10005 | 0.786 / 0.777 | +0.87 | 0.749 / 0.749 | −0.02 |
| 100003 | 100001 | 0.861 / 0.859 | +0.60 | 0.825 / 0.826 | −0.18 |

Over the twenty cases the $`z`$ average +0.07 with spread 0.95. Dropping the axis factors of item 3 (the planted copy `PLANT=3`) breaks the agreement.

**Computation 59.6.3 (the leading law).** Let $`m_q=q/\varphi_2(q)`$ and $`S_q(H)=\sum_{k<H}(1-k/H)(F(qk)/m_q-1)`$. On the singular series alone, to $`H=10^7`$:
```math
m_q\,S_q(H)=-\frac{(\log H)^2}{4\mathfrak S_2}+b_q\log H+O(1),
```
with the same leading coefficient for every $`q`$ and $`b_q\approx-1.0`$ (5039, 100003), $`-1.28`$ (4096), $`-1.73`$ (6), about $`-2.2`$ (5040) and $`-2.4`$ (4620).
1. **Consistency.** At $`q=6`$, $`F(6i)=6g(i)`$ with $`g`$ the normalised constant of $`\{0,2,6i,6i+2\}`$. The leading term is then Merdy's $`\sum_{0<|i|<H}(1-|i|/H)(g(i)-1)\sim-(\log H)^2/(12\mathfrak S_2)`$ (preprint, 2026; heuristic form due to Jiang, Jackson and Rios), halved for one side. Cited.
2. **Consequence.** $`R\to1-\tfrac12(1-\theta_q)^2`$ as $`x\to\infty`$ with $`\theta_q=\log q/\log x`$ fixed: the residue-class counterpart of their short-interval law $`1-\theta^2/2`$. At $`10^9`$ the second-order term still matters: for 5039 the leading law gives 0.827 against 0.724.
3. **The box at second order.** $`q`$ enters first through $`b_q`$, the twin counterpart of Friedlander–Goldston's $`\sum_{p\mid q}\log p/(p-1)`$. Measured against prime $`q`$, the axis at 2 adds $`\approx0.28`$ and the axis at 3 $`\approx0.43`$ to $`-b_q`$; these sit within 6% of $`\frac{2\log p}{p-\nu_p}\cdot\frac1{4\mathfrak S_2}`$. The axes at 5, 7, 11 do not fit that form. Logged.

- **Grade.** 59.6.1(1) Identity, checked by brute force at $`x=2\cdot10^5`$, $`q=210`$; 59.6.1(2)–(3) Proposition conditional on a uniform Hardy–Littlewood conjecture (the substitution for every $`h\le x`$ is heuristic, as in Friedlander–Goldston); 59.6.2 Computation (floating, recorded, not promoted); 59.6.3 Computation, with item 3 Logged.

**Open 59.7.**
1. Derive $`b_q`$ in closed form, conditional on Hardy–Littlewood: the twin counterpart of $`\gamma+\log2\pi+\sum_{p\mid q}\log p/(p-1)`$.
2. Prove the leading law of 59.6.3 for residue classes, conditional on a uniform Hardy–Littlewood hypothesis, as Merdy does for short intervals.
3. Carried from 58.7(2): compare the partial quotients of $`\xi`$ with the Gauss–Kuzmin law.
4. Test consecutive twins for a class-repulsion bias across the box (the Lemke Oliver–Soundararajan analogue).

### Grade and scope
- **Grades.** 59.0 Correction; 59.1.1 Computation (Refuted as new structure); 59.2.1 Theorem; 59.3.1 Theorem; 59.4.1 Computation; 59.5.1–2 Computation; 59.5.4 Correction; 59.6.1 Identity and conditional Proposition; 59.6.2 Computation; 59.6.3 Computation with item 3 Logged; 59.7 open.
- **Opens closed.** 58.1(6) by 59.0; 58.7(1) by 59.3.1; 58.7(3) by 59.4.1; 58.7(4) by 59.2.1. 58.7(2) carried as 59.7(3).
- **New here, as far as we know:** the reduction identity for all $`x`$ and the irrationality of $`\xi`$ (both about the word of 58.2); the twin counterpart of the Hooley–Friedlander–Goldston variance for residue classes, written exactly as a sum of 4-tuple singular series over $`h\equiv0\pmod q`$, tested with no free parameters to $`10^9`$ on ten moduli; and the reading of its $`q`$-dependence through the axes of the twin-admissible box. The method is the standard one of Friedlander–Goldston and Montgomery–Soundararajan.
- **Not new.** Hooley's conjecture and Friedlander–Goldston's form of it for primes; the short-interval twin law $`1-\theta^2/2`$ (Jiang–Jackson–Rios; Merdy); sums of singular series along progressions (Kuperberg 2023); consecutive-prime biases (Lemke Oliver–Soundararajan).

**Floor, 3 December 2026 (twin box).** Supplement 59 is filed with an 18-check certificate, all passing, and three planted copies, all failing. Opens 58.1(6), 58.7(1), 58.7(3) and 58.7(4) are closed; 59.7(1)–(4) are added.

---

## 60. Supplement, 7 December 2026: base-free Kaprekar maps on prime factors, and when they collapse to 0

D. F. brought a side project, with its history. While looking for shortcuts in the Kaggle Santa 2026 challenge (the Elf Calculator), he asked whether Kaprekar's routine could provide one: arrange the digits of a number in descending and in ascending order, subtract, and repeat (in base 10 every four-digit number whose digits are not all equal reaches 6174; Kaprekar, *Scripta Mathematica* 15 (1955) 244–245, Cited). His first construction put the integers in an order with primes ahead of composites, then applied several Kaprekar-style functions. It gave striking results, which he then traced to artifacts of base 10. That set the question this supplement records: how can the routine be made base-free, and which rules achieve it? After several iterations and tests, with mathematical help from Gemini, Google search and Claude, the rules became the maps of his Shift Perturbation Lab: the digits are the prime factors of $`n`$, which no base can change, and the places carry weights (primorials, or Riemann zeros) in the role of a base's place values. The idea and the iterations are D. F.'s. The stages before this session are recorded as he described them; they were not re-run here.

This supplement defines the map from the Lab's code, proves what it measures, audits a report on the Lab's $`+1`$ to $`+12`$ shift experiment written with another AI assistant, and runs controls. In short:
- **The map** (60.1). Prime factors as digits, weighted places, descending minus ascending.
- **Closed form** (60.2). $`f(n)`$ is a sum of mirror gaps (largest factor minus smallest, second-largest minus second-smallest, …) times weight gaps. For an odd number of factors the middle one drops out. Primes step to $`p-1`$ and products of two primes to $`q-p`$ on the primorial engine.
- **Zero set and 0-traps** (60.3). $`f(n)=0`$ exactly at 1 and at prime powers $`p^m`$, $`m\ge2`$. Under the shifted map $`x\mapsto f(x+c)`$, 0 is absorbing exactly when $`c`$ is 1 or such a prime power.
- **Collapse** (60.4). $`f(n)<n`$ for every $`n`$ if and only if the weights grow no faster than doubling: the first gap is at most 1, and the spread over $`m`$ places is at most $`2^{m-1}`$. Then every orbit falls to 0. Binary weights do; the primorial weights sit exactly on the edge at primes and break at three and four factors, which is where the roughly 3% of orbits that never reach 0 come from.
- **The shift report, audited** (60.5). Most of its numbers were not produced by the Lab's code: Corrections, and one Refuted claim.
- **Controls** (60.6). No mod-12 routing; the zeta zeros do no special work; 1297's cycle is real but not significant (Refuted, Logged).
- **Opens** (60.7), including the original question: no Elf Calculator shortcut was found or tested.

Certificate: `scripts/kaprekar_collapse.py` (standard library; exact for every promoted claim; 29 checks, about 10 seconds; `FULL=1` adds the recorded controls, 36 checks, about 10 seconds). Three planted copies (`PLANT=1` a prime read as the single digit $`p`$, `PLANT=2` the collapse condition with $`2^m`$ in place of $`2^{m-1}`$, `PLANT=3` the report's claim that 0 is never absorbing for $`c\ge1`$) each exit 1.

### 60.1 The map

**Definition 60.1.** For $`n\ge2`$ let $`a_1\le\dots\le a_k`$ be the prime factors of $`n`$ with multiplicity; for a prime $`p`$ take $`k=2`$ and $`(a_1,a_2)=(1,p)`$. Fix place weights $`W_0,W_1,\dots`$. Put the digits in descending and in ascending order, weight position $`i`$ by $`W_{k-1-i}`$ (primorial engine: the largest weight on the largest digit) or by $`W_i`$ (zeta engines), and let $`f(n)`$ be the absolute difference of the two weighted sums, rounded half up when the weights are not integers. $`f(0)=f(1)=0`$.
1. **Engines in the Lab.** Base-Free Primorial: $`W_i=p_i\#=1,2,6,30,210,\dots`$, held at $`6469693230`$ from $`i=10`$. Standard Zeta: $`W_i=\gamma_{i+1}`$, the Riemann zeros. Prime-First Zeta: the zeros with prime index first, then the rest (not increasing beyond nine places). The zeta weights are the Lab's double-precision values, continued as $`W_{24}+2.5\,i`$ beyond 25 places.
2. **Modes.** Initial shift: iterate $`f`$ from $`n+c`$. Iterated shift: $`x\mapsto f(x+c)`$.

- **Grade.** Definition, read from the Lab's `evalStep` and checked against it by running the page's JavaScript (60.2).

### 60.2 Closed form

**Theorem 60.2.1 (mirror pairs).** With $`h=\lfloor k/2\rfloor`$,
```math
f(n)=\Bigl|\sum_{j=1}^{h}\bigl(a_{k+1-j}-a_j\bigr)\bigl(W_{k-j}-W_{j-1}\bigr)\Bigr|,
```
rounded half up for non-integer weights. For increasing weights every term is $`\ge0`$.

*Proof.* Positions $`i`$ and $`k-1-i`$ carry the same two digits, swapped between the two arrangements, so together they contribute $`(a_{k-i}-a_{i+1})(w_i-w_{k-1-i})`$ with $`w`$ the position weights. For odd $`k`$ the middle position carries the same digit in both. Put $`j=i+1`$. □ This is the classical pairing for Kaprekar's routine with $`10^i`$ replaced by $`W_i`$.

**Corollary 60.2.2.**
1. **Primes.** $`f(p)=(p-1)(W_1-W_0)`$; on the primorial engine $`p\mapsto p-1`$.
2. **Two distinct primes** $`p<q`$: $`f(pq)=(q-p)(W_1-W_0)`$; on the primorial engine the gap $`q-p`$.
3. **The middle factor drops out** for odd $`k`$: on the primorial engine $`f(7\cdot m\cdot17)=5\,(17-7)=50`$ for $`m=7,11,13,17`$.

- **Grade.** Theorem and Corollary. The closed form equals the Lab's definition for every $`n\le10^5`$ on the primorial, binary and arithmetic ($`d=101/100`$, exact) weights, and on both zeta engines (recorded) (certificate 60.2).

### 60.3 The zero set and the 0-traps

**Corollary 60.3.1.** For strictly increasing weights whose gaps are at least $`1/2`$, $`f(n)=0`$ if and only if $`n=1`$ or $`n=p^m`$ with $`m\ge2`$.

*Proof.* All terms are $`\ge0`$. If $`a_k>a_1`$ the first term is at least $`W_{k-1}-W_0\ge\tfrac12`$, so rounding cannot reach 0; a prime gives $`(p-1)(W_1-W_0)\ge\tfrac12`$. If $`a_k=a_1`$ every gap is 0. □

**Corollary 60.3.2 (0-traps).** Under $`x\mapsto f(x+c)`$ the state 0 goes to $`f(c)`$. So 0 is a fixed point if and only if $`c=1`$ or $`c`$ is a prime power with exponent $`\ge2`$; for $`c\le12`$, exactly $`c\in\{1,4,8,9\}`$, on every engine.

- **Grade.** Corollaries, proved. The zero set is the 108 prime powers $`\le10^5`$ on the primorial, binary and both zeta engines (the Prime-First weights are not increasing, so there it is a Computation only) (certificate 60.3).

### 60.4 When everything collapses to 0

**Theorem 60.4.1 (collapse criterion).** Let $`W_0<W_1<\cdots`$. Then $`f(n)<n`$ for every $`n\ge2`$ if and only if
```math
\text{(C)}\qquad W_1-W_0\le1\quad\text{and}\quad W_{m-1}-W_0\le2^{m-1}\ \text{ for every } m\ge3 .
```
When (C) holds, every orbit of $`f`$ strictly decreases until it reaches 0.

*Proof.* (If.) A prime gives $`(p-1)(W_1-W_0)\le p-1`$. Let $`n`$ be composite with $`k\ge2`$ factors, $`h=\lfloor k/2\rfloor`$, $`b_j=a_{k+1-j}`$. Each weight gap satisfies $`W_{k-j}-W_{j-1}\le W_{k-j}-W_0\le2^{k-j}`$ by (C) (when $`k-j+1=2`$ it is at most $`1\le2`$). Each digit gap is at most $`b_j-2`$. So the sum is at most $`2^{k-h}L`$, where $`L=\sum_{j=1}^{h}(b_j-2)\,2^{h-j}`$. Induction on $`h`$ gives $`L\le\prod_jb_j-1`$: for $`h=1`$, $`L=b_1-2`$; for $`h\ge2`$, $`L\le(b_1-2)2^{h-1}+P'-1\le b_1P'-1`$ with $`P'=\prod_{j\ge2}b_j\ge2^{h-1}`$. The remaining $`k-h`$ factors are each $`\ge2`$, so $`n\ge2^{k-h}\prod_jb_j`$. Hence the sum is at most $`n-2^{k-h}\le n-2`$, and rounding keeps $`f(n)<n`$. So an orbit strictly decreases while it is $`\ge2`$; it reaches 1 or 0 after finitely many steps, and $`f(1)=f(0)=0`$.
(Only if.) If $`W_1-W_0>1`$, then $`(p-1)(W_1-W_0)\ge p-\tfrac12`$ for every large prime $`p`$, so $`f(p)\ge p`$. If $`W_{m-1}-W_0>2^{m-1}`$ for some $`m\ge3`$, take $`n=2^{m-1}q`$ with $`q`$ a large prime: only the outer pair has a gap, so $`f(n)=(q-2)(W_{m-1}-W_0)`$, rounded, which is $`\ge n`$ once $`q`$ is large. □

**Computation 60.4.2 (examples).**
1. **Binary weights** $`W_i=2^i`$ meet (C), with spread $`2^{m-1}-1`$. Every positive integer collapses to 0; no $`n\le10^6`$ grows.
2. **Arithmetic weights** $`W_i=i\,d`$ meet (C) exactly when $`d\le1`$. At $`d=1`$ every $`n\le20{,}000`$ reaches 0. At $`d=101/100`$ (exact arithmetic) the first prime that grows is 53, since $`52\cdot1.01=52.52`$ rounds to 53; 15,980 of the 19,999 numbers $`2\le n\le20{,}000`$ reach 0 (79.90%), and 20 other cycles appear.
3. **Primorial weights.** $`W_1-W_0=1`$ is on the boundary, so primes step down by exactly 1. At three places the spread is $`5>4`$ and at four it is $`29>8`$: $`f(44)=45`$, $`f(24)=29`$. Of $`n\le10^6`$, 216,226 grow; the first are 24, 40, 44, 48. Iterating from $`n=2,\dots,2000`$: 1,941 reach 0 (97.10%), 52 end in the 2-cycle $`(80,627)`$ (2.60%), and 6 in the 6-cycle on $`\{1900,3636,3637,20718,20719,33321\}`$ (0.30%).
4. **Standard Zeta.** $`W_1-W_0=\gamma_2-\gamma_1\approx6.887>1`$, so every large prime grows; 250,191 of $`n\le10^6`$ grow, the first being 2, 3, 5, 6 (recorded).
5. **Random weights** (seed 2026, 25 values uniform on $`[\gamma_1,\gamma_{25}]`$, as in 60.6.2). Of ten sets only one meets (C), and it is the one in which every $`m\le20{,}000`$ reaches 0. Two sets miss (C) narrowly: one only at four places (spread 8.03 against 8), reaching 0 for 99.9%; one at four and five places (9.08 against 8, 16.14 against 16), 99.2% (recorded). Twenty sets with exact rational weights built to meet (C) show no growth below 20,000 (certificate).

- **Grade.** 60.4.1 Theorem; 60.4.2 Computation, exact for items 1–3 and the twenty exact sets, recorded for items 4–5.
- **Reading.** The 0 drain of the Lab is governed by how fast the place weights grow compared with doubling, not by primes, mod 12 or the zeta zeros. The primorial engine sits on the edge for primes and leaks where primorials outgrow doubling.

### 60.5 The shift report, audited

The Lab came with a report, *Empirical Results & Analysis: +1 to +12 Additive Shift Perturbations*, written with another AI assistant. Running the Lab's own JavaScript (in Node) and an exact port of it shows that most of the report's numbers were not produced by that code.

**Correction 60.5.1 (first steps near 1297).** Primorial engine, as computed against as reported: $`1296\mapsto543{,}021`$ (335), $`1298\mapsto285`$ (272), $`1300\mapsto2{,}383`$ (311), $`1302\mapsto857`$ (740), $`1304\mapsto4{,}669`$ (966), $`1308\mapsto3{,}107`$ (638), $`1309\mapsto50`$ (52). The report is right for primes, for products of two primes ($`1299\mapsto430`$, $`1306\mapsto651`$) and for $`1305\mapsto762`$: the cases a reader can do by hand. Standard Zeta (recorded): $`1300\mapsto235`$ (179), $`1302\mapsto488`$ (563), $`1305\mapsto432`$ (424), $`1306\mapsto4{,}484`$ (4,483), $`1308\mapsto1{,}747`$ (1,164).

**Correction 60.5.2 (routing of 1297 under Standard Zeta, recorded).** 1297 lies on a 10-cycle,
```math
1297\to8926\to30724\to83518\to287594\to990361\to6820921\to46977821\to57295\to17750\to1297,
```
which no shift $`+1,\dots,+12`$ reaches. Nine of the twelve shifts end in a 24-cycle with minimum 97 and maximum 107,718; $`+3`$, $`+5`$ and $`+10`$ drain to 0. The report merged the two cycles into one "24-step super-orbit" through 46,977,821 and routed 7 of 13 channels into it. Its $`(41,275,65,55)`$ 4-cycle and $`(80,627)`$ 2-cycle are real.

**Refuted 60.5.3 ("an iterated shift eliminates the 0 drain for every $`c\ge1`$").** By 60.3.2, 0 is absorbing at $`c=1,4,8,9`$. Exact census, primorial engine, $`n=2,\dots,2000`$, iterating through 0 and 1:

| $`c`$ | stuck at 0 | in a cycle through 0 | never reach 0 | main end points |
|---|---|---|---|---|
| 0 | 1,941 | 0 | 58 | 0; $`(80,627)`$ 52 |
| 1 | 206 | 0 | 1,793 | fixed point 1: 753; a 14-cycle up to 26,532,493: 112 |
| 2 | 0 | 1,978 | 21 | $`(0,1,2)`$; $`(87,88)`$ 21 |
| 3 | 0 | 1,069 | 930 | $`(0,2,4,6)`$; a 52-cycle up to $`6.54\times10^{17}`$: 716 |
| 4 | 1,859 | 0 | 140 | 0; $`(3,6)`$ 140 |
| 5 | 0 | 560 | 1,439 | $`(0,4)`$; a 23-cycle up to 6,558,521,905: 508; $`(2,6,10)`$ 464 |
| 6 | 0 | 1,972 | 27 | $`(0,1,5,6,10)`$ |
| 7 | 0 | 1,415 | 584 | $`(0,6,12,18)`$; $`(29,33,45,55,87)`$ 400 |
| 8 | 1,462 | 0 | 537 | 0; $`(15,22)`$ 446 |
| 9 | 989 | 0 | 1,010 | 0; $`(11,15,17,29)`$ 750 |
| 10 | 0 | 0 | 1,999 | $`(2,5)`$ 1,996 |
| 11 | 0 | 0 | 1,999 | an 8-cycle 2…28: 1,015; a 6-cycle 745…11,753: 810 |
| 12 | 0 | 1,411 | 588 | a 7-cycle through 0, up to 209; $`(55,66)`$ 588 |

Only $`c=10`$ and $`c=11`$ avoid 0 entirely. The report's "$`+2`$: 2 fixed point" is the 3-cycle $`(0,1,2)`$; its "$`+3`$: $`(2,4)`$" is $`(0,2,4,6)`$; its "$`+4`$: $`(2,5,8,11)`$" is not a cycle, since $`5+4=9\mapsto0`$. Its base row (96.45%, 2.95%, 0.60%) should read 97.10%, 2.60%, 0.30%.

**Correction 60.5.4 (smaller slips in the report).** Section A lists primes at $`c\in\{0,4,12\}`$; its own table has $`\{0,4,6,10\}`$, since $`1309=7\cdot11\cdot17`$. A chain labelled "4 steps" has 11. A self-correction was left in the $`+9`$ row. That primes above 3 lie in the units mod 12 is elementary; Dirichlet's theorem adds that each of the four classes holds infinitely many. Adding 12 preserves residues mod 12, not 2- and 3-adic valuations ($`4\to16`$).

**Correction 60.5.5 (the Lab page).** 1. An orbit reaching 1 is labelled "Fixed: 1", though $`f(1)=0`$. 2. Iterated mode stops at 0 or 1 before applying the shift, so it never tests re-injection; even so, the page's own benchmark reports 10–99% drain for $`c\ge1`$, not 0%. 3. Orbits longer than 90 steps are labelled as fixed points. 4. `factorize()` is exact only below $`250000^2=6.25\times10^{10}`$, while orbits of the shifted map reach $`6.5\times10^{17}`$. The page is not yet fixed (Open 60.7(1)).

- **Grade.** 60.5.1, 60.5.2, 60.5.4, 60.5.5 Correction; 60.5.3 Refuted, with an exact census (certificate 60.5; the $`c=3,9,11`$ rows need `FULL=1`, which factors to $`10^{18}`$ by Pollard–Brent).

### 60.6 Controls

**Refuted 60.6.1 (mod-12 routing).** For $`m\le20{,}000`$ under Standard Zeta, the association between the basin of $`m`$ and $`m \bmod k`$ is small for every modulus. Cramér's $`V`$ is 0.023 at $`k=6`$, 0.031 at 10, 0.036 at 12, 0.024 at 14, 0.037 at 16, 0.043 at 20, 0.045 at 24; with the basins shuffled it is 0.022 at 12. Twelve does not stand out (recorded). Shifting $`n`$ does change its basin, as it would for any map this irregular.

**Refuted 60.6.2 (the zeta zeros carry the dynamics).** Replace the zeros by ten sets of random increasing weights on $`[\gamma_1,\gamma_{25}]`$, and by five sets of the zeros each moved by at most $`\pm0.05`$ (seed 2026). The share of $`m\le20{,}000`$ reaching 0 is 99.9, 81.6, 49.8, 20.9, 79.9, 54.5, 100.0, 46.5, 99.2, 89.9% for the random sets and 75.2, 6.5, 17.4, 88.4, 14.6% for the moved ones, against 24.8% for the zeros. 1297's cycle survives in none of the random sets and in one of the five moved ones. The basins are set by (C) and by how the weight products round, not by any property of the zeros (recorded).

**Logged 60.6.3 (1297 is periodic).** Under Standard Zeta, 31 numbers $`\le20{,}000`$ lie on cycles: 4 in $`[2,100)`$, 13 in $`[100,1000)`$, 11 in $`[1000,10^4)`$, 3 in $`[10^4,20000]`$. Of 27 framework numbers checked (7, 12, 24, 31, 37, 41, 53, 71, 83, 96, 111, 120, 154, 210, 217, 240, 306, 360, 720, 1001, 1152, 1296, 1297, 2310, 5040, 5041, 7777), two are periodic, 41 and 1297, against 0.548 expected from those densities; two or more happen with probability 0.105 (Poisson). The list was chosen after the fact. Not significant; Logged.

**Correction 60.6.4 (escapes).** Under the shifted map, orbits that pass $`10^{12}`$ come back. At $`+3`$ they enter a 52-cycle through 269 with maximum 654,081,136,751,462,713; at $`+9`$ and $`+11`$ they end in small cycles. With exact factorization every orbit from $`n=2,\dots,2000`$ closes, for every $`c\le12`$. This withdraws a remark made in the session that some shifts send orbits running away.

- **Grade.** 60.6.1 and 60.6.2 Refuted (floating, recorded); 60.6.3 Logged; 60.6.4 Correction (exact, `FULL=1`).

**Open 60.7.**
1. Fix the Lab page (Correction 60.5.5) so the iterated mode follows $`x\mapsto f(x+c)`$ through 0 and 1.
2. For weights meeting (C) and $`c`$ equal to 1 or a prime power $`\ge4`$, is 0 the only end point of $`x\mapsto f(x+c)`$? (C) gives only $`f(x+c)\le x+c-1`$, which bounds growth but does not force descent.
3. For the primorial weights, characterize the numbers that never reach 0 (58 of $`2,\dots,2000`$). Are they all fed through the growth set $`\{n: f(n)\ge n\}=\{24,40,44,48,\dots\}`$?
4. Does every weight system that violates (C) have a cycle other than 0? (For arithmetic weights just above $`d=1`$: yes, in the range tested.)
5. The starting question: does a Kaprekar-type routine give any shortcut for the Elf Calculator? Not tested here; no link has been established.

### Grade and scope
- **Grades.** 60.1 Definition; 60.2.1 Theorem; 60.2.2 Corollary; 60.3.1–2 Corollary; 60.4.1 Theorem; 60.4.2 Computation; 60.5.1–2 Correction; 60.5.3 Refuted; 60.5.4–5 Correction; 60.6.1–2 Refuted; 60.6.3 Logged; 60.6.4 Correction; 60.7 open.
- **New here, as far as we know:** D. F.'s base-free form of Kaprekar's routine, with prime factors as digits and weighted places, and its exact collapse criterion (C), which shows that the 0 drain is decided by the growth of the place weights against doubling.
- **Not new.** Kaprekar's routine and the pairing of positions in its difference (Kaprekar 1949–1955); the descent argument; Miller–Rabin and Pollard–Brent, used in the certificate.

**Floor, 7 December 2026 (base-free Kaprekar).** Supplement 60 is filed with a 29-check certificate (36 with `FULL=1`), all passing, and three planted copies, all failing. The report's composite first steps, routing and iterated-shift table are corrected; mod-12 routing and a special role for the zeta zeros are refuted; 1297's cycle is logged. Opens 60.7(1)–(5) are added.

---

## 61. Supplement, 9 December 2026: the base-free Kaprekar map continued — the growth set, the survival census, geometric weights and prime-gap rules

This supplement continues Supplement 60. It records the work of 7–9 December 2026 on the map of Definition 60.1: the structure of the growth set under the Lab's weights, a census of orbits to $`2^{24}`$, the collapse time under binary weights, the structure of the basins of the two nonzero cycles, the same map with geometric weights of ratio $`\varphi`$, $`e`$ and $`\pi`$, and the effect of prime pairs and prime gaps. The tests of 61.7 and 61.8 (the constants $`\varphi`$, $`e`$, $`\pi`$; twin primes and other prime gaps) were D. F.'s questions. A standalone copy of this material, with its data files, is kept as the master record `Base-Free-Kaprekar-Master-Record.md` in `research/kaprekar/` of this repository (also in the Team-Perception repository, `kaprekar/`).

In short:
- **Definitions** (61.1). Capped primorial weights (Supplement 60's primorial weights), geometric weights, weight gaps, the growth set $`G=\{n:f(n)\ge n\}`$, survivors, gap-$`g`$ pair powers.
- **The growth set** (61.2). An exact cofactor identity; $`G`$ described exactly for three to five prime factors; the exceptions above the outer gap are finite for each factor count; $`G`$ has natural density 0, every member has $`n/P(n)<64{,}463{,}596{,}641`$ and at most 36 prime factors; every nonzero cycle meets $`G`$.
- **Census** (61.3). For $`n<2^{24}`$ the only nonzero cycles are $`(80,627)`$ and the 6-cycle through 1900; 3.2033% of starts never reach 0.
- **Binary weights** (61.4). Collapse within $`\log_2n+1.68`$ steps below $`2^{24}`$; a proposed two-step halving lemma is refuted.
- **Basins** (61.5). The outer-gap rule $`f=5(a_3-a_1)`$ for three prime factors; the values from which survivors enter the cycles.
- **Entry values** (61.6). Where orbits first fall below 4,096, for five weight systems, with permutation tests.
- **Geometric weights** (61.7). Ratio $`\varphi`$: every orbit reaches 0 (proved). Ratios $`e`$ and $`\pi`$: survival rates and cycles to $`2^{22}`$.
- **Prime pairs and gaps** (61.8). The image of $`p^r(p+g)^s`$ does not depend on $`p`$; exact rules for twin pairs and for 16 gaps with no surviving pattern; containing a prime pair does not change survival in the data.
- **Control, literature, corrections, opens** (61.9–61.12).

Certificate: none yet (Open 61.12(6)). Exact claims are recorded with their ranges, methods and seeds in 61.13; the anchors of 61.1 are asserted before each run.

### 61.1 Definitions and conventions

Throughout, $`f`$ is given by the closed form of Theorem 60.2.1: for $`n\ge2`$ with prime factors $`a_1\le\dots\le a_k`$ (a prime $`p`$ read as $`(1,p)`$, $`k=2`$),
```math
f_W(n)=\mathop{\mathrm{rd}}\nolimits \Bigl|\sum_{j=1}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)\bigl(W_{k-j}-W_{j-1}\bigr)\Bigr|,\qquad f_W(0)=f_W(1)=0 .
```
Rounding is half up, as in Definition 60.1. The computations of 61.7 rounded half to even; for ratios $`e`$ and $`\pi`$ the unrounded value is either an integer or a non-zero integer polynomial in a transcendental number divided by $`c-1`$, hence never a half-integer, so the two rules agree; Proposition 61.7.1 holds under either rule.

**Definition 61.1.1 (weight systems).**

*Table 61.1.*

| System | Weights |
|---|---|
| Binary | $`W_i=2^i`$ |
| Primorial, capped at $`29\#`$ | $`W_0,\dots,W_{10}`$ = 1, 2, 6, 30, 210, 2310, 30030, 510510, 9699690, 223092870, 6469693230; $`W_i=W_{10}=29\#`$ for $`i\ge10`$ |
| Geometric, ratio $`c`$ | $`W_i=c^i`$, $`c\in\{\varphi,e,\pi\}`$, $`\varphi=(1+\sqrt5)/2`$ |
| Unit-gap geometric, ratio $`c`$ | $`W_i=c^i/(c-1)`$, so that $`W_1-W_0=1`$ |

The capped primorial weights are the primorial weights of Supplement 60 (the Lab's, and those of `kaprekar_collapse.py`). In tables, "Capped primorial", "Geometric $`c`$" and "Unit-gap $`c`$" denote the families. Unless stated otherwise, $`f`$ denotes $`f_W`$ with capped primorial weights.

**Definition 61.1.2 (weight gaps).** For $`k\ge2`$ and $`1\le j\le\lfloor k/2\rfloor`$, $`D^{(k)}_j=W_{k-j}-W_{j-1}`$. The outer gap is $`D^{(k)}_1=W_{k-1}-W_0`$; the gap sum is $`C_k=\sum_jD^{(k)}_j`$. Where $`k`$ is fixed, $`D_j=D^{(k)}_j`$.

**Definition 61.1.3 (orbit terms).** A start $`n`$ reaches 0 if some iterate equals 0; it survives if its orbit enters a cycle other than $`\{0\}`$. The survival rate of a set is the share of its members that survive. The growth set is $`G=\{n\ge2:f(n)\ge n\}`$. For $`\Omega(n)=k\ge2`$, $`P=P(n)`$ is the largest prime factor and $`m=n/P`$ the cofactor. A cycle is denoted $`Z(v)`$ by its least member $`v`$.

**Definition 61.1.4 (blocks and entry values).** $`B_b=[2^b,2^{b+1})`$. The entry value $`e_T(n)`$ is the first orbit value below $`T`$; here $`T=4096`$.

**Definition 61.1.5 (gap-$`g`$ pair powers).** For primes $`p`$ and $`q=p+g`$ and $`r,s\ge1`$, $`p^rq^s`$ is a gap-$`g`$ pair power with pattern $`(k,r)`$, $`k=r+s`$.

**Conventions.** Computation (exact) is integer arithmetic on the stated range; Computation (recorded) uses non-integer weights carried to 90 significant decimal digits; Computation (sampled) is exact arithmetic on a random sample with stated size and seed. $`z`$ is a difference divided by its binomial standard error. Distribution comparisons use total-variation distance (TV) and a permutation test of 300 shuffles; $`p<0.004`$ means no shuffle reached the observed value.

**Anchors (60.4.2, 60.5.1).** $`f(1296)=543{,}021`$, $`f(44)=45`$, $`f(24)=29`$, $`f(80)=627`$, $`f(627)=80`$; of $`2\le n\le2{,}000`$, 1,941 reach 0, 52 end in $`Z(80)=(80,627)`$ and 6 in $`Z(1900)`$. The programs of 61.13 assert these values before they run: the $`2^{22}`$ census asserts the five values of $`f`$; the $`2^{24}`$ census and the Golay control assert the first three and the census of $`2\le n\le2{,}000`$.

### 61.2 The growth set under capped primorial weights

**Theorem 61.2.1 (cofactor identity).** Let the weights be non-decreasing integers and $`\Omega(n)=k\ge2`$, $`n=mP`$. Then
```math
f(n)-n=P\,(D_1-m)+R(m),\qquad R(m)=\sum_{j=2}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)D_j\;-\;a_1D_1 ,
```
and $`R(m)`$ depends only on the prime factors of $`m`$.

*Proof.* For $`j\le\lfloor k/2\rfloor`$, $`k-j\ge j-1`$, so $`D_j\ge0`$; with $`a_{k+1-j}\ge a_j`$ every term is $`\ge0`$ and the absolute value drops. The term $`j=1`$ is $`(P-a_1)D_1`$. For $`j\ge2`$, $`a_{k+1-j}`$ and $`a_j`$ are factors of $`m`$. Subtract $`n=mP`$. □

**Corollary 61.2.2 (slope).** For fixed $`k`$ and $`m`$, $`mP\in G`$ if and only if $`P(D_1-m)+R(m)\ge0`$. If $`m<D_1`$, $`mP\in G`$ for every admissible prime $`P\ge-R(m)/(D_1-m)`$; if $`m>D_1`$, only for admissible primes $`P\le R(m)/(m-D_1)`$; if $`m=D_1`$, exactly when $`R(m)\ge0`$. Admissible means $`P`$ is at least the largest prime factor of $`m`$.

**Lemma 61.2.3.** If $`n\in G`$ and $`\Omega(n)=k\ge2`$, then $`m<C_k`$.

*Proof.* Each difference $`a_{k+1-j}-a_j\le P-2`$ and $`D_1\ge1`$, so $`f(n)<P\,C_k`$; growth gives $`mP\le f(n)`$. □

**Proposition 61.2.4 (no cofactor equals the outer gap).** For $`3\le k\le36`$, no integer with exactly $`k-1`$ prime factors equals $`D^{(k)}_1=W_{k-1}-1`$.

*Proof.* Table 61.2: in no row does the number of prime factors equal $`k-1`$. □

*Table 61.2.*

| $`k`$ | $`D_1`$ | Factorization | Prime factors | Required |
|---|---|---|---|---|
| 3 | 5 | 5 | 1 | 2 |
| 4 | 29 | 29 | 1 | 3 |
| 5 | 209 | 11 · 19 | 2 | 4 |
| 6 | 2,309 | 2309 | 1 | 5 |
| 7 | 30,029 | 30029 | 1 | 6 |
| 8 | 510,509 | 61 · 8369 | 2 | 7 |
| 9 | 9,699,689 | 53 · 197 · 929 | 3 | 8 |
| 10 | 223,092,869 | 37 · 131 · 46027 | 3 | 9 |
| ≥ 11 | 6,469,693,229 | 79 · 81894851 | 2 | ≥ 10 |

**Theorem 61.2.5 (growth set, three to five prime factors).** Let $`3\le\Omega(n)=k\le5`$. Then $`n\in G`$ if and only if $`m<D_1`$ and $`P\ge-R(m)/(D_1-m)`$. The cofactors with $`m<D_1`$ are those of Table 61.3. For $`k=3`$: $`n\in G`$ if and only if $`n=4P`$ with $`P\ge11`$ prime.

*Table 61.3. Cofactors below the outer gap.*

| $`k`$ | $`D_1`$ | $`C_k`$ | Cofactors $`m<D_1`$ with $`k-1`$ prime factors |
|---|---|---|---|
| 3 | 5 | 5 | 4 |
| 4 | 29 | 33 | 8, 12, 18, 20, 27, 28 |
| 5 | 209 | 237 | 16, 24, 36, 40, 54, 56, 60, 81, 84, 88, 90, 100, 104, 126, 132, 135, 136, 140, 150, 152, 156, 184, 189, 196, 198, 204 (26 values) |

*Table 61.4. Cofactors with $`D_1<m<C_k`$.*

| $`k`$ | $`m`$ | Factors | $`R(m)`$ | Bound $`R(m)/(m-D_1)`$ | Largest factor of $`m`$ | Grows |
|---|---|---|---|---|---|---|
| 4 | 30 | 2 · 3 · 5 | −50 | negative | 5 | no |
| 5 | 210 | 2 · 3 · 5 · 7 | −306 | negative | 7 | no |
| 5 | 220 | 2 · 2 · 5 · 11 | −166 | negative | 11 | no |
| 5 | 225 | 3 · 3 · 5 · 5 | −571 | negative | 5 | no |
| 5 | 228 | 2 · 2 · 3 · 19 | 58 | 3.05 | 19 | no |
| 5 | 232 | 2 · 2 · 2 · 29 | 338 | 14.7 | 29 | no |
| 5 | 234 | 2 · 3 · 3 · 13 | −138 | negative | 13 | no |

*Proof.* By Lemma 61.2.3, $`m<C_k`$; by Proposition 61.2.4, $`m\ne D_1`$. Table 61.4 lists every cofactor with $`D_1<m<C_k`$ and $`k-1`$ prime factors; none admits an admissible prime $`P\le R(m)/(m-D_1)`$. The case $`m<D_1`$ is Corollary 61.2.2. For $`k=3`$: $`D_1=5`$, the only cofactor below 5 with two prime factors is 4, and $`R(4)=-10`$, so $`P\ge10`$. □

**Theorem 61.2.6 (finiteness of exceptions).** For each $`k\ge3`$, $`E_k=\{n\in G:\Omega(n)=k,\ m>D_1\}`$ is finite.

*Proof.* The cofactor ranges over $`D_1<m<C_k`$ (Lemma 61.2.3); for each $`m`$, $`P\le R(m)/(m-D_1)`$ (Corollary 61.2.2). □

**Computation 61.2.7 (exceptions at six to eight factors).** Exact.

*Table 61.5.*

| $`k`$ | $`D_1`$ | $`C_k`$ | Cofactors in $`E_k`$ | $`\lvert E_k\rvert`$ | Largest element | Elements below $`2^{24}`$ |
|---|---|---|---|---|---|---|
| 6 | 2,309 | 2,541 | 7 | 247 | 1,855,416 | 247 |
| 7 | 30,029 | 32,541 | 83 | 13,449 | 764,031,776 | 1,874 |
| 8 | 510,509 | 543,021 | 876 | 795,783 | approx. $`9.5\times10^{11}`$ | — |

The counts below $`2^{24}`$ equal those found by direct iteration (61.3). $`E_9`$ has not been enumerated.

*Table 61.6. The set $`E_6`$ ($`D^{(6)}=(2309,208,24)`$).*

| Cofactor $`m`$ | Factors | $`R(m)`$ | Primes $`P`$ | Count | Largest element |
|---|---|---|---|---|---|
| 2,322 | 2 · 3 · 3 · 3 · 43 | 3,702 | 43 to 283 | 48 | 657,126 |
| 2,328 | 2 · 2 · 2 · 3 · 97 | 15,166 | 97 to 797 | 115 | 1,855,416 |
| 2,360 | 2 · 2 · 2 · 5 · 59 | 7,310 | 59 to 139 | 18 | 328,040 |
| 2,384 | 2 · 2 · 2 · 2 · 149 | 25,958 | 149 to 337 | 34 | 803,408 |
| 2,412 | 2 · 2 · 3 · 3 · 67 | 8,902 | 67 to 83 | 5 | 200,196 |
| 2,416 | 2 · 2 · 2 · 2 · 151 | 26,374 | 151 to 241 | 18 | 582,256 |
| 2,424 | 2 · 2 · 2 · 3 · 101 | 15,998 | 101 to 139 | 9 | 336,936 |
| Total | | | | 247 | |

**Theorem 61.2.8 (density of the growth set).** Under capped primorial weights every $`n\in G`$ satisfies $`n/P(n)<C^\ast`$, where the cofactor bound is
```math
C^\ast=10\,W_{10}-\sum_{i=0}^{9}W_i=64{,}463{,}596{,}641 .
```
Hence $`\#(G\cap[1,x])\le(C^\ast-1)\,\pi(x)`$ and $`G`$ has natural density 0. More precisely $`\#(G\cap[1,x])\le\sum_{m<C^\ast}\pi(x/m)=(H+o(1))\,x/\log x`$ with $`H=\sum_{m<C^\ast}1/m\approx25.47`$.

*Proof.* For $`k\ge20`$ and $`j\le\lfloor k/2\rfloor`$, $`k-j\ge10`$, so $`W_{k-j}=W_{10}`$; for $`j\ge11`$, $`D_j=0`$. Hence $`C_k=C^\ast`$ for $`k\ge20`$, and $`C_k<C^\ast`$ for $`2\le k<20`$ (Computation, exact). Primes are not in $`G`$ ($`f(p)=p-1`$). By Lemma 61.2.3 every $`n\in G\cap[1,x]`$ is $`mP`$ with $`m<C^\ast`$ and $`P\le x/m`$ prime. □

**Corollary 61.2.9 (factor-count cap).** If $`n\in G`$, then $`\Omega(n)\le36`$.

*Proof.* $`2^{\Omega(n)-1}\le m<C^\ast`$ and $`2^{35}=34{,}359{,}738{,}368<C^\ast<2^{36}=68{,}719{,}476{,}736`$. □

**Lemma 61.2.10.** Every cycle of $`f`$ other than $`\{0\}`$ contains an element of $`G`$.

*Proof.* Otherwise the values strictly decrease around the cycle. □

**Remark 61.2.11 (scope).** 61.2.1, 61.2.2, 61.2.3, 61.2.6 and 61.2.10 hold for any non-decreasing integer weights. 61.2.8 and 61.2.9 use $`W_i=W_{10}`$ for $`i\ge10`$; for uncapped primorial weights $`C_k`$ is unbounded and the proof of 61.2.8 does not apply.

- **Grade.** 61.2.1 Theorem (and Computation, exact: no failure for $`n<2^{24}`$; rechecked for $`n<2^{18}`$); 61.2.2 Corollary; 61.2.3 Lemma; 61.2.4 Proposition (finite check); 61.2.5 Theorem, computer-assisted; 61.2.6 Theorem; 61.2.7 Computation; 61.2.8 Theorem ($`H`$ computed as $`\ln C^\ast+\gamma`$); 61.2.9 Corollary; 61.2.10 Lemma.

### 61.3 Census of orbits under capped primorial weights

Range $`2\le n<2^{24}`$ unless stated. Computation (exact). Run twice with independent factoring code for values $`\ge2^{24}`$; identical results.

**Computation 61.3.1 (cycles).** The only cycles other than $`\{0\}`$ entered are
```math
Z(80)=(80,\ 627)\qquad\text{and}\qquad Z(1900)=(1900,\ 3637,\ 3636,\ 20719,\ 20718,\ 33321).
```
The largest orbit value visited is approximately $`4.6\times10^{20}`$.

**Computation 61.3.2 (survival).** 3.2033% of starts survive; 73.13% of survivors end in $`Z(80)`$ and 26.87% in $`Z(1900)`$. The blocks $`B_{20}`$ to $`B_{23}`$ give 3.20%, 3.21%, 3.23%, 3.19%. The share weighted by $`1/n`$ is 2.35%. A second run to $`2^{22}`$ gives 3.205%, split 73.05% and 26.95% (block values in Table 61.9).

**Computation 61.3.3 (survival by property).**

*Table 61.7.*

| Property | Survival rate |
|---|---|
| $`\Omega(n)=1,\dots,13`$ | 3.16% to 3.28% |
| Odd / even | 3.18% / 3.22% |
| Primes | 6.41% of survivors are prime; 6.42% of all starts are prime |
| Start in $`G`$ / not in $`G`$, blocks $`B_{16}`$, $`B_{20}`$, $`B_{23}`$ | 3.20%, 3.24%, 3.21% / 3.16%, 3.19%, 3.19% |

**Computation 61.3.4 (share of the growth set).** The share of $`B_b`$ in $`G`$ is largest near $`b=10`$ (27.9%) and is 18.1% in $`B_{23}`$; least-squares slope −0.7545 points per block over $`10\le b\le23`$ (−0.727 over $`16\le b\le23`$). 2.2% of odd $`n<2^{24}`$ are in $`G`$. In $`B_{12}`$, 62.7% of numbers have $`\Omega\ge3`$; in $`B_{23}`$, 75.7%.

*Table 61.8. Share in $`G`$ within each factor count.*

| $`\Omega(n)`$ | $`B_{12}`$ | $`B_{23}`$ |
|---|---|---|
| 3 | 13.3% | 7.0% |
| 4 | 34.7% | 13.6% |
| 5 | 72.2% | 20.8% |
| 6 | 99.5% | 38.4% |

### 61.4 Binary weights: collapse time

Binary weights satisfy (C), so every orbit reaches 0 (Theorem 60.4.1). Let $`s(n)`$ be the steps to 0 and $`h(n)`$ the least $`r`$ with $`2f^r(n)\le n`$. Computation (exact), $`2\le n<2^{24}`$.

**Computation 61.4.1 (steps to 0).** $`s(n)\le\log_2n+1.68`$, with the largest excess at $`n=641`$ ($`s=11`$); the largest $`s`$ is 22, at $`n=13{,}707{,}758`$; in every block $`\max s\le b+2`$, with equality for $`8\le b\le13`$; block means 5.11 ($`B_8`$), 7.59 ($`B_{16}`$), 8.72 ($`B_{23}`$).

**Computation 61.4.2 (halving).** $`h(n)\le5`$ for every $`n`$ in $`B_b`$, $`15\le b\le23`$. In $`B_{23}`$, 0.65% of starts have $`h(n)\ge3`$.

**Refuted 61.4.3.** The statement $`2f(f(n))\le n`$ for all $`n\ge2`$ (proposed in a literature report of 8 December 2026) fails for 123,083 values below $`2^{24}`$; the smallest is $`29\mapsto28\mapsto15`$.

### 61.5 Basin structure under capped primorial weights

Range $`2\le n<2^{22}`$. Computation (exact) unless stated.

*Table 61.9. Survivors by block.*

| $`b`$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| Survivors | 1 | 3 | 9 | 12 | 35 | 65 | 133 | 265 |
| Rate | 1.562% | 2.344% | 3.516% | 2.344% | 3.418% | 3.174% | 3.247% | 3.235% |

| $`b`$ | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|
| Survivors | 507 | 1,052 | 2,078 | 4,219 | 8,443 | 16,800 | 33,519 | 67,270 |
| Rate | 3.094% | 3.210% | 3.171% | 3.219% | 3.221% | 3.204% | 3.197% | 3.208% |

The 30 smallest survivors are 80, 171, 236, 249, 270, 271, 285, 346, 347, 354, 399, 502, 503, 590, 627, 698, 717, 741, 744, 760, 761, 802, 826, 827, 969, 1047, 1083, 1116, 1117, 1127.

**Proposition 61.5.1 (outer-gap rule; five-factor form).** Under capped primorial weights,
```math
\Omega(n)=3:\ f(n)=5\,(a_3-a_1);\qquad \Omega(n)=5:\ f(n)=209\,(a_5-a_1)+28\,(a_4-a_2).
```
A three-factor number survives if and only if $`5(a_3-a_1)`$ survives.

*Proof.* $`D^{(3)}=(5)`$, $`D^{(5)}=(209,28)`$. □

**Identity 61.5.2.** $`80=5\cdot16`$; $`1900=5\cdot380`$; $`270=5\cdot54`$; $`285=5\cdot57`$; $`590=5\cdot118`$; $`760=5\cdot152`$; $`627=209\cdot3+28\cdot0`$; $`3637=209\cdot17+28\cdot3`$.

**Computation 61.5.3 (cycle entry).** Of the 134,403 survivors below $`2^{22}`$ that are not cycle members, the first cycle member reached is 80 (50.02%), 627 (23.03%), 1900 (15.89%), 3637 (10.42%), 3636 (0.34%), 20719 (0.14%), 33321 (0.11%), 20718 (0.04%). Steps to the cycle: median 7, mean 8.27, maximum 43. The last value before the cycle takes 645 distinct values; the ten most frequent account for 88.2% of survivors.

*Table 61.10. The sixteen most frequent last values before the cycle.*

| Value | Factors | Image | Share of survivors |
|---|---|---|---|
| 285 | 3 · 5 · 19 | 80 | 25.08% |
| 270 | 2 · 3 · 3 · 3 · 5 | 627 | 21.06% |
| 399 | 3 · 7 · 19 | 80 | 9.57% |
| 47109 | 3 · 41 · 383 | 1900 | 6.82% |
| 760 | 2 · 2 · 2 · 5 · 19 | 3637 | 6.69% |
| 741 | 3 · 13 · 19 | 80 | 5.54% |
| 5745 | 3 · 5 · 383 | 1900 | 4.64% |
| 1140 | 2 · 2 · 3 · 5 · 19 | 3637 | 3.38% |
| 171 | 3 · 3 · 19 | 80 | 3.10% |
| 6409 | 13 · 17 · 29 | 80 | 2.27% |
| 1250 | 2 · 5 · 5 · 5 · 5 | 627 | 1.97% |
| 357339 | 3 · 311 · 383 | 1900 | 1.63% |
| 10933 | 13 · 29 · 29 | 80 | 1.05% |
| 1127 | 7 · 7 · 23 | 80 | 0.86% |
| 8043 | 3 · 7 · 383 | 1900 | 0.53% |
| 1901 | 1901 (prime) | 1900 | 0.51% |

*Table 61.11. Table 61.10 grouped by the forms of Proposition 61.5.1 (sums over the listed values only).*

| Form | Image | Listed values | Share of survivors |
|---|---|---|---|
| $`\Omega=3`$, $`a_3-a_1=16`$ | 80 | 285, 399, 741, 171, 6409, 10933, 1127 | 47.47% |
| $`\Omega=5`$, $`a_1=2`$, $`a_5=5`$, $`a_4=a_2`$ | 627 | 270, 1250 | 23.03% |
| $`\Omega=3`$, $`a_3-a_1=380`$ | 1900 | 47109, 5745, 357339, 8043 | 13.62% |
| $`\Omega=5`$, $`a_1=2`$, $`a_5=19`$, $`a_4-a_2=3`$ | 3637 | 760, 1140 | 10.07% |
| Prime, $`p-1`$ | 1900 | 1901 | 0.51% |
| Total | | | 94.70% |

The cycle members $`627=3\cdot11\cdot19`$ and $`33321=3\cdot29\cdot383`$ are of the first and third forms.

**Computation 61.5.4 (images landing in the basins).** For $`v\in B_b`$ let $`d(v)`$ be the number of $`n<2^{22}`$ with $`f(n)=v`$.

*Table 61.12.*

| $`b`$ | Survivors among targets | Share of images that are survivors | Mean $`d`$: survivors / others |
|---|---|---|---|
| 8 | 3.516% | 3.621% | 65.556 / 63.583 |
| 10 | 3.418% | 5.145% | 105.514 / 68.837 |
| 12 | 3.247% | 3.329% | 53.346 / 51.989 |
| 14 | 3.094% | 3.083% | 18.943 / 19.016 |
| 16 | 3.171% | 3.196% | 5.375 / 5.332 |
| 18 | 3.221% | 3.301% | 1.467 / 1.430 |
| 20 | 3.197% | 3.132% | 0.383 / 0.391 |

**Computation 61.5.5 (residue classes).** Range $`2^{20}\le n<2^{22}`$, survival 3.204%. For $`n\equiv0`$ against the other residues: mod 2, 3.244% / 3.164%; mod 3, 3.171% / 3.220%; mod 4, 3.196% / 3.207%; mod 5, 3.240% / 3.195%; mod 7, 3.220% / 3.201%; mod 29, 3.178% / 3.205%; mod 209, 3.315% / 3.203%.

- **Grade.** 61.5.1 Proposition; 61.5.2 Identity; 61.5.3–5 Computation (exact).

### 61.6 Entry values below 4,096

**Computation 61.6.1.** Sampled. For each system of Table 61.13, up to 60,000 starts were drawn without replacement from each of $`B_{14}`$ (all 16,384), $`B_{17}`$, $`B_{20}`$, $`B_{23}`$, seed 20261208, and $`e_{4096}(n)`$ was recorded; orbits that enter a cycle lying wholly above 4,096 are recorded separately. Coarse bins: $`\{0\}`$, $`\{1\}`$, $`[2^i,2^{i+1})`$ for $`1\le i\le11`$; fine bins: width 64. The fate of every $`v<4096`$ is exact. Exact for capped primorial weights, recorded for geometric weights.

*Table 61.13. Survival of the sampled starts.*

| System | $`B_{14}`$ | $`B_{17}`$ | $`B_{20}`$ | $`B_{23}`$ |
|---|---|---|---|---|
| Capped primorial | 3.094% | 3.252% | 3.217% | 3.158% |
| Unit-gap $`\pi`$ | 3.949% | 4.097% | 4.052% | 3.832% |
| Unit-gap $`e`$ | 6.177% | 5.868% | 6.038% | 6.025% |
| Geometric $`e`$ | 26.746% | 26.407% | 26.470% | 26.590% |
| Geometric $`\pi`$ | 33.624% | 33.992% | 34.078% | 33.902% |

*Table 61.14. TV between blocks; permutation null mean; null 95th percentile; $`p`$.*

| System | Coarse, $`B_{17}`$ vs $`B_{20}`$ | Coarse, $`B_{20}`$ vs $`B_{23}`$ | Fine, $`B_{17}`$ vs $`B_{20}`$ | Fine, $`B_{20}`$ vs $`B_{23}`$ |
|---|---|---|---|---|
| Capped primorial | 0.0119; 0.0052; 0.0080; $`p<0.004`$ | 0.0063; 0.0050; 0.0082; $`p=0.22`$ | 0.0218; 0.0179; 0.0208; $`p=0.007`$ | 0.0194; 0.0179; 0.0208; $`p=0.243`$ |
| Unit-gap $`\pi`$ | 0.0114; 0.0051; 0.0081; $`p=0.003`$ | 0.0121; 0.0053; 0.0083; $`p<0.004`$ | 0.0204; 0.0180; 0.0209; $`p=0.083`$ | 0.0194; 0.0179; 0.0210; $`p=0.227`$ |
| Unit-gap $`e`$ | 0.0159; 0.0054; 0.0082; $`p<0.004`$ | 0.0112; 0.0054; 0.0083; $`p=0.003`$ | 0.0247; 0.0179; 0.0208; $`p<0.004`$ | 0.0204; 0.0179; 0.0209; $`p=0.103`$ |
| Geometric $`e`$ | 0.0092; 0.0051; 0.0079; $`p=0.013`$ | 0.0051; 0.0052; 0.0079; $`p=0.49`$ | 0.0176; 0.0181; 0.0211; $`p=0.607`$ | 0.0176; 0.0182; 0.0209; $`p=0.647`$ |
| Geometric $`\pi`$ | 0.0095; 0.0047; 0.0079; $`p=0.01`$ | 0.0037; 0.0051; 0.0082; $`p=0.74`$ | 0.0193; 0.0180; 0.0207; $`p=0.19`$ | 0.0175; 0.0181; 0.0207; $`p=0.633`$ |

For capped primorial weights the coarse TV between $`B_{14}`$ and $`B_{17}`$ is 0.0542.

*Table 61.15. Pooled samples of $`B_{20}`$ and $`B_{23}`$: survival, the survivor share of $`2\le v<4096`$, and the bin-weighted value $`\sum_{\text{bins}}\Pr(e_{4096}\in\text{bin})\cdot(\text{survivor share of the bin})`$.*

| System | Survival | Survivor share of $`2\le v<4096`$ | Bin-weighted value | $`z`$ |
|---|---|---|---|---|
| Capped primorial | 3.188% | 3.053% | 3.022% | 3.3 |
| Unit-gap $`\pi`$ | 3.942% | 4.201% | 4.188% | −4.4 |
| Unit-gap $`e`$ | 6.032% | 6.180% | 6.139% | −1.6 |
| Geometric $`e`$ | 26.530% | 26.356% | 26.301% | 1.8 |
| Geometric $`\pi`$ | 33.990% | 33.781% | 33.611% | 2.8 |

For every system the pooled survival differs from the survivor share of $`2\le v<4096`$ by at most 0.26 percentage points, and from the bin-weighted value by at most 0.38. Under geometric $`\pi`$ weights, 0.007% of the pooled sample enters a cycle lying wholly above 4,096.

### 61.7 Geometric weights with ratio $`\varphi`$, $`e`$ and $`\pi`$

**Proposition 61.7.1.** Under geometric and unit-gap geometric weights with ratio $`\varphi`$, every orbit reaches 0.

*Proof.* Geometric: $`W_1-W_0=\varphi-1<1`$, $`W_{m-1}-W_0=\varphi^{m-1}-1\le2^{m-1}`$. Unit-gap: $`W_1-W_0=1`$, $`W_{m-1}-W_0=\sum_{t=0}^{m-2}\varphi^t\le2^{m-1}-1`$. Both satisfy (C); apply Theorem 60.4.1. □

**Computation 61.7.2 (where (C) fails).** Recorded: geometric $`e`$, first gap 1.718 > 1; geometric $`\pi`$, first gap 2.142 > 1; unit-gap $`e`$, $`m=4`$, $`W_3-W_0=11.107>8`$; unit-gap $`\pi`$, $`m=3`$, $`W_2-W_0=4.142>4`$. Exact: capped primorial, $`m=3`$, $`5>4`$ (60.4.2).

**Computation 61.7.3 (census).** Range $`2\le n<2^{22}`$; recorded (exact for capped primorial weights); caps $`10^{24}`$ on values and 3,000 steps, not reached. Under both $`\varphi`$ systems, $`f(n)<n`$ for every $`2\le n<2^{18}`$ and every start reaches 0.

*Table 61.16.*

| System | Survival | Share in $`G`$ | Cycles | Largest value visited |
|---|---|---|---|---|
| Geometric $`e`$ | 26.605% | 17.05% | 4 | $`2.77\times10^{9}`$ |
| Geometric $`\pi`$ | 34.148% | 25.12% | 24 | $`2.18\times10^{12}`$ |
| Unit-gap $`e`$ | 5.987% | 4.14% | 2 | $`5.66\times10^{8}`$ |
| Unit-gap $`\pi`$ | 3.978% | 8.41% | 5 | $`2.93\times10^{10}`$ |
| Capped primorial | 3.205% | 20.10% | 2 | $`4.61\times10^{20}`$ |

*Table 61.17. Survival by block, $`10\le b\le21`$.*

| $`b`$ | Geometric $`e`$ | Geometric $`\pi`$ | Unit-gap $`e`$ | Unit-gap $`\pi`$ | Capped primorial |
|---|---|---|---|---|---|
| 10 | 27.441% | 35.059% | 6.250% | 4.688% | 3.418% |
| 11 | 25.830% | 34.424% | 6.201% | 4.199% | 3.174% |
| 12 | 27.393% | 34.888% | 5.786% | 4.248% | 3.247% |
| 13 | 25.720% | 34.509% | 6.128% | 3.821% | 3.235% |
| 14 | 26.746% | 33.624% | 6.177% | 3.949% | 3.094% |
| 15 | 26.569% | 34.296% | 6.055% | 3.824% | 3.210% |
| 16 | 26.559% | 34.296% | 5.962% | 4.068% | 3.171% |
| 17 | 26.524% | 34.239% | 5.938% | 4.041% | 3.219% |
| 18 | 26.713% | 34.164% | 5.964% | 3.974% | 3.221% |
| 19 | 26.719% | 34.114% | 5.927% | 3.972% | 3.204% |
| 20 | 26.626% | 34.140% | 5.997% | 4.002% | 3.197% |
| 21 | 26.560% | 34.148% | 6.001% | 3.964% | 3.208% |

*Table 61.18. Cycles, with the share of survivors ending in each.*

| System | Cycle | Share |
|---|---|---|
| Geometric $`e`$ | (5, 7, 10) | 53.42% |
| | (112, 268, 415, 134) | 45.13% |
| | (3) | 1.45% |
| | (2) | below 0.01% |
| Geometric $`\pi`$ | (89, 188, 399, 142, 148, 310, 257, 548, 1197, 507) | 59.99% |
| | (364) | 18.25% |
| | (137, 291, 201) | 16.90% |
| | (90) | 4.30% |
| | (3060, 4858) | 0.53% |
| | 19 further cycles | 0.03% in total |
| Unit-gap $`e`$ | (56) | 91.01% |
| | (480, 787, 786) | 8.99% |
| Unit-gap $`\pi`$ | (236) | 33.07% |
| | (156, 157) | 21.14% |
| | (268, 269) | 21.05% |
| | (244) | 20.45% |
| | (756) | 4.29% |
| Capped primorial | (80, 627) | 73.05% |
| | (1900, 3637, 3636, 20719, 20718, 33321) | 26.95% |

The geometric-$`\pi`$ cycles include (230058, 383450), (228078, 380150) and the fixed point 224430, which lie wholly above 4,096.

**Identity 61.7.4.** Where $`W_1-W_0=1`$ (unit-gap geometric and capped primorial weights), $`f(p)=p-1`$ for every prime $`p`$; the cycle steps $`157\mapsto156`$, $`269\mapsto268`$, $`787\mapsto786`$, $`3637\mapsto3636`$, $`20719\mapsto20718`$ are of this form. Under geometric $`e`$ weights, $`f(2)=\mathop{\mathrm{rd}}\nolimits (e-1)=2`$ and $`f(3)=\mathop{\mathrm{rd}}\nolimits (2(e-1))=3`$. Under unit-gap $`e`$ weights, $`f(56)=\mathop{\mathrm{rd}}\nolimits \bigl(5(e^2+e+1)\bigr)=\mathop{\mathrm{rd}}\nolimits (55.54)=56`$.

- **Grade.** 61.7.1 Proposition; 61.7.2 Computation (recorded; exact for the primorial row); 61.7.3 Computation (recorded); 61.7.4 Identity.

### 61.8 Prime pairs and prime gaps

Capped primorial weights throughout.

**Theorem 61.8.1 (gap-$`g`$ pair powers).** Let $`p`$ and $`q=p+g`$ be primes, $`r,s\ge1`$, $`k=r+s`$, $`\mu=\min(r,s)`$. Then
```math
f\bigl(p^rq^s\bigr)=g\sum_{j=1}^{\mu}D^{(k)}_j ,
```
which does not depend on $`p`$. For $`k\ge20`$ the right side equals $`g\sum_{j=1}^{\min(\mu,10)}(W_{10}-W_{j-1})`$, which does not depend on $`k`$.

*Proof.* The sorted list is $`r`$ copies of $`p`$, then $`s`$ copies of $`q`$. In pair $`j`$, $`a_j=p`$ if and only if $`j\le r`$, and $`a_{k+1-j}=q`$ if and only if $`j\le s`$; the pair contributes $`gD^{(k)}_j`$ for $`j\le\mu`$ and 0 otherwise. The case $`k\ge20`$ is the computation in the proof of 61.2.8. □

There are 630 patterns $`(k,r)`$ with $`2\le k\le36`$; by 61.8.1 the fate of $`p^rq^{k-r}`$ is the same for every prime pair with gap $`g`$, and these patterns represent every $`k`$. A gap is realized if $`g`$ is even, or $`g`$ is odd and $`g+2`$ is prime (pair $`(2,g+2)`$).

**Computation 61.8.2 (pattern census, $`1\le g\le200`$).** Exact: for each $`g`$ and pattern, the orbit of the image was followed to 0 or a cycle. Full table: `research/kaprekar/data/gap_spectrum_exact.csv`.

*Table 61.19. Selected realized gaps.*

| $`g`$ | Pair type | Three-factor numbers survive | Surviving patterns (of 630) | Fewest factors |
|---|---|---|---|---|
| 1 | (2, 3) | no | 52 | 11 |
| 2 | twin | no | 52 | 9 |
| 3 | (2, 5) | no | 2 | 5 |
| 4 | cousin | no | 4 | 8 |
| 5 | (2, 7) | no | 48 | 13 |
| 6 | sexy | no | 2 | 14 |
| 8 | | no | 4 | 8 |
| 9 | (2, 11) | no | 2 | 16 |
| 10 | | no | 38 | 18 |
| 11 | (2, 13) | no | 1 | 6 |
| 12 | | no | 7 | 8 |
| 14 | | no | 4 | 8 |
| 16 | | yes | 50 | 3 |
| 18 | | no | 46 | 9 |
| 20 | | no | 4 | 8 |
| 30 | | no | 2 | 9 |
| 54 | | yes | 4 | 3 |
| 57 | (2, 59) | yes | 48 | 3 |
| 118 | | yes | 42 | 3 |

**Corollary 61.8.3 (twin pairs).** For every twin prime pair $`(p,p+2)`$: (1) $`p^4(p+2)^5`$ and $`p^5(p+2)^4`$ survive (image 20,485,002); (2) for every $`k\ge12`$, $`p^2(p+2)^{k-2}`$ and $`p^{k-2}(p+2)^2`$ survive (image 25,878,772,914); (3) every other $`p^r(p+2)^s`$, $`r,s\ge1`$, reaches 0.

*Proof.* 61.8.1 and 61.8.2 for $`g=2`$: the 52 surviving patterns are exactly those of (1) and (2) with $`k\le36`$; 61.8.1 extends (2) and (3) to every $`k`$. □ Direct check: $`3^5\cdot5^4=151{,}875`$, $`3^4\cdot5^5=253{,}125`$, $`3^{10}\cdot5^2=1{,}476{,}225`$ and $`3^2\cdot5^{10}=87{,}890{,}625`$ survive.

**Corollary 61.8.4 (three-factor numbers by outer gap).** A three-factor number with outer gap $`g`$ survives if and only if $`5g`$ survives (61.5.1). The realized $`g\le200`$ for which this holds are 16, 54, 57, 118, 152 (four of the 100 even $`g\le200`$). Of all $`g\le800{,}000`$, 3.258% satisfy it; of even $`g\le800{,}000`$, 3.202%.

**Corollary 61.8.5 (gaps with no surviving pattern).** For $`g\in\{56,62,88,94,96,126,130,132,146,158,162,178,190\}`$ and $`g\in\{65,125,191\}`$ (pairs $`(2,67)`$, $`(2,127)`$, $`(2,193)`$), every gap-$`g`$ pair power reaches 0. These are all realized $`g\le200`$ with this property.

**Computation 61.8.6 (starts containing a prime pair).** Exact. Range $`2^{20}\le n<2^{22}`$, survival 3.204%. A start contains a gap-$`g`$ pair if two of its distinct prime factors differ by $`g`$. Of the 48 gaps $`1\le g\le63`$ with at least 200 such starts, none has $`|z|\ge3`$ against the overall rate; the standard deviation of the 48 values of $`z`$ is 1.22. Full table: `research/kaprekar/data/gap_spectrum_data.csv`.

*Table 61.20. Selected gaps.*

| $`g`$ | Starts with a gap-$`g`$ pair | Survival | $`z`$ |
|---|---|---|---|
| 1 | 524,288 | 3.217% | 0.5 |
| 2 | 306,137 | 3.183% | −0.7 |
| 4 | 203,324 | 3.222% | 0.5 |
| 6 | 139,848 | 3.239% | 0.7 |
| 8 | 162,803 | 3.230% | 0.6 |
| 12 | 94,507 | 3.218% | 0.2 |
| 16 | 89,615 | 3.222% | 0.3 |
| 30 | 43,909 | 3.045% | −1.9 |
| 54 | 32,895 | 3.359% | 1.6 |
| 57 | 26,658 | 3.057% | −1.4 |

By twin pair: (3, 5), 209,715 starts, 3.175%; (5, 7), 59,919, 3.283%; (11, 13), 20,112, 3.038%; larger pairs, 16,391, 3.093%.

**Computation 61.8.7 (twin primes).** Exact. Twin primes in $`[2^{20},2^{22})`$: 38,920, survival 3.160%; other primes: 175,002, 3.128%. In $`[4096,2^{22})`$: twin primes 55,776, 3.166%; other primes 239,607, 3.168%; upper twins 3.216%, lower twins 3.116%. $`Z(1900)`$ contains the twin prime 20719 (with 20717); $`Z(80)`$ contains none.

**Computation 61.8.8 (orbits passing a value of a given kind).** Exact. Range $`2^{20}\le n<2^{22}`$; a start is counted if its orbit passes, at a value $`\ge4096`$ that is not a cycle member, a value of the stated kind.

*Table 61.21.*

| Kind of value passed | Starts | Survival if passed | Otherwise |
|---|---|---|---|
| Twin prime | 11.58% | 4.164% | 3.078% |
| Prime that is not a twin | 26.47% | 2.705% | 3.384% |
| Number containing a twin pair | 62.86% | 3.287% | 3.063% |
| Number containing a gap-4 pair | 39.76% | 3.554% | 2.973% |
| Number containing a gap-6 pair | 33.42% | 3.165% | 3.223% |

Over $`1\le g\le63`$ the passing comparison gives $`|z|\ge3`$ for 44 of 48 gaps, with both signs (standard deviation of $`z`$ 41.4). Starts passed through twin primes 261,059 times and through other primes 788,987 times. Of the 10,332 twin-prime passages on surviving orbits, 3,560 (34.5%) are at the single value 29,641,879, and 45.8% at five values (29,641,879; 344,249; 12,919; 6,089; 37,547). The per-start and per-prime rates are those of 61.8.6 and 61.8.7.

- **Grade.** 61.8.1 Theorem; 61.8.2 Computation (exact); 61.8.3 and 61.8.5 Theorem, computer-assisted; 61.8.4 Corollary (lists and shares exact); 61.8.6–8 Computation (exact).

### 61.9 Golay codewords (control)

**Computation 61.9.1.** Sampled. The 4,095 nonzero codewords of the extended binary Golay code $`[24,12,8]`$, generated by $`G=[I_{12}\mid B]`$ with $`B`$ the bordered quadratic-residue matrix (`golay_standard.py`; coordinate $`k`$ is bit $`k`$ of the integer), against 4,096 integers uniform on $`[1,2^{24})`$, seed 20261207; weight enumerator 1, 759, 2,576, 759, 1 checked. Binary weights: mean steps to 0 8.611 against 8.575 (Welch $`p=0.45`$), maximum 17 against 19. Capped primorial weights: 3.49% against 3.12% never reach 0 (two-proportion $`p=0.35`$); the 143 Golay survivors end in $`Z(80)`$ (103) and $`Z(1900)`$ (40). The reversed bit reading gives no difference at $`p<0.01`$. The Golay set is not distinguished from the control.

### 61.10 Literature

**Logged 61.10.1.** A literature search on 8 December 2026 (web index; automated OEIS queries unavailable) returned no prior statement of this map or its cycles. A search record, not a proof of novelty; a manual OEIS search is pending.

**Computation 61.10.2 (OEIS).** $`f(2),\dots,f(21)`$ = 1, 2, 0, 4, 1, 6, 0, 0, 3, 10, 5, 12, 5, 2, 0, 16, 5, 18, 15, 4. A243981 (minimum range of a factorization of $`n`$, excluding $`\{n\}`$) agrees for $`2\le n\le11`$ and differs at $`n=12`$ (1 against 5). A046665 (largest minus smallest prime divisor) agrees on products of two distinct primes and differs on primes.

### 61.11 Corrections

**Correction 61.11.1 (noise floor).** The session record of 8 December gave a noise floor of 0.006–0.007 for the coarse TV between blocks, measured by splitting one block's sample into halves; that overstates the floor for two full samples. The permutation null of Table 61.14 replaces it (capped primorial, $`B_{20}`$ vs $`B_{23}`$: null mean 0.0050, 95th percentile 0.0082). The conclusion for capped primorial weights stands ($`p=0.22`$).

**Correction 61.11.2 (logarithmic density).** A note proposed stating the 3.2% as a logarithmic density. None has been measured: the $`1/n`$-weighted survival below $`2^{24}`$ is 2.35% (Open 61.12(2)).

### 61.12 Opens

**Open 61.12.**
1. Under capped primorial weights the only cycles other than $`\{0\}`$ are $`Z(80)`$ and $`Z(1900)`$. Verified below $`2^{24}`$.
2. The survival rate of $`B_b`$ converges as $`b\to\infty`$ (natural density of survivors); $`B_{12}`$ to $`B_{21}`$ lie in $`[3.094\%,3.247\%]`$. The existence and value of the logarithmic density are likewise open.
3. Under binary weights, $`h(n)\le5`$ for every $`n\ge2^{15}`$. Verified below $`2^{24}`$.
4. The size of $`E_9`$.
5. Under unit-gap geometric weights with ratios $`e`$ and $`\pi`$, the coarse entry-value distributions of $`B_{20}`$ and $`B_{23}`$ differ beyond the permutation null ($`p=0.003`$, $`p<0.004`$); whether they converge is open.
6. Write the certificate for this supplement.

**Against Open 60.7.** 60.7(3) is narrowed: the growth set is described (61.2.5–61.2.9), every nonzero cycle meets it (61.2.10), and the values from which survivors enter the cycles are tabulated (61.5.3); a characterization of the survivors remains open. 60.7(4): each of the four geometric systems of 61.7 that violates (C) has a cycle other than 0 below $`2^{22}`$; consistent with a yes, not a proof. 60.7(5) is unchanged.

### 61.13 Computation record

| Computation | Range | Method | File |
|---|---|---|---|
| Census, capped primorial and binary (61.3, 61.4, 61.2.7) | $`2\le n<2^{24}`$ | Smallest-prime-factor sieve below $`2^{24}`$, `sympy.factorint` above; linked computer, Claude Science plugin; repeated with independent factoring code | `kaprekar_dyadic_blocks.csv`, `kaprekar_survey_2e24.json`, `kaprekar_trends.png` (session work folder) |
| Census, capped primorial and geometric (61.5, 61.7, 61.8) | $`2\le n<2^{22}`$ | Sieve below $`2^{22}`$; Miller–Rabin (bases up to 41) and Pollard–Brent above; 90-digit decimal arithmetic for geometric weights; caps $`10^{24}`$ and 3,000 steps, not reached | Session record, 8 December 2026 |
| Entry values (61.6) | Samples of $`B_{14},B_{17},B_{20},B_{23}`$ | Seed 20261208; permutation seed 1; 300 shuffles | `research/kaprekar/data/funnel_by_constant.json` |
| Pair patterns and gap data (61.8) | $`1\le g\le200`$; $`2^{20}\le n<2^{22}`$ | As above | `research/kaprekar/data/gap_spectrum_exact.csv`, `gap_spectrum_data.csv` |
| Golay control (61.9) | 4,095 codewords, 4,096 controls | Standard library; seed 20261207 | `golay_map_experiment.py` |

The files under `research/kaprekar/data/` are byte-identical to the run outputs (SHA-256 in `research/kaprekar/README.md`).

### Grade and scope
- **Grades.** 61.1 Definitions; 61.2.1, 61.2.6, 61.2.8 Theorem; 61.2.5 Theorem, computer-assisted; 61.2.2, 61.2.9 Corollary; 61.2.3, 61.2.10 Lemma; 61.2.4 Proposition; 61.2.7 Computation; 61.3 Computation (exact); 61.4.1–2 Computation; 61.4.3 Refuted; 61.5.1 Proposition; 61.5.2 Identity; 61.5.3–5 Computation; 61.6.1 Computation (sampled); 61.7.1 Proposition; 61.7.2–3 Computation (recorded); 61.7.4 Identity; 61.8.1 Theorem; 61.8.3, 61.8.5 Theorem, computer-assisted; 61.8.4 Corollary; 61.8.2, 61.8.6–8 Computation; 61.9.1 Computation (sampled); 61.10.1 Logged; 61.10.2 Computation; 61.11.1–2 Correction; 61.12 open.
- **New here, as far as we know** (61.10.1): the cofactor identity and the density-zero theorem for the growth set of this map; the outer-gap rule and the pair-power theorem with the twin-pair families; the census of survival under capped primorial and geometric weights.
- **Not new.** Kaprekar's routine (Kaprekar 1949–1955); the counting of $`mP`$ with bounded $`m`$ by $`\pi(x/m)`$; total-variation distance and permutation tests; Miller–Rabin and Pollard–Brent; the sequences A243981 and A046665.

**Floor, 9 December 2026 (base-free Kaprekar, continued).** Supplement 61 is filed without a certificate; its exact claims are recorded with ranges, methods and seeds (61.13), and its data files are in `research/kaprekar/`. The growth set is proved to have density 0 under the capped primorial weights and is described exactly for three to five factors; a two-step halving lemma is refuted; an earlier noise floor is corrected. Opens 61.12(1)–(6) are added; Open 60.7(3) is narrowed.

---

## R. Registry 1–159 (Master 11)

Index of `docs/RECORD-PART-1-FOUNDATIONS.tex`, 11 September 2026. The statement and the proof, where there is one, are in that file. Entries 4 and 86 are vacant.

**Correction after that compilation.** Registry 157 records λ(720720) = 5!. The value is 60. Registry 10 grades φ(5040) = |W(F₄)| as Theorem. Registry 158 grades the same equality as not settled. Correction 20.2 closes it: the integers are equal, the groups are not isomorphic. The last column points to where each tested entry was regenerated (Supplements 9, 15–26); a blank means not tested.

| # | Statement | Status (Master 11) | Check, 29 Sep; 54 for Logged |
|---|---|---|---|
| 1 | log₂ 3 convergent denominators vs. framework integers | Logged | 26.B (exact CF; 53=41+12 by recurrence; 306 not rare) |
| 2 | Primitive-root mechanism for Entry 1 | Refuted |  |
| 3 | Core-cell corner identity 2·41+1=83=41+42 | Theorem | ✓ 26.A |
| 4 | (queue, no claim) | — |  |
| 5 | Cell family 11,29,41 from 2p+1=p+k | Theorem | ✓ 26.A |
| 6 | 167 double-appearance; primitive-root pattern | Refuted |  |
| 7 | Base-rate correction to Entry 5 (Euler density) | Correction |  |
| 8 | Mod-5 obstruction for Sophie Germain chains | Theorem | ✓ 26.A |
| 9 | Fixed point r≡-1 of r→2r+1 mod p | Theorem | ✓ 26.A |
| 10 | φ(5040)=1152=/Wg(F_4)/ | Theorem | 20.2 (integers equal; groups not isomorphic) |
| 11 | CRT decomposition of (ZZ/5040)^× | Theorem | ✓ 9.1, 16.7 |
| 12 | Wg = right mult. by Hurwitz unit q_H, order 6 | Theorem | ✓ 20.3; on Λ₂₄, 56.3 |
| 13 | Central Dichotomy: cells vs. edges as Wg(F_4)-sets | Theorem | regraded 26.A (no W(F₄) action on residues) |
| 14 | Twin-admissible product grid, 360 on 5040 | Theorem | ✓ 26.A; constellations 58.3, 58.6 |
| 15 | Admissible box multiplicativity up the ladder | Theorem | ✓ 26.A; ladder vs. Hardy–Littlewood, 58.6 |
| 16 | Klein-four character localization of the core orbit | Computational | ✓ 21.1 (base rate ~40%) |
| 17 | Heegner–Euler prime cells p∈11,17,41 | Theorem | ✓ 20.8; 26.C |
| 18 | Octavian E_8: 240 units, exact root profile | Computational | ✓ 19.4 |
| 19 | R_h,R_h_0 order 6, forty 6-cycles | Computational | ✓ 19.4 |
| 20 | Order-12 obstruction: octavian units order ∈1,2,3,4,6 | Theorem | ✓ 19.4 |
| 21 | Double right-mult. bound (all 57,600 pairs) | Computational | ✓ 19.5 |
| 22 | Bimultiplication reaches order 12 in class Φ_3^2Φ_12 | Computational | widened 19.6 |
| 23 | Theorem 5.6: R_h conjugate to c^5, zeta_6-regular | Theorem | ✓ 19.7 |
| 24 | Totient anchor does not lift to E_8 | Theorem | moot 20.2 |
| 25 | E_8 theta =E_4; D_4 theta and 24σ | Cited | ✓ 19.11 |
| 26 | Leech theta =E_4^3-720Δ; 196560 minima | Cited | ✓ 19.11 |
| 27 | Golay code [24,12,8], weight enumerator | Computational | ✓ 19.8 |
| 28 | Steiner system S(5,8,24) from the octads | Computational | ✓ 19.8 |
| 29 | M_24=Aut(Golay); order factorization | Cited |  |
| 30 | Octad cut of the 196560 minimal vectors | Computational | ✓ 19.10 |
| 31 | V_Lat vs. V^natural: 196884 two ways | Cited+Comp. | ✓ 19.11 |
| 32 | Circulating systematic Golay matrix invalid (179) | Correction | resolved 22.1.2 (Golay standard) |
| 33 | Supersingular primes = primes dividing /Mon/ | Cited | ✓ 20.8 |
| 34 | 196883=47·59·71; McKay +1 | Computational | ✓ 20.8, 21.3 |
| 35 | Largest-prime ladder 3→7→23→71 | Computational | ✓ 21.3 |
| 36 | Framework-71 vs. Monster-71: the 53 tell | Logged | 54.1 |
| 37 | Heegner → j-function → Monster chain | Cited | ✓ 21.4 |
| 38 | Rabinowitsch primes = three largest Heegner numbers | Cited | ✓ 20.8, 21.4 |
| 39 | e^πsqrt163=640320^3+744-ε (40 digits) | Computational | ✓ 20.8 |
| 40 | Excluded: fine-structure fit; 403-lock; orbit-unzip | Refuted |  |
| 41 | Pisano skeleton; π(5040)=240 | Computational | ✓ 20.7 |
| 42 | Pisano fixed points 24,120,600,3000=24·5^k | Computational | ✓ 20.7 |
| 43 | Wall–Sun–Sun scan empty to 10^6; near-miss null | Comp.+Cited | ✓ 20.7 |
| 44 | HHH/(1+i)HHHcongFF_4, generator ω | Computational | ✓ 19.9; layer of Λ_H, 56.2 |
| 45 | Hexacode [6,3,4]_4 | Computational | ✓ 19.8; middle layer of Λ_H, 56.2 |
| 46 | Golay in MOG coordinates (Curtis) | Computational | ✓ 19.8 |
| 47 | Binary Leech in MOG coordinates: full certificate | Computational | ✓ 19.10 |
| 48 | Genus of X_0(p)^+: Ogg instance check | Computational | ✓ 20.8 |
| 49 | 53,83 genus 1; anchor genus split | Computational | ✓ 20.8 |
| 50 | Genus-weaving law fails at 97 (genus 3) | Refuted | ✓ 20.8 (refutation stands) |
| 51 | No blockwise Hurwitz dictionary on binary coords | Refuted | as tested; conclusion corrected, 56.9 |
| 52 | Octonionic Leech over the octavian ring | Theorem | ✓ 20.5 (opposite bars) |
| 53 | One-unit diagonal symmetries of Lat_OO are ±1 | Computational | ✓ 20.5, 56.5 |
| 54 | B_u(x)=(xbar u)u=x (Artin); in-session retraction | Correction | ✓ 20.4 |
| 55 | Icosian ring is E_8; correct golden form | Comp.+Cited | ✓ 20.6 |
| 56 | C_11 dies at 13#; C_29,C_41 survive | Computational |  |
| 57 | φ(720720)=138240; wheel sieve validated | Computational | ✓ 20.7 |
| 58 | 911→1823→196884 retrodictive; blind criterion | Logged | 54.2 |
| 59 | `AdmissibleBox` fiber double-count (8640→360) | Correction |  |
| 60 | Filter-stack vacuity; GS–DR mod-9 collapse | Lemma | ✓ 21.5; 25.2 |
| 61 | Signed-character repair: core sum =+1 | Correction | ✓ 21.6 |
| 62 | 196884=2^2 3^3 1823; 1823 is the +1 artifact | Computational | ✓ 20.7 |
| 63 | Wilson PL(7) table cong our Cayley–Dickson oracle | Computational | ✓ 20.4 |
| 64 | Transfer-dictionary count =1344=2^6·21 | Computational | ✓ 20.4 |
| 65 | Wilson's generators do not transfer automatically | Refuted | ✓ 20.4 (1 in 7) |
| 66 | Native 3-cycle + compound generators of Lat_OO | Computational | resolved 23.3 ($`H\cong 2{\cdot}A_8`$, diagonal) |
| 67 | Period spectrum of p = divisor lattice of p-1 | Theorem | ✓ 26.A |
| 68 | Base 2 is the structural base (Mersenne / Fano 7) | Computational |  |
| 69 | Anchors carry no C_3/C_6 (3∤ p-1) | Computational |  |
| 70 | Universal involution -1 on every anchor spectrum | Logged | promoted: Theorem 7.15 |
| 71 | Fiber involution t_0=4159, unique given -I criterion | Computational | ✓ 26.A (via R92) |
| 72 | Totient anchor is the 24-cell symmetry tower | Correction |  |
| 73 | Isoclinic 60^circ rotation is generic to C_6× C_6 | Computational | ✓ 26.A |
| 74 | Brocard relation 7!+1=71^2 | Theorem | ✓ 9.2 |
| 75 | Multiplication by 71 is the grid transpose | Theorem | ✓ 26.A |
| 76 | Plane selectors: T a half-turn of one hexagonal plane | Computational |  |
| 77 | w is isoclinic ω-multiplication | Computational |  |
| 78 | Operator group = symplectic L-function family | Computational |  |
| 79 | Family primes 2,3,5,7 disjoint from cell primes | Computational |  |
| 80 | Lanes race, driven by low-lying zeros | Logged | 54.3 |
| 81 | 4159=2^12+2^6-1 fails forward-blind on 13# | Correction |  |
| 82 | f(81)=163·41 is the discriminant identity, tautological | Correction |  |
| 83 | Robin's theorem is common cause, not a connection | Correction |  |
| 84 | ω-side and φ-side are E_8-siblings | Computational |  |
| 85 | Fricke class-number bridge to supersingularity | Refuted |  |
| 86 | (queue, no claim) | — |  |
| 87 | Factorial-prime sandwich 7!±1; Brown lane | Logged | 54.4; Correction 54.1 |
| 88 | Complete decomposition of 5040 (structural vs. fishing) | Computational |  |
| 89 | Genus tabulation: g(X_0(p)^+)=0⇔ supersingular | Computational | ✓ 20.8 |
| 90 | Twin splitting law in ZZ[ω] and ZZ[i] | Theorem | ✓ 26.A; mod-3 axis of the prime word, 58.3 |
| 91 | 72 is the unique Brocard twin-pivot among 11 divisors | Computational |  |
| 92 | Fiber-involution uniqueness is generic given -I | Lemma | ✓ 26.A |
| 93 | e^π e floor-lock onto 72; mantissa error | Refuted |  |
| 94 | ``Route to zero'' e^π e-5040 vs. 73^2-5040=17^2 | Refuted |  |
| 95 | Oscillator-24 bridge to V^natural (reaffirmation) | Refuted |  |
| 96 | G_2 Coxeter k=6 extends the cell family | Refuted |  |
| 97 | 73^2-5040=17^2; base rate 6/18 on n=71..88 | Logged | 54.5; Correction 54.2 |
| 98 | 5040/9+1=561, smallest Carmichael; unique among 60 divisors | Logged | 54.6; Correction 54.3 |
| 99 | 13 divides 22/43 Carmichael numbers below 10^6 | Logged | 54.7 |
| 100 | Cell gaps overlap 3-of-4 exceptional Coxeter numbers | Logged | 54.8 |
| 101 | Three primes 17,53,71 satisfy p≡8±od9 | Logged | 54.9 |
| 102 | 17-cell 17,29,47,59; base rate 13/42 | Computational |  |
| 103 | 53 unique non-anchor spanning collapsed + surviving cells | Computational |  |
| 104 | Rank of apparition alpha(13)=7 fits existing formula | Computational |  |
| 105 | Grid-transpose visualizer used unfloored b=r/71 | Correction |  |
| 106 | Goldberg GP(12,6) has V=5040 | Computational |  |
| 107 | 71-walk of length 71 terminates at (1,0) on every 5040-torus | Theorem | ✓ 26.A |
| 108 | Rectangular coverings 12×420, 144×35, 72×70 | Computational |  |
| 109 | Unit occupancy on 72×70 is 24×48; 16×72 tiling fails | Comp.+Refuted |  |
| 110 | Sandwich S(N)=p:(p-1)/ N, (p+1)/ N; S(7!) census | Computational | ✓ 9.4, 17.2 |
| 111 | Disc-primes 43,67,163 enter S(N) by adjoining the previous cell | Computational |  |
| 112 | 31∈ S(2·7!) is the only new sandwich prime at that step | Computational |  |
| 113 | Cell incidence: hub 41, SG rays, 17-cell breaks at 47 | Computational |  |
| 114 | Heegner split: 2,3,5 divide 7!; 11,17,41 are unit cells | Computational |  |
| 115 | w=F_2·80+1=1361; 11^3+30=1361 | Computational | ✓ (17·80+1 = 11³+30 = 1361) |
| 116 | F_4-F_2=13·7!; F_4≡17±od7! | Computational |  |
| 117 | 7(89^2-1)=11·7!; 89∈ S(55440) | Computational |  |
| 118 | Wagstaff W(3),W(5),W(7)=3,11,43 is the lvert drvert walk from 3 | Computational |  |
| 119 | At p=5 and p=7 both 2^p±1 sides land on this ring | Computational |  |
| 120 | NMC census: 17 the only cell-triple; 11-ray W-only; 41,71 silent | Computational |  |
| 121 | New Mersenne Conjecture (if-two-then-three) | Cited |  |
| 122 | lvert j(-163)rvert^1/3=640320=960·23·29 | Logged | 54.10 |
| 123 | Ramanujan almost-integers for -43,-67 are ≡24±od7! | Logged | 54.10; Proposition 54.4 |
| 124 | Mills P_3=w=1361; P_2=11; P_4 leaves the ring | Logged+Refuted | 54.11 |
| 125 | 167 is SG^2(41) and a Wagstaff exponent; not merged | Logged | 54.12 |
| 126 | f(81)=163·41 remains Correction 82; not 163-discovery | Correction |  |
| 127 | Euler-11 spine n=0..9 is the Wagstaff/NMC/cell run including 31 | Computational |  |
| 128 | w≡83≡12±od71 | Computational | ✓ (1361 ≡ 83 ≡ 12 mod 71) |
| 129 | GP(12,6) face count: F=2522=12 pent +2510 hex, not 5042 | Correction |  |
| 130 | t_0(80)=4159 is not a Mersenne prime; M_7 is the 2-power freeze | Correction |  |
| 131 | CRT lift 4159≡127±od1008; column lock iff W/4032 | Computational |  |
| 132 | Niemeier census: A_6^4 unique h=7; kissing 196560=39·7!; cell primes not h | Computational |  |
| 133 | 6·83-7·71=1 reduces to 6·12=8·9=71+1; 127=T(6,7) | Computational |  |
| 134 | 1008=T(24,12)=4T(12,6); w≡1±od16, order 6 on ZZ/1008 | Computational |  |
| 135 | Chaitin Omega excluded; Liouville L is the n! ladder in base 10 | Logged+Refuted | 54.13 |
| 136 | Three jobs of n!; digit 5041 of L is 0; ord_71(10)=35, ord_83(10)=41 | Computational |  |
| 137 | Liouville gaps; Euclid–Euler 1^p0^p-1; t_0 binary 10^61^6 inverted | Computational |  |
| 138 | 37×3=111=M_7-2^4; insert bit 16 recovers 127; 1008+6·17=1110 | Computational |  |
| 139 | 37=Φ_3(10)/3 spine; 3·37+2^4=M_7; 9k+1 contains 28,37,73; 816∤37 | Computational |  |
| 140 | 37=N(3,4) split hex period; N(1,b)=Φ_3(b); product is N(-1,11) not N(1,10) | Computational |  |
| 141 | Eisenstein census: 5041=N(71,0); 127=N(6,7); w inert; P(7) a norm, 6 not | Computational |  |
| 142 | Circulation (ZZ/9)^×; 816 tail for p≡9,26±od100; N(9) not perfect; 6·28=168 | Computational |  |
| 143 | Correction: N(9)=130816 is Euclid–Euler form, not an even perfect number | Correction |  |
| 144 | W_p=(2^p+1)/3 for odd p; W_5=11, W_7=43; Fermat not this +1; NMC not a factory | Computational |  |
| 145 | Centered 9-gon at W_p is Euclid–Euler; 3W-2=M_p; Jacobsthal; NMC last triple 127 cited | Cited+Computational |  |
| 146 | Jacobsthal J_n and companion j_n: odd n is the W/M pair; gcd=J_gcd; J_12=w+4 logged | Computational |  |
| 147 | Mersenne census: M_p≡7±od12; MM_3=M_7=127; only M_2,M_3/5040; LL at 7 | Cited+Computational |  |
| 148 | Side quest: no 5040 shortcut for Mersenne; M_pmod5040 has four values by pmod12 | Computational |  |
| 149 | Neighborhood: M_2q-1-N(q)=M_q-1; double landings (7,13),(31,61); M_7-11^2=3! | Computational |  |
| 150 | Figurate census: M_3,M_7 centered hex; tri=hex=c9=N(q); exponent Δ=±1 from n! at 3,5,7 | Computational |  |
| 151 | Future Mersenne wall: NMC form and 2q-1 die after 127; remaining filter is prime + not SG; no next p | Computational |  |
| 152 | After 127≡7±od8 the list prefers ≡1±od8; 521≡13±od127 does not retrace the small wheel | Computational |  |
| 153 | Leave-5040 path: 521=7·71+24; 127+φ(5040)=1279≡1±od71. Not an AP. | Computational |  |
| 154 | 720720≡-1±od71 like 5040; 19# and 720720 in gap 216091→756839; Δ r=+12 | Computational |  |
| 155 | 71×127=9017; 71^2×127=640207; 9017/(127/71)=5041. 1.789 is rounding, not a constant. | Computational |  |
| 156 | Modular: 71^2≡1±od5040; 7!≡-1±od71 is Brocard=Wilson; 5041≡(1,1,1,1) CRT | Computational | ✓ 16.7 |
| 157 | lambda(5040)=12; 71^2-1=5040 so involution only for M/7!; lambda(720720)=5!; lambda(9017)=7!/8 | Computational | corrected 9.1.3 |
| 158 | φ(5040)=1152 is Euler; /Wg(F_4)/=1152 is Lie theory; equality open. 127+φ does not use F_4 | Computational | closed 20.2 |
| 159 | F_4 degrees 2,6,8,12 vs Euler 8,6,4,6: same product, different parts. Exponents 1,5,7,11=(ZZ/12)^× | Computational |  |

---

