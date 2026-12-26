**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 1 of 19** · [Chapter 2 →](chapter-02.md)

---

# Research record, Part 2: Brocard, Pell and the lattices

*One record in two parts: [Part 1, Foundations](../part-1/README.md) and [Part 2, Brocard, Pell and the lattices](README.md); start from [the record's start page](../README.md). Part 1 was earlier called Master Reference 11 and Part 2 Master Supplement 12: in the text below, "Master 11" means Part 1 and "Master 12" means Part 2.*

**Factorial kernels, the Brocard–Pell dictionary, and the Carmichael exponent of $`7!`$**

Perception Research Group · David Freehahn · New Philadelphia, Ohio  
18 September 2026

*The current statements of the framework, with the definitions in force, are collected without revision history in the baseline [CURRENT-RESULTS.md](../CURRENT-RESULTS.md). This file is the working record behind it.*

This file is the document. It does not depend on the explorer, on a URL, or on `part-1/foundations.tex`. Save it as Markdown (`.md`) or plain text. The explorer, when used, regenerates the finite censuses from integer arithmetic; the theorems are the statements below.

The $`n!`$ machine is **one chapter**. Master 11 remains the archive of $`\mathbb{Z}/5040\mathbb{Z}`$. Its registry, entries 1–159 with the status of each, is §R of this part ([chapter 19](chapter-19.md)). The statements are in [foundations.tex](../part-1/foundations.tex), and readable in [Part 1 of the record](../part-1/README.md). Supplements 15 through 62, after §14 and Appendix P, are the 22 September – 9 December computations and reviews; the registry §R is last. They are not postponed until Brocard is closed.

---

## How this sits against Master 11

*Master Reference 11* (`part-1/foundations.tex`, 11 September 2026) is the archive of $`\mathbb{Z}/5040\mathbb{Z}`$: totient 1152, CRT gears $`16,9,5,7`$, cells $`\{11,29,41\}`$, sandwich $`S(5040)`$, Brocard as the involution $`71^2\equiv 1\pmod{5040}`$, Heegner–Wagstaff–NMC census. Load-bearing claims there keep their grades (Theorem, Computational Result, Cited, Correction, Refuted, Logged, Open).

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

Quaternion and octonion checks (Supplements 56–57): `python3 scripts/quaternionic_leech.py` (standard library, exact, 46 checks, about 3 to 4 minutes). Prime word in the modular group (Supplement 58): `python3 scripts/prime_word_psl2z.py` (standard library, 22 checks, about 20 seconds). Twin-admissible box, reduction theorem and twin variance law (Supplement 59): `python3 scripts/twin_box_variance.py` (standard library, 18 checks, about 20 seconds; `FULL=1` adds the $`10^9`$ counts: 19 checks, about 75 seconds). Base-free Kaprekar maps and the collapse criterion (Supplement 60): `python3 scripts/kaprekar_collapse.py` (standard library, 29 checks, about 10 seconds; `FULL=1` adds the recorded controls: 36 checks, about 10 seconds). Supplements 61 and 62 (the growth set, survival census, geometric weights, prime-gap rules, parity, descent and the largest prime factor): `python3 scripts/kaprekar_orbits.py` (standard library, 140 checks, about 40 seconds on four cores; `FULL=1` follows every start below $`2^{25}`$: 156 checks, about 3 minutes; `RUNS=1` replays the runs at 25 digits from their seed, with Node.js). The data files are in [research/kaprekar/](../../research/kaprekar/). The runs of Supplement 62 at 25 digits used the [Kaprekar Orbit Explorer](../../research/kaprekar/explorer/), whose engine agrees with `kaprekar_collapse.py` on 2,932 values.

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
15–62. Supplements, 22 September – 9 December 2026  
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

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 1 of 19** · [Chapter 2 →](chapter-02.md)
