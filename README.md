# Freehahn Research Portfolio

**David Freehahn** · Perception Research Group · New Philadelphia, Ohio
Computational number theory · lattices and codes · exact-arithmetic verification · AI tooling

[![Verify certificates](https://github.com/DavidFreehahn/freehahn-research-portfolio/actions/workflows/verify.yml/badge.svg)](https://github.com/DavidFreehahn/freehahn-research-portfolio/actions/workflows/verify.yml)

$$4!+1=5^2,\qquad 5!+1=11^2,\qquad 7!+1=71^2.$$

**Only three factorials are known to sit one below a perfect square.** Whether a fourth exists is **Brocard's problem**, open since 1876. This program starts from the last of the three, $71^2=5041=7!+1$, and follows it. Brocard's equation becomes a statement about a single unit of a quadratic field; 71 turns out to be the smallest of the 31 units of order 2 in $\mathbb{Z}/5040\mathbb{Z}$; and the octonionic arithmetic around $7!$ builds the Leech lattice, Nebe's extremal lattice in dimension 72 and a K3 surface.

Every statement is graded (Theorem, Identity, Census, Logged, Open). Every number is regenerated from integer arithmetic by thirty-nine standard-library programs that run on every change. Claims that failed are withdrawn in public, [below](#corrections-on-record). Brocard's problem itself is **still open**: nothing here rules out a fourth solution.

## Highlights

**1. Nebe's extremal 72-dimensional lattice, from octonions** ([the lattice track](#the-lattice-track-nebes-extremal-72-dimensional-lattice-from-wilsons-octonions)). Wilson builds the Leech lattice from $E_8$ with one octonionic rule. Applied a second time, with the same element, to an explicit Leech lattice of octonion triples, the rule gives Nebe's extremal lattice of rank 72 (Theorem 29.4). Along the way: all nine of Nebe's Hermitian Leech structures reached from octonions, exactly eight twisted ones, and the maximal subgroup $(A_7\times L_2(7)){:}2$ of $\mathrm{Co}_1$ built from one octonion.

![The 240 roots of E8 in 3D, layered by the order of the octavian unit each represents, and the norm-6 counts of three rank-72 lattices](./figures/highlights/e8_octavians.png)

*(a) The 240 roots of $E_8$, built here from coordinates, are the 240 octavian units. Height is a unit's real part, which fixes its order, since every unit $u$ satisfies $u^2-2\mathrm{Re}(u)\thinspace u+1=0$: the layers hold 1, 56, 126, 56 and 1 units, of orders 1, 6, 4, 3 and 2, as in 19.4. Across is the Coxeter plane of the $E_7$ at height 0; the animation turns the roots through a second Coxeter plane, each keeping its height. (b) Vectors of norm 6 in the rank-72 Barnes products of Nebe's structures no. 8 and no. 7 (Supplement 28) and in the extremal lattice, structure no. 1 (Supplement 29), as the recorded runs of the certificates report them. A 3D picture of an 8-dimensional set shows its structure, not the theorem.*

**Run it:** `python3 scripts/nebe72_extremal.py` ([source](./scripts/nebe72_extremal.py); standard library, about a minute) and `python3 scripts/nebe72_counts.py` ([source](./scripts/nebe72_counts.py); about two minutes).

**2. Brocard's equation is one Pell unit, and a fourth solution is cornered** ([Theorems 2.1, 4.1](#1-brocards-equation-is-a-statement-about-one-pell-unit-theorems-21-41); [where it stands](#brocards-problem-where-it-stands-supplements-4448-1316-october)). For every $n\ge2$, $n!+1$ is a square exactly when the fundamental solution of $x^2-n!\thinspace y^2=1$ has $y=1$. At $n=7$ that unit is a square:
$$71+\sqrt{5040}=(6+\sqrt{35})^2 .$$
Proved for every $n$, then audited line by line (Supplement 43). No fourth solution exists below $n=10^{15}+10^8$, with the first $10^8$ values past the published bound searched here by two independent routes. For every $n\ge2\cdot10^6$, a solution would have to come from one of four exponents, $j\in\lbrace1,2,3,6\rbrace$ (Theorem 46.3, computer-assisted in certified interval arithmetic; an independent human check is pending). The single inequality that would finish the problem is stated as Open 45.8.

![Period of the continued fraction of the square root of n! for n up to 16, and the range of n searched with no fourth solution](./figures/highlights/brocard.png)

*(a) The period of the continued fraction of $\sqrt{n!}$, $2\le n\le16$, computed here in integers: it is 2 with the form $[a_0;1,2a_0]$ exactly at $n=4,5,7$, where $n!+1$ is a square (Theorem 2.1); $n=3$ has period 2 as $[2;2,4]$. (b) The range of $n$ searched with no fourth solution: [Berndt–Galway 2000](https://doi.org/10.1023/A:1009873805276) ($n\le10^9$) and T. Peters 2006 ($n\le4\cdot10^9$, a comment in OEIS A085692); Gupta 1935 ($n\le63$), Matson 2017 ($n\le10^{12}$) and Epstein–Glickman 2020 ($n\le10^{15}$) as the record and later papers report them, not checked against their own texts here. Supplement 44 adds $10^{15}-10^6\le n<10^{15}+10^8$, too narrow to show on this axis.*

**Run it:** `python3 scripts/brocard_pell.py` ([source](./scripts/brocard_pell.py); Theorems 2.1 and 4.1, under a second) and `python3 scripts/brocard_j.py --selftest` ([source](./scripts/brocard_j.py); the checks behind Theorem 46.3, about ten seconds).

**3. A K3 surface inside the Leech lattice** ([Supplements 50–52](#a-k3-surface-inside-wilsons-lattice-supplements-5051-1824-october)). A rank-18 piece of Wilson's octonionic Leech lattice is the lattice moved by an order-7 symmetry of a K3 surface, and the octonion index shift $i_t\mapsto i_{t+1}$ is that symmetry, by explicit isometry (Theorems 50.2, 51.1).

![Eigenvalues of the octonion index shift on the 24 dimensions of the Leech lattice, and the ranks of its fixed and moved parts](./figures/highlights/k3_order7.png)

*(a) The index shift $i_t\mapsto i_{t+1}$ preserves Wilson's octonion multiplication; on the 24 coordinates of $\Lambda_{\mathbb O}$ its characteristic polynomial is $((x-1)(x^7-1))^3$, frame shape $1^37^3$: eigenvalue 1 six times and each primitive 7th root three times (computed here). (b) So it fixes a part of rank 6 and moves a part of rank 18. That the moved part is $\Omega_7(-1)$, the lattice moved by a symplectic automorphism of order 7 of a K3 surface, is Theorem 50.2, certified by [`scripts/k3_order7.py`](./scripts/k3_order7.py).*

**Run it:** `python3 scripts/k3_order7.py` ([source](./scripts/k3_order7.py); 44 checks, exact, about 40 seconds).

**4. A variance law for twin primes in residue classes** ([Supplement 59](#the-twin-admissible-box-and-the-twin-variance-law-supplement-59-3-december)). The variance of twin-prime counts over the admissible classes mod $q$ is written exactly as a sum of 4-tuple Hardy–Littlewood constants, and at each $p\mid q$ those constants collapse onto the twin-admissible box. With no free parameters the prediction matches all ten moduli tested, at $10^8$ and $10^9$ (20 cases, mean $z=+0.07$). The method is Friedlander–Goldston's; the twin form for residue classes is new as far as we know.

![For ten moduli, the observed spread of twin counts over the admissible classes against the Hardy–Littlewood prediction](./figures/latest/twin_variance.png)

*For each of the ten moduli, the spread of weighted twin counts over the admissible classes mod $q$ (1 for random placement): observed below $10^8$, recomputed here, and the Hardy–Littlewood prediction with no free parameters, from the recorded run of `twin_box_variance.py`; $z$ at right.*

**Run it:** `python3 scripts/twin_box_variance.py` ([source](./scripts/twin_box_variance.py); 18 checks, about 20 seconds; `FULL=1` adds the $10^9$ counts).

**3D models.** Each is built from the definitions by the programs in [`figures/`](./figures/), and each loop closes on a symmetry of the object.

<table>
<tr>
<td align="center"><img src="./figures/highlights/e8_octavians.gif" width="240" alt="The 240 roots of E8 as octavian units, turning in eight dimensions"><br><sub>The 240 octavian units are the roots of E8 (Highlight 1)</sub></td>
<td align="center"><img src="./figures/latest/hurwitz_frames.gif" width="240" alt="The 24-cell under right multiplication by a power of (1+i+j+k)/2"><br><sub>The 24 Hurwitz units: <a href="#latest-results-12-october--9-december-2026">W turns each frame onto the next</a></sub></td>
<td align="center"><img src="./figures/headline/goldberg.gif" width="240" alt="The Goldberg polyhedron GP(12,6) turning about a pentagon"><br><sub><a href="#9-more-exact-results">GP(12,6)</a>: 5,040 vertices, 12 pentagons</sub></td>
</tr>
</table>

**Also new:** [base-free Kaprekar maps](#base-free-kaprekar-maps-on-prime-factors-supplements-6062-79-december), with prime factors as digits. An exact criterion says when every orbit collapses to 0, the growth set has density 0, every start below $2^{25}$ ends in 0 or one of two cycles, and those cycles hold a steady 3.2% of starts, still 3.2% at 25 digits. Each step is the largest prime factor times a fading weight (Supplements 60–62, with figures and a live orbit explorer).

**Also built from this work:** [Atlas](#atlas-ai-that-reads-and-edits-without-losing-anything), a tool that lets an AI read a long document in full and edit only what you ask, losslessly. It answered 16 of 16 questions on this 81,000-token record, where truncation answered 2.

[Headline findings](#headline-findings) · [Lattice track](#the-lattice-track-nebes-extremal-72-dimensional-lattice-from-wilsons-octonions) · [Latest results](#latest-results-12-october--9-december-2026) · [Open problems](#open-problems) · [Programs](#programs) · [Atlas](#atlas-ai-that-reads-and-edits-without-losing-anything) · [Corrections on record](#corrections-on-record) · [Work with me](#work-with-me)

**Open to career opportunities, scholarships or programs that would let me go back to college, and research collaboration.** davidfreehahn@gmail.com

---

## Headline findings

Ordered by strength: proved theorems first, then exact identities, then certificates.

### 1. Brocard's equation is a statement about one Pell unit (Theorems 2.1, 4.1)

For every $n\ge 2$, these are equivalent:

- $n!+1=m^2$;
- the continued fraction of $\sqrt{n!}$ is $[a_0;\overline{1,\thinspace2a_0}]$;
- the fundamental $+1$ Pell solution of $x^2-n!\thinspace y^2=1$ has $y=1$.

Writing $n!=S_n^2K_n$ ($K_n$ square-free), Brocard holds at $n$ exactly when the Lucas coefficient $V_k$ of the unit of $\mathbb{Z}[\sqrt{K_n}]$ lands on $S_n$. At $n=7$ this is the identity

$$71+\sqrt{5040} = (6+\sqrt{35})^2,$$

so the Brocard solution $(7,71)$ is the square of the fundamental unit of $\mathbb{Q}(\sqrt{35})$. No solution for $8\le n\le 14$ (this program's census). A fourth solution would need $n\ge10^{15}+10^8$ (Epstein–Glickman and the hunter, Supplement 44), conductor $k\le2$ or $3\le k\le(n+2)/4$ (Proposition 45.2), unit exponent $j\in\lbrace1,2,3,6\rbrace$ (Theorem 46.3) and $v\mid S_n$; the record does not exclude it. An earlier version said the problem was "reduced to Type C". The line-by-line audit (Supplement 43) withdrew that: all three types are Brocard solutions, so the $10^{15}$ search excludes each of them below $10^{15}$ and none above. The same audit found Lemma 5.1 false as stated (Brocard at $n=4,5$ has $k=1$), proved for every order the unit fact that Theorem 4.1 had rested on as a census, and explained why $x\equiv1\pmod{71}$ at $n=13$ (the rank of 71 is 12, which divides $k=48$). Proofs: [`docs/PROOFS-BROCARD-PELL.md`](./docs/PROOFS-BROCARD-PELL.md). Census: [`scripts/brocard_pell.py`](./scripts/brocard_pell.py).

### 2. 71 is the involution of $\mathbb{Z}/5040\mathbb{Z}$ (Identities 9.1–9.4, Computation 9.4.2)

- $71^2\equiv 1 \pmod{5040}$: multiplying by 71 is an involution of the ring, and **71 is the smallest unit of order 2** (of 31; the largest is $-1=5039$). Among the 18 ways to write $5040=x^2-y^2$, $(71,1)$ is the **only** one with a prime and a unit.
- $71 = 12^2/2-1$, and $71^2-1 = 35\cdot 144 = 5040$. In base 12: $71=5\mathrm{B}$, $5040=2\mathrm{B}00$, $5041=2\mathrm{B}01$.
- The sandwich primes of 5040 ($p\pm1$ both divide 5040) are $\lbrace2,3,5,7,11,13,17,19,29,41,71\rbrace$; **71 is the largest**, and every one is supersingular.
- Proposition 2.5: for $p>n$, $p$ divides the Pell $y$ of $\mathbb{Z}[\sqrt{n!}]$ iff $x\equiv\pm1\pmod{p^2}$. At $n=13$, 71 divides $y$. That restates the case; why the unit lands there is not explained.

### 3. The 1152 units of 5040 (Identity 9.1, Computation 9.1.5, Prop. 9.1.1)

- $\varphi(5040)=1152$ and the Carmichael exponent is $\lambda(5040)=12$: every unit satisfies $a^{12}\equiv 1$.
- $7!$ is the **last factorial with exponent 12**: $\lambda(6!)=\lambda(7!)=12$, $\lambda(8!)=96$.
- Exact order census of the 1152 units:

  | order | 1 | 2 | 3 | 4 | 6 | 12 |
  |--:|--:|--:|--:|--:|--:|--:|
  | units | 1 | 31 | 8 | 96 | 248 | 768 |

- $1152$ has three writings: $\varphi(16)\varphi(9)\varphi(5)\varphi(7)=8\cdot6\cdot4\cdot6$, the product of the $F_4$ degrees $2\cdot6\cdot8\cdot12$, and $\lvert W(F_4)\rvert$. The **integers are equal; the groups are not isomorphic** (Correction 20.2), so this is graded Identity, not a structural theorem.

Sections 2 and 3 are certified by [`scripts/ring5040.py`](./scripts/ring5040.py).

![The 32 square roots of 1 mod 5040 on a circle, and the element orders of the two groups of order 1152](./figures/headline/ring5040.png)

*(a) The 32 solutions of $x^2\equiv1\pmod{5040}$, placed around the circle by residue; the least above 1 is 71, since $71^2=5041$. (b) Element orders in the two groups of order 1152, both recomputed here: the units mod 5040 (exponent 12, none of order 8) and $W(F_4)$, generated from its 48 reflections. The counts match the tables above; the groups differ (Correction 20.2).*

### 4. Geometric Sorting and Sophie Germain primes (Current results §3)

**GS** is a set of 40 of the 144 unit classes mod 630 (residues $\lbrace11,23,41,53,71,83,101,113,131,143,157,173,191,197\rbrace$ mod 210, digital root in $\lbrace1,2,5,8\rbrace$). GS primes have density $5/18$.

- The GS primes below 100 are exactly **11, 23, 41, 53, 71, 83**.
- GS holds **30 of the 45** residue classes mod 630 in which a Sophie Germain prime $p>7$ can lie.
- So two thirds of all Sophie Germain primes should be GS primes, at a ratio of **26/5 = 5.2** against the other classes. The prediction comes from the class count before any prime is examined, and it matches to $10^7$: share 0.669, ratio 5.24.
- Its mirror image $-$GS (the companion GS$_-$) plays the same role for Cunningham pairs of the second kind $(p,\thinspace2p-1)$: 30 of 45 classes, observed ratio 5.17.
- Long Cunningham chains ($p,2p+1,4p+3,8p+7$ all prime) live in four lanes $\lbrace89,149,179,209\rbrace$ mod 210, outside both sets. Proved, and checked on all 890 cases below $10^7$ (Correction 25.9.1: an earlier sieve bound had counted 319).

Graded honestly: the counts are lemmas, the 5.2 is a prediction conditional on Hardy–Littlewood, the agreement is a computation, and the effect is local (mod 3, 5, 7). Baseline: [`docs/CURRENT-RESULTS.md`](./docs/CURRENT-RESULTS.md) §3. Certificates: [`scripts/gs_rotation.py`](./scripts/gs_rotation.py), [`scripts/framework_defs.py`](./scripts/framework_defs.py).

![The share of Sophie Germain primes in GS approaching two thirds, and the per-class density ratio approaching 5.2](./figures/headline/gs_sophie.png)

*Sophie Germain primes $7<p\le10^7$ (56,029 of them) from a fresh sieve, shown from $p=10^3$. (a) The running share in GS tends to 2/3, the share of the 45 admissible classes that GS holds; 0.669 at $10^7$. (b) Per class, the 40 GS classes hold 5.24 times as many as the 104 other unit classes mod 630, against the class-count prediction 26/5 (conditional on Hardy–Littlewood).*

### 5. Octonions, $E_8$ and the 1152 units (Supplements 19–20)

All rebuilt from definitions in exact rational arithmetic.

- **The octavian ring.** With Wilson's rule $i_ti_{t+1}=i_{t+3}$, the twisted lattice $A=\tfrac12(1+i_0)L$ has 240 units and is closed: all 57600 products of units are units. Unit orders are $1,2,3,4,6$ with counts $1,1,56,126,56$, never 12. (The untwisted assignment is not closed, which is Kirmse's classical mistake.) [19.4]
- **The order-6 operator.** For each of the 56 order-6 units $h$, right multiplication $R_h$ has characteristic polynomial $\Phi_6^4$, is $\zeta_6$-regular, and lies in $W(E_8)$; on the 240 roots it is forty 6-cycles. The quaternionic version, right multiplication by $q_H=\tfrac12(1+i+j+k)$, lies in $W(F_4)$ and splits the 48 $F_4$ roots into eight 6-cycles. On the residue side, $w=1361$ is the order-6 unit of $\mathbb{Z}/5040\mathbb{Z}$ whose cube $881$ acts as $-1$ modulo 9 and 7; its fixed points are the 80 multiples of 63. [19.7, 20.3, 15.3]
- **Order 12 needs both sides.** One-sided products $(xa)b$ never reach order 12. Two-sided multiplication $x\mapsto axb$ does, on 34272 of the 57600 pairs, in five characteristic-polynomial classes; the largest is $\Phi_4^2\Phi_{12}$ (16128 pairs). [19.5, 19.6]
- **1152 twice, not one group.** $W(F_4)$ generated from its 48 reflections has 1152 elements with orders up to 8 and 12; $(\mathbb{Z}/5040)^\times$ also has 1152, but is abelian of exponent 12:

  | order | 1 | 2 | 3 | 4 | 6 | 8 | 12 |
  |---|--:|--:|--:|--:|--:|--:|--:|
  | $W(F_4)$ | 1 | 139 | 80 | 228 | 464 | 144 | 96 |
  | $(\mathbb{Z}/5040)^\times$ | 1 | 31 | 8 | 96 | 248 | — | 768 |

  [20.2]
- **The 1344 dictionaries.** Signed permutations carrying the Cayley–Dickson octonion table onto Wilson's: exactly $1344=8\cdot168$. All preserve $L$; only 192 preserve the ring $A$; the 1344 carry $A$ onto the 7 maximal integral octonion orders. [20.4]
- **Lattice counts.** $E_8$ has $240,2160,6720=240\thinspace\sigma_3(n)$ vectors of norm $2,4,6$; $E_4^3-720\Delta=1+196560q^2+\cdots$; $j=q^{-1}+744+196884q+\cdots$ with $196884=196560+324$. The icosian ring has 120 units and $\mathbb{Z}$-rank 8. [19.11, 20.6]

<p align="center"><img src="./figures/headline/e8_petrie.png" width="420" alt="The 240 roots of E8 in its Coxeter plane, eight rings of thirty"></p>

*The 240 roots of $E_8$, built here from coordinates, projected to the plane of a Coxeter element (Coxeter number 30): 8 rings of 30, coloured by ring, with the 6,720 edges of the root polytope in grey.*

### 6. The Leech lattice (Theorem 23.1; Computations 19.10, 20.5)

- Built from the MOG Golay code: $97152$ minimal vectors of shape $(\pm2^8,0^{16})$, $98304$ of shape $(\mp3,\pm1^{23})$, $1104$ of shape $(\pm4^2,0^{22})$. Total $196560=39\cdot7!$, every one checked.
- The octonionic form $\Lambda_{\mathbb O}$ (pair sums in $Ls$, triple sum in $L\bar s$) has 196560 vectors of norm 4 and none of norm 2 or 3; the conjugation bars matter.
- Its native symmetries: the maps fixing $L$, $Ls$, $L\bar s$ form $H\cong 2{\cdot}A_8$ of order $40320=8!$, acting diagonally; with signs and slot permutations, a frame group of order 967680. Single octonion multiplications provably do not reach it.
- **One bar decides it.** With the same conjugation bar on both conditions, the construction falls apart into $Ls\times Ls\times Ls\cong E_8\oplus E_8\oplus E_8$ (720 roots, theta $E_4^3$); with opposite bars it is Leech (no roots, theta $E_4^3-720\Delta$). A two-line proof plus an exact enumeration ([`scripts/octoleech_bars.py`](./scripts/octoleech_bars.py)). [26.8]
- **Codes decide it (Supplement 27).** The bars are the two primes above 2 in $\mathbb{Z}[\tfrac12(-1+\sqrt{-7})]$. A binary code mod $s$ with its dual mod $\bar s$ gives an even unimodular lattice. At length 3, the 2 indecomposable codes give Leech and the other 14 give $E_8^3$. The structure from $s$ has automorphism group $2{\cdot}A_7$, so Wilson's lattice is Hentschel–Nebe structure no. 8. Mostly classical; see *The lattice track* above. [27.1–27.8]
- **Two of Nebe's nine (Supplement 28).** Right and left multiplication by $s$ give the Hermitian Leech structures no. 8 and no. 7. Their Barnes tensor products have $1008000$ and $612864$ vectors of norm 6, matching Nebe's table exactly, certified from octonions ([`scripts/nebe72_counts.py`](./scripts/nebe72_counts.py)). The extremal structure no. 1 is reached in Supplement 29. [28.1–28.5]
- **Nebe's extremal lattice from octonions (Supplement 29).** Wilson's rule applied to an explicit Leech lattice $\Lambda'$ of octonion triples (one step from $\Lambda_{\mathbb O}$, two generators) gives an extremal even unimodular lattice of rank 72 with no norm-6 vectors: Nebe's $\Gamma$. Certified by [`scripts/nebe72_extremal.py`](./scripts/nebe72_extremal.py). [29.1–29.5]
- **The Lab, and what it showed (Supplement 30).** Wilson's $L$ is closed under multiplication; for roots $a,b$, $ab\in L\bar s$ exactly when $b$ is an integer root (7/15 of all products). $\Lambda_{\mathbb O}$ and $\Lambda'$ share 12240 minimal vectors, equidistributed elsewhere; the $s$-action on the two quotients corrects the gloss of 29.4; 168 symmetric copies of $\Lambda'$. Explorer: [`tools/freehahn-lab/`](./tools/freehahn-lab/). Certified by [`scripts/lab_observations.py`](./scripts/lab_observations.py). [30.1–30.6]
- **The $[72,36,16]$ question (Supplement 31).** The QR family certified with exact minimum distances; the length-72 enumerators by Gleason; the published restrictions on a putative code's symmetry; Construction A cannot link code and lattice. Recorded as open. Certified by [`scripts/code72.py`](./scripts/code72.py). [31.1–31.5]
- **Order 5 (Supplement 32).** For an automorphism of order 5 the fixed code is $e_8\oplus e_8$; the design congruences hold; a direct search faces at least $2.9\times10^{14}$ classes, which is why past exclusions needed supercomputers. A seven-point Jacobi-polynomial test leaves 815 integer solutions, so no contradiction yet. Three non-search routes are recorded (Open 32.6). Certified by [`scripts/code72_order5.py`](./scripts/code72_order5.py). [32.1–32.6]
- The two generators $G_1/2$, $G_2/2$ are printed in Part 2 §23 and in [`scripts/octoleech_symmetry.py`](./scripts/octoleech_symmetry.py).

### 7. The Golay code, certified (Theorems 22.0, 22.1; Identity 24.A1)

The standard generator is $G=[\thinspace I_{12}\mid A\thinspace]$ with $A$ the bordered quadratic-residue circulant mod 11:

```
0 1 1 1 1 1 1 1 1 1 1 1
1 1 1 0 1 1 1 0 0 0 1 0
1 0 1 1 0 1 1 1 0 0 0 1
1 1 0 1 1 0 1 1 1 0 0 0
1 0 1 0 1 1 0 1 1 1 0 0
1 0 0 1 0 1 1 0 1 1 1 0
1 0 0 0 1 0 1 1 0 1 1 1
1 1 0 0 0 1 0 1 1 0 1 1
1 1 1 0 0 0 1 0 1 1 0 1
1 1 1 1 0 0 0 1 0 1 1 0
1 0 1 1 1 0 0 0 1 0 1 1
1 1 0 1 1 1 0 0 0 1 0 1
```

- Four gates certify it: $AA^T=I \pmod 2$ (self-dual), rows of weight $0 \bmod 4$, exactly 759 octads, and an explicit coordinate map onto the cyclic Golay code (a second map onto the MOG construction is in Part 2 §22). [`scripts/golay_standard.py`](./scripts/golay_standard.py)
- Theorem: every self-dual doubly-even $[24,12]$ code has $A_8 = 759-4A_4 \ge 495$. So the lost Registry 32 matrix (179 weight-8 words) was not self-dual, and 179 is exactly the random-matrix expectation (179.44).
- The hexacode (64 words, weights $0^1 4^{45} 6^{18}$) and the MOG rule regenerate the same 4096 words, enumerator $1+759x^8+2576x^{12}+759x^{16}+x^{24}$. [19.8]
- $M_{11}=2047=23\cdot 89$: of the 186 irreducible binary polynomials of degree 11, exactly two have order 23, and they are the two Golay generators. The Golay code lives where the first composite Mersenne number splits.

![The weight enumerator of the printed Golay code, and the Leech lattice minimal vectors built from it, by shape](./figures/headline/golay_leech.png)

*(a) The code spanned by the matrix printed above: weight enumerator $1+759x^8+2576x^{12}+759x^{16}+x^{24}$. (b) The minimal vectors of the Leech lattice built explicitly from this code, by shape; all 196,560 are distinct and of one norm, and every inner product checked between them lies in $\lbrace0,\pm8,\pm16,\pm32\rbrace$ (scale $\sqrt8$).*

### 8. Why framework primes keep appearing in moonshine numbers (Theorem 24.A3, Logged 24.A5)

Gross–Zagier's formula, implemented as a predictor (`scripts/gross_zagier.py`, 102/102 against direct high-precision evaluation), factors $J(d_1,d_2)^2$ before any $j$-value is computed. It accounts for every supersingular / singular-modulus appearance of framework numbers since Master 10 (e.g. first appearances of 1361 and 4159). One clean mechanism replaces a list of coincidences, and it also shows the cell primes are *not* enriched (1.30 vs 4.56 appearances). Also checked: $j\bigl(\tfrac{1+\sqrt{-163}}2\bigr)=-640320^3$, and the genus of $X_0(p)^+$ across the supersingular primes. [21.4, 20.8]

![Every prime dividing a difference of singular moduli lies below the Gross–Zagier bound](./figures/headline/gross_zagier.png)

*For the 35 coprime pairs among the nine class-number-1 discriminants, every prime dividing $j(\tau_1)-j(\tau_2)$, against $d_1d_2/4$. The $j$-values are computed here to 60 digits: $0, 1728, -15^3, 20^3, -32^3, -96^3, -960^3, -5280^3, -640320^3$. [Gross and Zagier 1985](https://doi.org/10.1515/crll.1985.355.191) bound every such prime by $d_1d_2/4$; the pairs $(-4,-d)$ reach it, with the prime $d$. Also confirmed: $J(-43,-163)^2=2^{38}3^{12}5^6 7^6 37^2 433^2$.*

### 9. More exact results

- **Seven-smooth neighbours (Størmer–Lehmer).** The primes $p$ with $p^2-1$ seven-smooth are a finite explicit list; the sandwich primes of 5040 are that list capped by $2^4\cdot3^2\cdot5\cdot7$. [17.1, 17.2]
- **Prime kernels.** $K_n$ (the square-free part of $n!$) is prime only for $n=2,6,10$. [17.8]
- **Pell $x$-coordinates of 5040.** In $(71+\sqrt{5040})^k$ a prime $x$ can occur only at $k$ a power of two; through $k=256$ the only prime is $x_1=71$. [17.9, 17.10]
- **Cells.** Euler cells $(11,23,41,53),(17,29,47,59),(29,41,59,71),(41,53,71,83)$ with hub 41 and Heegner discriminants $-43,-67,-163$; the cell $\lbrace3,19,43,59\rbrace$ is the only all-prime cell of shape $p,p+16,p+40,p+56$. [9.5, 24.8]
- **Goldberg.** $\mathrm{GP}(12,6)$ is the icosahedral Goldberg polyhedron with exactly $V=5040$ vertices. [9.21]
- **Rabinowitsch, exactly.** $n^2+n+A$ is prime for all $0\le n\le A-2$ iff $1-4A$ is a fundamental discriminant of class number 1, so only $A=2,3,5,11,17,41$; certified for every $A<5000$. The cell anchors $11,17,41$ are exactly the Euler lucky numbers above 5. [26.4–26.5]
- **$\log_2 3$, exactly.** The convergent denominators $12,41,53,306$ computed with integer powers only; $53=41+12$ is forced by a partial quotient of 1. [26.1–26.2]
- **The 720720 ladder.** $\mathrm{lcm}(1,\dots,n)=6!\prod_{7\le p\le n}p$ exactly for $16\le n\le 24$; so $720720=6!\cdot1001$ and 720720 − 17# = 210 · 1001 (17# = 2·3·5·7·11·13·17). [26.7]
- **Pisano.** $\pi(5040)=240$; $\pi(n)=n$ exactly at $24,120,600,3000$ below 3100. [20.7]

<p align="center"><img src="./figures/headline/goldberg.png" width="330" alt="The Goldberg polyhedron GP(12,6) with 5040 vertices"> <img src="./figures/headline/goldberg.gif" width="300" alt="GP(12,6) turning a fifth of a turn about a pentagon"></p>

*The Goldberg polyhedron GP(12,6), built here as the dual of the geodesic sphere of class (12,6): $20(12^2+12\cdot6+6^2)=5040$ vertices, 7,560 edges and 2,522 faces, 12 of them pentagons (ringed); (12,6) is the only choice that gives 5,040. The animation turns it a fifth of a turn about a pentagon, which is a symmetry, so the loop is seamless.*

### 10. The foundations theorems (Part 1)

Part 1 of the research record graded 20 registry entries as Theorems, 2 as Lemmas and 81 as Computational Results. Beyond those restated above, the theorems now restated and certified ([`scripts/master11_checks.py`](./scripts/master11_checks.py); baseline §8) are: the core-cell corner $2\cdot41+1=83=41+42$; the cell family $11,29,41$ from $2p+1=p+k$; the mod-5 obstruction (a first-kind Cunningham chain from $p>5$, $p\not\equiv4 \bmod 5$, has at most 3 terms); the unique fixed point $-1$ of $r\mapsto2r+1$; the twin-admissible product $A(5040)=8\cdot3\cdot3\cdot5=360$ and its multiplicativity; the period spectrum (orders mod $p$ are the divisors of $p-1$); the twin splitting law in $\mathbb{Z}[\omega]$ and $\mathbb{Z}[i]$; the 71-walk; **multiplication by 71 is the transpose** of the $71\times71$ Brocard grid $r=a+71b$ (so $\lbrace1,71,-1,-71\rbrace$ is a Klein four-group and $71^2\equiv1$ is the transpose being an involution); and the **fiber involution** $t_0=4159$, unique given the $-1$ criterion. The Central Dichotomy is kept as an observation, not a theorem (baseline 8.11). Every statement and proof of the 159 entries: [Part 1 of the record](docs/part-1/README.md); current status of each: [Part 2 §R](docs/part-2/README.md).

### The full record

Everything above is a selection. The complete record is [the research record](./docs/README.md), in two parts; the sections of [Part 2](docs/part-2/README.md) are:

| Part | What is in it |
|---|---|
| §§0–8 | The $n!$ machine: kernels $n!=S_n^2K_n$, continued fractions, Pell units, $V_k=S_n$, 2-adic lifting, Zsigmondy/Bilu–Hanrot–Voutier, Types A/B/C and Open 7.3 |
| §9 | Identities on 5040: $\lambda$, CRT gears, sandwich primes, cells, $w=1361$, $t_0=4159$, Cayley, Wagstaff/Mersenne, Pisano, Goldberg |
| §§15–18 | Unit orders and the four CRT clocks, lane race to $10^7$, lcm-square gaps, Størmer–Lehmer, prime kernels, Pell $x$-coordinates |
| §19 | Octavian ring, unit orders, bimultiplication, $R_h$ in $W(E_8)$, hexacode and MOG, Leech minimal vectors, $E_8$/$D_4$ counts, $j$ and 196884 |
| §20 | $W(F_4)$ vs $(\mathbb{Z}/5040)^\times$, $q_H$, the 1344 dictionaries, $\Lambda_{\mathbb O}$, icosians, Pisano, genus of $X_0(p)^+$ |
| §21 | Registry 16, 32, 34–38, 60, 61, 66 regenerated; $j(-163)$ |
| §22 | The Golay standard and Theorem 22.0; index of every correction |
| §23 | $H\cong2{\cdot}A_8$ on $\Lambda_{\mathbb O}$, with generators |
| §24 | $M_{11}$ and Golay, QR codes, Gross–Zagier predictor, archive audit |
| §25 | Geometric Sorting, the second kind, chain lanes |
| §26 | Part 1 open items reconciled; $\log_2 3$ exactly; Rabinowitsch; the 1001 ladder; same bar gives $E_8^3$ |
| §27 | $L$ as a $\mathbb{Z}[\tfrac12(-1+\sqrt{-7})]$-module; the bars are the primes above 2; the code-to-lattice map on all 16 codes of length 3; $\mathrm{Aut}=2{\cdot}A_7$; comparison with Quebbemann, Tits, Nebe |
| §28 | Wilson's $s$ in the Hentschel–Nebe classification: structures no. 8 and no. 7, norm-6 counts certified; the extremal structure in octonions is open |
| §29 | Nebe's extremal 72-dimensional lattice as Wilson's rule applied twice; the $\mathrm{SL}_2(25)$ obstruction; all nine rows of Nebe's table from octonions |
| §30 | What the Lab showed: products of sublattices of $L$, 12240 shared minimal vectors, the $s$-action on both quotients (Correction 29.4.1), 168 copies of $\Lambda'$ |
| §31 | The $[72,36,16]$ question: QR family certified, Gleason enumerators at 72 ($A_{12}=2982$ for QR; $A_{16}=249849$ if extremal), literature status, wording of record |
| §32 | An automorphism of order 5 of a putative $[72,36,16]$ code: fixed code $e_8\oplus e_8$, design congruences (no contradiction), the size of a direct search ($\ge 2.9\times10^{14}$ classes), non-search routes |
| §33 | A use-case test: Leech-lattice quantization from octonions |
| §34 | A market-gap test: silent data corruption in INT8 AI arithmetic |
| §35 | Prior-art review of Supplements 27–29; credit corrected; Proposition 35.6 (left multiplication preserves $\Lambda_{\mathbb O}$) |
| §36 | Left and right multiplication by $s$: hand proof of $sL\subseteq L$; agreement on $\mathbb Z[\alpha]s$, Galois twist on $A_6$; the Barnes / rank-18 split of $\Lambda_{\mathbb O}$; structure no. 7 from no. 8 |
| §37 | From $s$ to the Monster: $w^2=-7$ (the octonion $i$ in $s$), the step with cosine $-3/4$; $\mathrm{PSL}_2(7)\times2{\cdot}A_7$ in $\mathrm{Co}_0$ from $s$; 54 frame shapes, 39 Monster classes; Lab observations logged |
| §38 | The Galois twist: an explicit involution of $\Lambda_{\mathbb O}$ swapping $s$ and $\bar s$; $(\mathrm{PSL}_2(7)\times2{\cdot}A_7){:}2$ in $\mathrm{Co}_0$; 18 more frame shapes, 46 Monster classes |
| §39 | $(A_7\times L_2(7)){:}2$ proved to be the $\mathrm{Co}_1$ maximal subgroup (centralizers of 7A, 7B by exact counting); the twist $\sigma'$ of $\Lambda'$ and $\mathrm{SL}_2(25){:}2$; 49 Monster classes; Lab observations certified; root criterion for $\Lambda(C)$ |
| §40 | The twists are complex conjugation: Hermitian lattices with a twist are $D_{12}^+\otimes\mathbb Z[\alpha]$ glued at $\sqrt{-7}$ by a self-dual $\mathbb F_7$-code; codes for nos. 1 (icosahedral), 8 (Wilson) and 9 (Paley) |
| §41 | The 64 self-dual $[12,6]$ codes over $\mathbb F_7$ (mass formula); the eight twisted Hermitian Leech lattices: every Galois-invariant structure has an involutive twist, no. 7 has two |
| §42 | External review: the arithmetic reproduces; the signal-decay checksum could never fail and the contraction did not implement its recurrence (both corrected, tested); a controlled ablation of the SSIM effect; the claims index |
| §43 | The Brocard–Pell reduction audited line by line: Theorem 4.1 proved for every $n\ge3$ (units of an order), Lemma 5.1 corrected, "reduced to Type C" withdrawn, the rank of 71 at $n=13$ is 12; why $x\equiv1\pmod{71}$; even $k$ iff $(m\pm1)/2$ is a square |
| §44 | A hunter for $n!+1=m^2$: the Wilson-reflection sieve, its routes and certificates; no solution for $8\le n\le10^9$ or for $10^{15}-10^6\le n<10^{15}+10^8$ |
| §45 | What would shrink the search: no congruence can; $k\le(n+2)/4$; the kernel-unit test to $n=8000$; explicit abc; the open target 45.8 |
| §46 | The exponent of a solution is 1, 2, 3 or 6 for $n\ge2\cdot10^6$ (Theorem 46.3, certified interval arithmetic); the refined test |
| §47 | Narrow class groups of $\mathbb Z[\sqrt{K_n}]$, exact to $n=52$ (PARI to 170); genus theory; Open 45.8 as $g_n<G_n$; Correction 47.5 |
| §48 | The ledger for Open 46.6: parity and balance at every $n\le10^7$, 17 failures for $j=2$, Berend points, Open 48.5(a)–(c); Review 48.6, an audit of §§44–48 with a second program |
| §49 | The open problems seen together: Open 17.6 as a divisor-near-the-root problem (Logged 49.1); the 5040 twists of no. 9 are the class $2B$ of $J_2.2$; no symmetry of order 11 or 23 (39.11(3) closed); Review 49.6 of an external gap review |
| §50 | Structure no. 7 and K3 surfaces: $\Lambda_-\cong\Omega_7(-1)$ explicitly (36.8, first half, closed); the octonion index shift and its Gauss periods; the 392 twists of no. 7 all invert it; the Klein quartic K3 surface |
| §51 | The index shift is the K3 automorphism: Garbagnati–Sarti's $\sigma^*$ rebuilt from their elliptic surface (with a note on their printed basis), an explicit isometry carrying $g$ to it (50.6(4) closed); $\lvert O(\Omega_7)\rvert=14112$ and the discriminant kernel $\langle g,d\rangle=7{:}3$ (PARI); the symplectic $7{:}3$ on every K3 surface |
| §53 | Adinkra codes and Construction A lattices; $N=4$ is the framework's $D_4$; 1152 is arithmetic (3-smoothness); 675 is generic to order-3 classes of $W(E_8)$ with no fixed frame; Proposition 53.9.1: each $2A_2$ anchor has exactly 3 completions, so $27=9\cdot 3$ is forced |
| §R | Registry 1–159 from Part 1, each row with its status and where it was regenerated |

### Open problems

Supplement 49 lists them all by cluster. The main ones:

- **Brocard–Ramanujan** above $10^{15}+10^8$ (Open 7.3, restated in 43.5; not reduced to Type C). There is no solution for $8\le n<10^{15}+10^8$ (Epstein–Glickman and Supplement 44).
- **The kernel unit** (Open 45.8 $=$ 47.2). Prove that the kernel unit of $\mathbb Z[\sqrt{K_n}]$ exceeds $2\sqrt{n!}+2$ for every $n\ge29$, or equivalently that $g_n<G_n$. That would prove Brocard. It needs a regulator or class-number bound that no known method gives.
- **The refined test** (Open 46.6, split as Open 48.5(a)–(c)). Removing $j=2,3,6$ for every $n$ would leave $j=1$ as the whole problem. It needs primes in short intervals, digit sums in many bases at once, and Legendre symbols of factorials. The case $j=1$ itself is untouched.
- **A human check of Theorem 46.3.** The proof is computer-assisted, and its constants have been recomputed independently (Review 48.6).
- **A $[72,36,16]$ code** (Open 31.5, 32.6). Its existence is open in the literature (Sloane 1973). At $p=71$ the quadratic-residue construction gives only $[72,36,12]$ (24.A2, 31).
- **The lattice track.**
  - A more symmetric $\Lambda'$, its description over $\mathbb Z[\alpha]$, and Wilson's rule once more, in rank 216 (Open 29.5).
  - Whether the split $\Lambda_+\perp\Lambda_-$ explains the norm-6 count of no. 7 from that of no. 8 (Open 36.8, second half).
  - Whether the two twist classes of no. 7 match two kinds of real structure on K3 surfaces with a symplectic $7{:}3$, and which of them is the $D_{12}^+$ row of Supplement 41 (Open 50.6(1), (3)).
- **The twin variance law** (Open 59.7). Derive the second-order coefficient $b_q$ in closed form, the twin counterpart of Friedlander–Goldston's $\gamma+\log2\pi+\sum_{p\mid q}\log p/(p-1)$; prove the leading law for residue classes under a uniform Hardy–Littlewood hypothesis; whether the share of 1s among the partial quotients of $\xi$ has a limit (they are far from Gauss–Kuzmin, Supplement 63.3); test consecutive twins for class repulsion across the box.
- **The quaternionic side** (Open 57.6). The structure of 57.4 over the integers of $\mathbb Q(\sqrt{-3},\sqrt{-7})$ on $\Lambda_{24}$ and its centralizer in $\mathrm{Co}_0$; the full monomial automorphism group of $\Lambda_{\mathbb H}$ with non-uniform units; a reading of Wilson (1982), Kirschmer and Elkies–Gross against 56–57.
- **Base-free Kaprekar maps** (Opens 60.7, 61.12, 62.5, 63.7). Whether $(80,627)$ and $(1900,\dots,33321)$ are the only cycles under capped primorial weights (checked below $2^{28}$; it suffices that every growth point above $2^{28}$ later drops below itself); whether the survival rate converges, and to what; which starts never reach 0; whether every weight system that breaks the collapse criterion has a cycle other than 0; whether the binary collapse time is $1.916\ln\ln n$ in the limit, as the Dickman law predicts; whether 0 is the only end point of the shifted map when the first weight gap is below 1; whether infinitely many $n$ need the full five halving steps under binary weights. Supplement 63 closed the Lab-page fix, the shifted-map question for first gap 1, the binary halving bound and the Gauss–Kuzmin comparison for $\xi$.
- **Logged, not claimed.** A map from $\lambda(5040)=12$ to the cell offset 12, and from Leech rank 24 to the conductor $k$.

---

## The lattice track: Nebe's extremal 72-dimensional lattice from Wilson's octonions

*Supplements 27–41 and 50, 2–18 October 2026.*

Wilson builds the Leech lattice from octonions with one rule and one element,

$$W(M)=\lbrace(a,b,c)\in M^3:\enspace a+b,\enspace b+c,\enspace c+a\in Ms,\enspace\enspace a+b+c\in M\bar s\rbrace,\qquad s=\tfrac12(-1+i_0+\cdots+i_6),$$

applied to $M=E_8$. **Applying the same rule a second time, with the same $s$, to a suitable Leech lattice of octonion triples gives Nebe's extremal 72-dimensional lattice**, the first known extremal lattice in that dimension (2010):

$$E_8\enspace\xrightarrow{\enspace W\enspace}\enspace\text{Leech}\qquad\qquad \Lambda'\enspace\xrightarrow{\enspace W\enspace}\enspace\text{extremal lattice of rank }72 .$$

**The construction (Theorem 29.4).** $\Lambda'$ differs from Wilson's Leech lattice $\Lambda_{\mathbb O}$ by one explicit step, given by two octonion triples $y_1,y_2$ with coordinates in $\tfrac18\mathbb{Z}$:

$$\Lambda'=\lbrace x\in\Lambda_{\mathbb O}:\enspace\langle x,y_1\rangle,\enspace\langle x,y_2\rangle\in\mathbb Z\rbrace+\mathbb Z y_1+\mathbb Z y_2 .$$

- $\Lambda'$ is even unimodular, has no roots and 196560 minimal vectors (so it is a Leech lattice), and is stable under $x\mapsto xs$.
- $W(\Lambda')$ is even unimodular of rank 72 with **no vectors of norm 6**. Its minimum is therefore 8, which makes it extremal. That follows from Quebbemann's and Griess's theorems, without the classification. Hentschel's classification identifies it with Nebe's lattice.
- Certified by [`scripts/nebe72_extremal.py`](./scripts/nebe72_extremal.py): standard library, exact arithmetic, about one minute, in CI.

**How we got there.**
- **Supplement 28.** Right and left multiplication by $s$ on Wilson's own lattice give two of the nine Hermitian Leech structures (nos. 8 and 7).
- **Proposition 29.1.** The extremal structure's symmetry group $\mathrm{SL}_2(25)$ has a single involution and no elements of order 7. So no slot-wise octonionic or icosian operator can produce it, and nothing invariant under Wilson's 7-fold symmetry or between $2L^3$ and $L^3$ can carry it. That explained every failed search.
- **The walk.** We then kept $s$ fixed and stepped through neighbouring lattices. The walk reproduced **all nine rows of Nebe's table** and reached the extremal structure four steps from Wilson's lattice.

| Norm-6 count of $W(\cdot)$ | Nebe's structure | Reached from octonions |
|--:|:-:|:-:|
| 0 | no. 1 (extremal) | Theorem 29.4 |
| 40 320 / 104 832 / 201 600 / 354 816 | nos. 2 / 3 / 4–5 / 6 | neighbour walk |
| 612 864 / 1 008 000 | nos. 7 / 8 | $x\mapsto sx$ / $x\mapsto xs$ on Wilson's lattice |
| 2 419 200 | no. 9 ($2.J_2.2$) | subspace search |

- **How much is new (prior-art review, 7 October 2026; Supplement 35).**
  - *Nebe's:* the lattice, its extremality, and the step itself. Her Remark 2.7 shows that this tripling of any Hermitian $\mathbb Z[\alpha]$-lattice is the Barnes tensor product, and Nebe–Parker (2014) apply it to $E_8$ and to Leech.
  - *Earlier work:* the octonionic $E_8\to$ Leech step goes back to Gross (1996, recorded by Bachoc–Nebe 1998) and Elkies–Gross (1996), who used the same element as $s$. The classification of the nine structures is Hentschel's (2009).
  - *What appears new:* an explicit octonionic model, that is, a Leech lattice of octonion triples on which right multiplication by $s$ is Nebe's $\mathrm{SL}_2(25)$ structure. Also new are the octonionic realisation of structure no. 7 by left multiplication, which is certified here, and an elementary symmetry obstruction.
- **Left versus right (Supplement 36, 8 October).** A hand proof that $sL\subseteq L$ (so Proposition 35.6 needs no computer). Left and right multiplication by $s$ commute; they agree on a Barnes lattice inside $\Lambda_{\mathbb O}$ (rank 6, 42 minimal vectors) and are Galois conjugates on its rank-18 complement (5418 minimal vectors). So structure no. 7 is structure no. 8 twisted on that complement. Left multiplication does not preserve the extremal model $\Lambda'$. Certified by [`scripts/left_right_split.py`](./scripts/left_right_split.py).
- **From $s$ to the Monster (Supplement 37, 8 October).** The seven imaginary units add up to an octonion $w$ with $w^2=-7$, so $s=\tfrac12(-1+\sqrt7\thinspace u)$ with $u$ a genuine octonion $i$. Left and right multiplication by $u$ agree on the plane of $1$ and $s$ and are opposite on its complement. The back-and-forth step $x\mapsto sxs^{-1}$ turns that complement by the angle with cosine $-3/4$, so it never repeats (Niven). From $s$ alone the record builds $\mathrm{PSL}_2(7)\times2{\cdot}A_7$ (order 846720) inside the Leech lattice's group. Its elements have 54 frame shapes, all genuine $\mathrm{Co}_0$ classes, and the 39 fixed-point-free ones correspond under moonshine to 39 distinct Monster classes, from 2B to 84B. Certified by [`scripts/s_to_monster.py`](./scripts/s_to_monster.py). Explorer: [`tools/s-structure-lab/`](./tools/s-structure-lab/).
- **The Galois twist (Supplement 38, 8 October).** An explicit involution of Wilson's lattice, $\sigma(x,y,z)=(\tau x,\tfrac12(\tau y+\tau z)s,\tfrac12(\tau y-\tau z)s)$ with $\tau$ = reflect in $s$ then reverse the indices, turns $s$ into $\bar s$. It normalizes $\mathrm{PSL}_2(7)\times2{\cdot}A_7$ and acts by outer automorphisms on both factors, giving a group whose image in $\mathrm{Co}_1$ has the order and shape of the maximal subgroup $(A_7\times L_2(7)){:}2$. The new coset adds 18 frame shapes and 7 Monster classes (8D, 20E, 24F, 24G, 24H, 40CD, 60F), 46 in all. Certified by [`scripts/s_twist.py`](./scripts/s_twist.py).
- **The maximal subgroup and the twist of $\Lambda'$ (Supplement 39, 9 October).** Exact counts show that an order-7 element of the $\mathrm{PSL}_2(7)$ factor has centralizer $7\times A_7$ in $\mathrm{Co}_1$, and one of $2{\cdot}A_7$ has centralizer $7\times L_2(7)$. With two cited facts this proves that the group of Supplement 38 is conjugate to the maximal subgroup $(A_7\times L_2(7)){:}2$ of $\mathrm{Co}_1$. The extremal model $\Lambda'$ has its own involution swapping $s$ and $\bar s$, normalizing Nebe's $\mathrm{SL}_2(25)$ (order 15600, generated and certified). Its frame shapes add Monster classes 10B, 13B and 26B, for 49 in all. Every Lab observation of Supplement 37 is now certified, and the code map $\Lambda(C)$ gets a root criterion at every length: at length 4, exactly 8 of the 67 codes give rootless (extremal) lattices of rank 32. Certified by [`scripts/co1_maximal.py`](./scripts/co1_maximal.py) and [`scripts/lab_certify.py`](./scripts/lab_certify.py).
- **The twists are complex conjugation (Supplement 40, 9 October).** Every Hermitian $\mathbb Z[\alpha]$-lattice with an antilinear involution has the form $\Lambda(E,C)=E\otimes\mathbb Z[\alpha]+\tfrac{1}{\sqrt{-7}}E_C$. Here $E$ is the fixed lattice, which is $D_{12}^+$ for Leech, $C$ is a self-dual code of length 12 over $\mathbb F_7$, and the twist is complex conjugation. So $\sigma'(f+g\thinspace s)=f+g\thinspace\bar s$ over its fixed lattice, and the same holds for $\sigma$. Wilson's lattice, the extremal $\Lambda'$ and Nebe's no. 9 come from three explicit $[12,6,6]$ codes. The extremal one has the binary icosahedral group as symmetry, acting on the vertices of an icosahedron. The existence of these twists is Nebe's (2012, Remark 2.2); the codes make them explicit. Certified by [`scripts/twist_codes.py`](./scripts/twist_codes.py).
- **All the twists (Supplement 41, 10 October).** The self-dual $[12,6]$ codes over $\mathbb F_7$ fall into exactly 64 classes, a list proved complete by the mass formula. Of the 128 lattices $\Lambda(D_{12}^\pm,C)$ they give, 120 contain an explicit root and 8 are Leech lattices. So there are exactly **eight** twisted Hermitian Leech lattices. Every Galois-invariant structure among Nebe's nine (nos. 1, 2, 3, 6, 7, 8, 9) has an involutive twist, no. 7 has two, and nos. 4 and 5 have none. In other words, the Galois extension splits for all seven. Certified by [`scripts/twisted_structures.py`](./scripts/twisted_structures.py).
- **Continued in Supplement 50 (18 October).** The rank-18 part of $\Lambda_{\mathbb O}$ where nos. 7 and 8 differ is a K3 lattice, and the twists of no. 7 all invert a symmetry of order 7, which Supplement 51 identifies with the K3 automorphism itself: see [Latest results](#latest-results-12-october--9-december-2026).
- **What the Lab showed (Supplement 30, 3 October).** $\Lambda_{\mathbb O}$ and $\Lambda'$ share exactly 12240 minimal vectors, and the other 184320 minimal vectors of $\Lambda_{\mathbb O}$ split evenly, 12288 to each nonzero class of $(\mathbb{Z}/4)^2$. Right multiplication by $s$ is $-2$ on $\Lambda_{\mathbb O}/M$ and $1$ on $\Lambda'/M$ (Correction 29.4.1 fixes the gloss). Wilson's slot and index symmetries carry $\Lambda'$ to 168 distinct type-no.-1 Leech lattices, each giving Nebe's lattice. Certified by [`scripts/lab_observations.py`](./scripts/lab_observations.py).
- **The $[72,36,16]$ question (Supplement 31).** Certified: the quadratic-residue codes are extremal at lengths 8, 24, 32, 48 and give only $[72,36,12]$ at $p=71$, with exactly 2982 words of weight 12. A $[72,36,16]$ code would have $A_{16}=249849$. Its existence is open (Sloane 1973); its automorphism group would have order at most 5, so the framework's high-symmetry objects cannot produce it. We record it as open. Certified by [`scripts/code72.py`](./scripts/code72.py).
- **A use-case test (Supplement 33).** The octonionic structure gives an exact Leech-lattice quantizer: 8.3% lower error than E8 (the QuIP# lattice) on Gaussian data, but about 280× slower than E8 on CPU. Leech quantization of language models is already published (2026, Golay-based decoders). The experiment code is kept privately.
- **A market-gap test (Supplement 34).** Exact checksums for INT8 GEMM: 100% detection of injected bit flips, no false alarms, exact repair of up to 20 faults, 0.29% extra arithmetic at N=4096, against the 30% throughput cost reported by SProbe (2026). The method is classical (Huang–Abraham 1984), so nothing proprietary. The experiment code is kept privately.
- **Atlas.** The long-document tool born from this record is described [below](#atlas-ai-that-reads-and-edits-without-losing-anything).
- **Our next targets (Open 29.5).** A more symmetric $\Lambda'$ in which the $\mathrm{SL}_2(25)$ symmetry is visible; a description of $\Lambda'$ as a code over $\mathbb{Z}[\alpha]/\bar\alpha^4$; and $W$ applied once more, in rank 216.

Behind this sits **Supplement 27**: in $\mathbb{Z}[\alpha]$, $\alpha=\tfrac12(-1+\sqrt{-7})$, the bars of Wilson's rule are the two primes above 2, and binary codes give lattices ([`scripts/octoleech_tensor.py`](./scripts/octoleech_tensor.py)). Supplement 28 certifies the two structures on Wilson's lattice ([`scripts/nebe72_counts.py`](./scripts/nebe72_counts.py)).

- **Framework tie, Logged.** $n^2+n+2$ is the $A=2$ Rabinowitsch polynomial (discriminant $-7$, Theorem 4.1a), and $\lvert2.A_7\rvert=7!=5040$. The second is automatic, since $\lvert2.A_n\rvert=n!$. No mechanism is claimed. The 72-dimensional problem is the lattice analogue of the open $[72,36,16]$ code question in baseline Pointer 5.10.

---

## Latest results (12 October – 9 December 2026)

Supplements 42–62 of [the research record, Part 2](docs/part-2/README.md). Each item is graded there, and each certificate in [`scripts/`](./scripts/) runs in CI.

### Base-free Kaprekar maps on prime factors (Supplements 60–62, 7–9 December)

Kaprekar's routine sorts a number's digits, subtracts the ascending arrangement from the descending one, and repeats. The answer depends on the base. Here the digits are the prime factors of $n$, which no base changes, and the places carry weights $W_0<W_1<\cdots$ in the role of a base's place values; a prime $p$ is read as $(1,p)$. Pairing the places gives a closed form (Theorem 60.2.1): for prime factors $a_1\le\dots\le a_k$,

$$f_W(n)=\mathrm{rd}\Bigl|\sum_{j=1}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)\bigl(W_{k-j}-W_{j-1}\bigr)\Bigr| .$$

- **When every orbit collapses to 0 (Theorem 60.4.1).** $f(n)<n$ for every $n\ge2$ exactly when $W_1-W_0\le1$ and $W_{m-1}-W_0\le2^{m-1}$ for every $m\ge3$: the weights grow no faster than doubling. Binary weights sit on the boundary. Primorial weights $1,2,6,30,\dots$ fail at three factors ($f(44)=45$) and at four ($f(24)=29$). Golden-ratio weights pass; $e$ and $\pi$ fail (Proposition 61.7.1, Computation 61.7.2).
- **The growth set has density 0 (Theorems 61.2.5, 61.2.8, 61.2.9).** Under primorial weights capped at 29#, every $n$ with $f(n)\ge n$ has $n/P(n)<64{,}463{,}596{,}641$, where $P(n)$ is its largest prime factor, and at most 36 prime factors. For three to five factors the growth set is described exactly.
- **Two cycles and a steady 3.2% (Computations 61.3.1–61.3.2).** Below $2^{24}$ the only cycles other than $\lbrace0\rbrace$ are $(80,627)$ and $(1900,3637,3636,20719,20718,33321)$, and 3.2033% of starts end in one of them. Block by block the rate holds steady while the growth set thins out (Figure 1). Sixteen values carry 94.7% of the survivors into the cycles; seven of them are three-factor numbers with outer gap 16, which map to $80=5\cdot16$ (Proposition 61.5.1, Figure 2a).
- **Parity and descent to $2^{25}$ (Proposition 62.1.1, Lemma 62.1.3, Computation 62.3.1).** $f(n)$ has the parity of $a_k-a_1$: odd numbers map to even ones and even numbers that are not powers of 2 to odd ones. So the cycles alternate odd and even and have even length, and the least member of any cycle is a growth point. Every start below $2^{25}$ ends in 0 or one of the two cycles.
- **The family $4P$ at 25 digits (Proposition 62.1.4, Computations 62.3.2–62.3.3).** $f(4P)=5(P-2)$ always grows, and the orbit is back below $4P$ at the next step whenever $P-2$ has at most three prime factors: 98.66% of 381,155 starts with $P$ near $10^{24}$. Of those starts 3.200% end in a cycle, and of 3,000 random 25-digit starts 2.90%, against 3.2033% below $2^{24}$.
- **A step is the largest prime factor times a fading weight (Identity 62.3.4, Computations 62.3.5–62.3.7).** $f(n)=D_1P(n)+R(m)$ exactly, so $\log f(n)/\log n$ is Dickman's $\log P(n)/\log n$ plus $\log D_1/\log n$, which falls from 0.236 at $10^6$ to 0.104 at $10^{24}$. Growth rarely follows growth (2.3% of steps, against 16.8% after an ordinary step) because growth points are mostly even and their images odd; growth can still come back one step later, so a two-step contraction at growth points is refuted.
- **Binary weights to $10^{24}$ (Computations 62.4.1–62.4.2).** The mean number of steps to 0 grows like $\ln\ln n$, from 8.47 at $10^6$ to 11.86 at $10^{24}$, and halving never took more than 3 steps in 61,047 sampled starts.
- **Prime pairs (Theorem 61.8.1, Corollaries 61.8.3 and 61.8.5).** The image of $p^r(p+g)^s$ does not depend on $p$, so each gap has a fixed list of surviving patterns. For every twin pair, $p^4(p+2)^5$ and $p^5(p+2)^4$ never reach 0; for 16 gaps $g\le200$ every such power reaches 0. Whether a start contains a prime pair barely changes its survival: no gap $g\le63$ moves it by 3 standard errors (Computation 61.8.6, Figure 2b).

![Survival by doubling block for five weight systems, and survival against growth-set share for capped primorial weights](./research/kaprekar/figures/fig1_survival_by_block.png)

*Figure 1. Every start below $2^{22}$. (a) Share of each block $[2^b,2^{b+1})$ whose orbit ends in a cycle other than $\lbrace0\rbrace$, for five weight systems (geometric $c$: $W_i=c^i$; unit-gap $c$: $W_i=c^i/(c-1)$). (b) Capped primorial weights: survival against the share of the block in the growth set $f(n)\ge n$.*

![The sixteen most frequent last values before the cycle, and survival of starts containing a prime pair by gap](./research/kaprekar/figures/fig2_feeders_and_gaps.png)

*Figure 2. Capped primorial weights. (a) The sixteen most frequent last values before an orbit enters a cycle, as shares of the 134,403 surviving starts below $2^{22}$ that are not cycle members. (b) Survival of starts in $[2^{20},2^{22})$ whose prime factors include a pair with gap $g$, with 95% Wilson intervals; the dashed line is the rate for all starts in the range.*

- Supplement 60 is certified by [`scripts/kaprekar_collapse.py`](./scripts/kaprekar_collapse.py): 29 checks, about 15 seconds (`FULL=1` adds the recorded controls: 36 checks). Three planted copies each fail. Supplements 61 and 62 are certified by [`scripts/kaprekar_orbits.py`](./scripts/kaprekar_orbits.py): 140 checks, about 40 seconds; `FULL=1`, as CI runs it, follows every start below $2^{25}$ (156 checks, about 3 minutes). It lists the few recorded figures that do not reproduce and the claims it cannot check. Three planted errors each fail. The figures of 61 are recomputed from scratch, and checked against the record, by [`research/kaprekar/make_figures.py`](./research/kaprekar/make_figures.py). The runs of 62 at 25 digits used the [Kaprekar Orbit Explorer](./research/kaprekar/explorer/), a single page that runs the map live in a browser and exports every step; its engine agrees with `kaprekar_collapse.py` on 2,932 values (`node test.js`), and `rebuild.js` reruns each run from its seed. The standalone master record and the data files are in [`research/kaprekar/`](./research/kaprekar/).
- Supplement 63 (27 December) closes four Opens and corrects eight figures of Supplement 61: under binary weights halving never takes more than five steps (Theorem 63.2.1); the shifted map $x\mapsto f(x+c)$ has cycles other than 0 under collapsing weights (Refuted 63.1.1); every start below $2^{28}$ ends in 0, $Z(80)$ or $Z(1900)$ (Computation 63.4.1); and the [Shift Perturbation Lab](./research/kaprekar/shift-lab/) is fixed, with its iterated mode now reproducing the certificate's census. Certified by [`scripts/supp63_checks.py`](./scripts/supp63_checks.py), [`scripts/kaprekar_descent.py`](./scripts/kaprekar_descent.py) and `research/kaprekar/shift-lab/test.js`.

### Adinkra codes and what 1152 does and does not do (Supplement 53, 8 November)

The Adinkra programme of S. J. Gates and collaborators classifies one-dimensional supersymmetry graph topologies by doubly-even binary codes $C$ of length $N$: the graph is the Cayley graph of $\mathbb F_2^N/C$ with the $N$ unit vectors as generators (Doran–Faux–Gates–Hübsch–Iga–Landweber, arXiv 0806.0051). The same codes build lattices by Construction A. Supplement 53 computes that dictionary and tests the 1152 and 675 coincidences that came up with it.

- **Classification (Computational Results 53.1–53.3).** A doubly-even code of dimension $\kappa(N)$ exists for every $N\le 24$, matching Eq. (13) of the paper. Doubly-even self-dual codes: one class at $N=8$ (Hamming), two at $N=16$ ($e_8\oplus e_8$ and $d_{16}^+$), nine at $N=24$. The root count of Construction A is $2n+16A_4$; at $N=24$ it gives $24h$ for nine of the 24 Niemeier lattices.
- **$N=16$: cospectral and not isomorphic (Computational Result 53.4).** The two Adinkra graphs have 256 vertices, are 16-regular, and share a spectrum, but they are not isomorphic (distance layers $1,16,78,112,49$ versus $1,16,57,112,70$). The lattices the codes build are the two even unimodular lattices of rank 16. That is a structural dictionary, not a physical bridge.
- **$N=4$ is the framework's $D_4$ (Computational Result 53.5).** Construction A of $\lbrace0000,1111\rbrace$ is the Hurwitz order doubled, 24 roots, $\lvert\mathrm{Aut}\rvert=1152=\lvert W(F_4)\rvert$. The framework's $W$, right multiplication by $q_H=(1+i+j+k)/2$, has order 6 and permutes the 3 frames cyclically.
- **The 1152 match is arithmetic, not a group link (Logged 53.8).** $\varphi(5040)=1152=\lvert W(F_4)\rvert=\lvert\mathrm{Aut}(K_{4,4})\rvert$, but $W(F_4)\not\cong\mathrm{Aut}(K_{4,4})$. The match is explained by 3-smoothness: $\varphi(m!)$ is 3-smooth exactly for $m\le 9$, and equals an irreducible Weyl order only at $m=3,4,6,7$.
- **Why each $2A_2$ anchor has exactly 3 completions (Proposition 53.9.1).** An anchor is one root pair from each fixed $A_2$. The roots of $E_8$ orthogonal to both form a $D_6$; a completion is a frame of that $D_6$, i.e. a perfect matching of its 6 coordinates into 3 pairs. The order-3 element acts on those coordinates as $(123)(456)$, with no fixed roots. A matching invariant under that permutation cannot pair inside a triple (3 is odd), so it is a bijection of the two triples that commutes with the 3-cycle, and there are exactly 3 such bijections. Thus $27=9\times 3$ is forced, and $675=2025/3$ is the case with no fixed frame: the whole $675/27$ picture follows from counting plus the order-3 structure of $W(E_8)$, not from octonions.
- Certified by [`scripts/adinkra_codes.py`](./scripts/adinkra_codes.py): 54 checks, exact, about 12 seconds.

### A K3 surface inside Wilson's lattice (Supplements 50–51, 18–24 October)

A K3 surface is a compact complex surface whose second cohomology is one fixed even lattice of rank 22. A symmetry of the surface acts on that lattice, and the part it moves is a lattice in its own right. Supplement 50 finds one of these inside Wilson's octonionic Leech lattice $\Lambda_{\mathbb O}$.

- **The rank-18 lattice is a K3 lattice (Theorem 50.2).** $\Lambda_{\mathbb O}$ splits into a Barnes lattice $\Lambda_+$ (rank 6) and a complement $\Lambda_-$ (rank 18, determinant $7^3$, 5418 minimal vectors), and Nebe's structures no. 7 and no. 8 differ only on $\Lambda_-$ (Supplement 36). $\Lambda_-$ is isometric to $\Omega_7(-1)$, where $\Omega_7$ is the lattice moved by a symplectic automorphism of order 7 of a K3 surface (Garbagnati–Sarti 2007), and $(-1)$ flips its sign, since $\Omega_7$ is negative definite. The isometry is explicit: 18 vectors of $\Lambda_-$ whose Gram matrix is exactly Garbagnati–Sarti's, up to sign. This gives an octonionic model of $\Omega_7$, with its kissing number, and closes the first half of Open 36.8.
- **The symmetry is the octonion index shift (Proposition 50.1).** The map $g: i_t\mapsto i_{t+1}$ fixes $s$ and preserves $\Lambda_{\mathbb O}$. It has frame shape $1^37^3$, the order-7 type that occurs on K3 surfaces: it fixes $\Lambda_+$ and moves $\Lambda_-$. On $\Lambda_-$ the two structures are its two Gauss periods: no. 8 is multiplication by $g^3+g^5+g^6$, and no. 7 by $g+g^2+g^4$.
- **The double twist (Proposition 50.3).** All 392 twists of structure no. 7 are found explicitly. They fall into two classes of 196, which confirms Supplement 41 by a second method, and **every one of them inverts $g$**. The two classes act alike on $\Lambda_-$ and differ on $\Lambda_+$, where the sublattices they fix (rank 3) have determinants 392 and 56.
- **The K3 side (Corollary 50.4, Remark 50.5).** No symplectic symmetry of a K3 surface can invert one of order 7 (Mukai; in $M_{23}$ the two classes of order 7 are inverse to each other). So on a K3 surface a twist can only be antiholomorphic. The Klein quartic K3 surface $x^3y+y^3z+z^3x+w^4=0$ shows the whole pattern: a symplectic $7{:}3$, and two antiholomorphic involutions (complex conjugation, and complex conjugation followed by $w\mapsto iw$) that invert the order-7 symmetry, agree on $x,y,z$ and differ on $w$, just as the two twist classes agree on $\Lambda_-$ and differ on $\Lambda_+$. For the antiholomorphic part that is still an analogy (Open 50.6).
- **The index shift is the K3 automorphism (Supplement 51, 24 October).** Garbagnati and Sarti's symplectic automorphism of order 7, rebuilt from their elliptic K3 surface, is carried to $g$ by an explicit isometry of $\Lambda_-$ (Theorem 51.1). By Nikulin's uniqueness theorem the same holds on every K3 surface with such an automorphism. With PARI, the whole symmetry group of $\Omega_7$ has order 14112, and every symmetry comes from structure no. 7 or one of its twists. The symmetries that act trivially on the discriminant group, as a symplectic K3 automorphism must, are exactly the octonion index maps $i_t\mapsto i_{at+b}$, $a\in\lbrace1,2,4\rbrace$, a group $7{:}3$ (Computation 51.2). So on the Klein quartic K3 surface the symplectic $7{:}3$ acts on its coinvariant lattice exactly as these index maps act on $\Lambda_-$ (Corollary 51.3).
- **The two twist classes are the two glues (Supplement 52, 28 October).** Supplement 41 found structure no. 7 twisted in two ways, with one code over $\mathbb F_7$ and the two glues $D_{12}^+$ and $D_{12}^-$. The twist $\sigma$ and its class are the $D_{12}^-$ one; the other class is $D_{12}^+$. Both are matched by explicit isometries onto the model lattices. The proof that they differ uses two invariants, the parity of the glue relative to the code and $\det(\Lambda^c\cap\Lambda^g)=392$ or $56$; the code and the short-vector counts of the fixed and anti-fixed lattices do not separate them.
- Certified by [`scripts/k3_order7.py`](./scripts/k3_order7.py): 44 checks, exact, about 40 seconds; the group computation of 51.2 is exploration, with PARI. Exploration code: [`research/nebe72/k3/`](./research/nebe72/k3/).

### Adinkra codes and lattices (Supplement 53, 8 November)

The Adinkra topologies of Gates and collaborators are Cayley graphs of $\mathbb F_2^N/C$ for doubly-even codes $C$, and Construction A turns the same codes into lattices. The certificate [`scripts/adinkra_codes.py`](./scripts/adinkra_codes.py) (81 checks, exact, about 10 seconds) checks:

- **Classification.** $\kappa(N)$ for $N\le24$; the doubly-even self-dual codes (1, 2, 9 classes at $N=8,16,24$; the mass formula exhausts $N=16$); root counts $2n+16A_4$, giving $E_8$, $E_8\oplus E_8$, $D_{16}^+$ and nine Niemeier lattices.
- **$N=16$.** The two Adinkra graphs are cospectral (all 256 characters, exactly) and not isomorphic.
- **$N=4$.** Construction A of $\lbrace1111\rbrace$ is the Hurwitz order, $|\mathrm{Aut}|=1152=|W(F_4)|$, three frames, and the framework's $W$ permutes them cyclically.
- **$N=8$.** $E_8$ has 2025 frames; the octavian right multiplications give frame orbits $\lbrace3:675\rbrace$, which three of the four order-3 classes of $W(E_8)$ also give. The fourth fixes 27 frames.
- **Added 12 November.** $Q\rtimes S_4\cong$ the order-192 stabiliser of a complementary pair in $\mathrm{Aut}(\mathrm{Hamming})$; the octavian right multiplications generate exactly $W(E_8)^+$ (order 348,364,800); the 3 completions per $2A_2$ anchor derived (3 bijections commuting with a 3-cycle); an order-7 element's cycle types; $\chi(T^4/W(F_4))=1$; the $71\times71$ grid ($71^2=7!+1$, 1152 lanes numbered from 0, multiplication by 71 is the transpose, what remains after the lanes); $720720=\mathrm{lcm}(1..16)=7!\cdot143$; a prime-generator test and the half-turn bridge pairing recorded as null results, order 7 in $\mathrm{PSL}(2,71)$ ($1^2 7^{10}$ on 72 points) and Pisano periods (standard).
- **Not a link:** $\varphi(5040)=|W(F_4)|$ is explained by 3-smoothness (Correction 20.2 stands), and $W(F_4)\not\cong\mathrm{Aut}(K_{4,4})$.

![Spectrum and distance profile of the two N = 16 Adinkra graphs](./figures/latest/adinkra16.png)

*The two $N=16$ Adinkra graphs, Cayley graphs of $\mathbb F_2^{16}/C$ for the doubly-even self-dual codes $C=e_8\oplus e_8$ and $d_{16}^+$, recomputed here. (a) The eigenvalues are $16-2\thinspace\mathrm{wt}(c)$ over $c\in C$, so the equal weight enumerators give equal spectra. (b) The number of vertices at each distance differs (78 against 57 at distance 2), so the graphs are not isomorphic.*

### The Logged registry entries, regenerated (Supplement 54, 15 November)

The certificate [`scripts/registry_logged_sweep.py`](./scripts/registry_logged_sweep.py) (31 checks, about 2 seconds) regenerates the 14 Logged entries of Part 1 with base-rate controls. Every recorded number reproduces. Three statements are corrected (the "$m\equiv5\bmod6$" inference for Brown numbers, the explanation of $73^2-5040=17^2$, and the base rate of 561 among divisors of 5040). The remainder 24 in Registry 123 is explained by $744=24+720$ and a cubic residue modulo 7. The rest are ordinary at their base rates; none is promoted.

### The 71/127 lock on the Brocard–Pell unit (Supplement 55, 29 November)

The certificate [`scripts/brocard_lock127.py`](./scripts/brocard_lock127.py) (260 checks, about 5 seconds) runs Proposition 43.7 for $p=71$ and $p=127$ on $4\le n\le55$. It reproduces Computation 2.9, passes the three Brown numbers, and excludes 40 of the 48 values of $n$ in $8\le n\le55$, because the ranks divide $p\mp1\in\lbrace70,72,126,128\rbrace$ (lcm $8!$) and the conductor is usually divisible by them. **It adds no new exclusion**: Proposition 45.2 is stronger on every $n$ tested. The 32 residues of Cerdá's table mod 5040 (a withdrawn paper) are exactly $\lbrace m-71 : m^2\equiv1\bmod 5040\rbrace$.

![How many of the 48 values of n from 8 to 55 each test excludes](./figures/latest/lock127.png)

*How many of the 48 values $8\le n\le55$ each test excludes: the quadratic-residue sieve at 71 and 127, the lock (Proposition 43.7) at each prime and at either, as the recorded run of `brocard_lock127.py` reports them, and Proposition 45.2, which excludes every one (Computation 45.4.1).*

### The quaternionic side: Wilson's Hurwitz Leech lattice and the Hurwitz orders in $2{\cdot}A_7$ (Supplements 56–57, 2–3 December)

The framework's $W$, right multiplication by $q_H=\tfrac12(1+i+j+k)$, was a statement about one copy of the Hurwitz order. Supplements 56–57 lift it to Wilson's quaternionic Leech lattice $\Lambda_{\mathbb H}\subset\mathcal H^6$ and match it to the octonionic one.

![The 24 Hurwitz units in three frames, and how W moves each frame onto the next](./figures/latest/hurwitz_frames.png)

<p align="center"><img src="./figures/latest/hurwitz_frames.gif" width="340" alt="The 24-cell turning under right multiplication by a power of (1+i+j+k)/2; every third of the loop the colours move one frame on"></p>

*(a) The 24 Hurwitz units, the vertices of the 24-cell, projected from four dimensions: three frames of 8, each four orthogonal pairs $\pm u$. Construction A of the code $\lbrace1111\rbrace$ gives the same 24 vectors. (b) $W$ has order 6 and carries each frame onto the next; the 48 reflections of $F_4$ generate a group of order $1152=\lvert W(F_4)\rvert$. All recomputed here. The animation applies $W$ continuously, $x\mapsto x\thinspace q_H^{\thinspace t}$ for $0\le t\le3$, a rotation of 4-space: after each third the vertices are back in place and the colours have moved one frame on.*

- **$\Lambda_{\mathbb H}$ certified, and $W$ is a scalar on it (56.1–56.3).** Built from the congruences printed by Basak (after Wilson 1982), $\Lambda_{\mathbb H}$ is even unimodular with 196560 vectors of norm 4. Reduced modulo powers of $(1+i)$ it gives the repetition code, the hexacode and the sum-zero code over $\mathbb F_4$. $W$ in every slot is an automorphism with frame shape $1^{12}6^{12}/2^{12}3^{12}$, and its square fixes no vector.
- **Monomial automorphisms (Computation 57.1, Correction 57.1.1).** With a sign pattern and a permutation of the six slots, all 1152 elements of $W(F_4)$ act; the slot permutations are $\mathrm{PSL}_2(5)$ or $\mathrm{PGL}_2(5)\setminus\mathrm{PSL}_2(5)$ on $\mathbb P^1(\mathbb F_5)$. The earlier count of 288 was a count in one coordinate system and is withdrawn as new.
- **The 56/14 theorem (Theorem 57.2).** $\mathrm{Aut}_{\mathbb Z[s]}(L)=2{\cdot}A_7$ has 70 elements of $W$'s type, the lifts of the 35 three-cycles on $i_0,\dots,i_6$. A Fano line acts on its own quaternion subalgebra by right multiplication (14); a triangle acts by left multiplication on the subalgebra of the line disjoint from it (56). The four letters off a line carry a Hurwitz order, which explains the split.
- **$E_8$ over $\mathcal H\otimes\mathbb Z[s]$ (Proposition 57.3).** $L$ is free of rank 1, and its form is $\mathrm{Tr}_{K/\mathbb Q}\mathrm{trd}(c\thinspace x\thinspace y^*)$ for an explicit Hermitian $c$ with $\mathrm{nrd}(c)=1/14$. The Hermitian group is cyclic of order 6.
- **An explicit dictionary (Computation 57.4).** An isometry $\Lambda_{\mathbb H}\to\Lambda_{\mathbb O}$ carries right multiplication by $\mathcal H$ to the diagonal Hurwitz order, $W$ to the lift of $(i_4\thinspace i_5\thinspace i_6)$, and the octonion $s$ to a block matrix of Eisenstein units with $S^2+S+2=0$.
- Certified by [`scripts/quaternionic_leech.py`](./scripts/quaternionic_leech.py): 46 checks, exact, about 3 to 5 minutes. Seven planted copies each fail.

### The prime word in the modular group (Supplement 58, 3 December)

A visualizer that walks $n=1,2,\dots$ and treats prime steps differently, read in $\mathrm{PSL}_2(\mathbb Z)$: a prime step is $S:x\mapsto-1/x$, any other step is $T:x\mapsto x+1$, so a prime gap $g$ contributes $ST^{g-1}$. Gap 2 gives $ST$, of order 3, and each twin is absorbed into its neighbours by $(ST)^3=1$. Below $10^7$ there are 60178 absorptions, which is the twin count plus the quadruplets, quintuplets and sextuplets, counted exactly. With the twin-admissible box constants, the constellation counts match Hardy–Littlewood to $10^8$. **The claim that 71, 5040 and 24 came out of the walk is refuted**: they were inputs. Certified by [`scripts/prime_word_psl2z.py`](./scripts/prime_word_psl2z.py): 22 checks, about 30 seconds.

![The 1,200 absorptions beyond the twins below ten million, and constellation counts against Hardy–Littlewood](./figures/latest/prime_word.png)

*(a) Below $10^7$ the walk has 58,978 twin gaps and 60,178 absorptions; the 1,200 extra are the quadruplets and quintuplets less the sextuplets (Theorem 59.2.1), each pattern counted here from a fresh sieve. (b) Each constellation for $10^7<p\le10^8$ against Hardy–Littlewood, with the singular series and the integral computed here; bars are two Poisson standard errors. The sextuplets, 64 against 52.3 predicted, are 1.6 standard errors out.*

### The twin-admissible box and the twin variance law (Supplement 59, 3 December)

- **Three opens of Supplement 58 closed.** The absorption identity holds for every $x$ (Theorem 59.2.1): modulo 3 and 5 only nine short runs of gaps from $\lbrace2,4\rbrace$ are admissible, and every gap $\ge6$ is a wall. The boundary point $\xi$ of the walk is irrational (Theorem 59.3.1). The constellation counts agree with Hardy–Littlewood to $10^9$ (59.4).
- **The walk adds nothing new (59.1).** Against shuffled and Markov null models, its residual tracks local constellations and the mod-5 constraint on quadruplets, which a direct count finds faster.
- **The box sets the spread, not the mean (Correction 59.5.4).** Twins fill the classes of the box evenly on average, as Remark 4.2 of the box note says, but they are spread more evenly than random placement, and more so when $q$ is smooth.
- **The twin variance law (59.6).** The variance of twin counts over the $\varphi_2(q)$ admissible classes mod $q$ is written exactly as a sum of 4-tuple Hardy–Littlewood constants over $h\equiv0\pmod q$. At each $p\mid q$ those constants collapse onto the box's own axes. With no free parameters the prediction matches all ten moduli tested, at $10^8$ and $10^9$ (20 cases, mean $z=+0.07$, spread 0.95). Conditional on Hardy–Littlewood, the leading term gives a ratio tending to $1-\tfrac12(1-\log q/\log x)^2$, the residue-class counterpart of the short-interval law $1-\theta^2/2$ of Jiang–Jackson–Rios and Merdy. The method is Friedlander–Goldston's; the twin form for residue classes is new as far as we know.
- Certified by [`scripts/twin_box_variance.py`](./scripts/twin_box_variance.py): 18 checks, about 20 seconds (`FULL=1` adds the $10^9$ counts: 19 checks, about 75 seconds). Three planted copies each fail.

### Brocard's problem: where it stands (Supplements 44–48, 13–16 October)

**Still open.** The equation $n!+1=m^2$ has no solution below $n=10^{15}+10^8$ other than $n=4,5,7$ (Epstein–Glickman with Supplement 44), and the program has narrowed what a larger one would have to look like.

- **Searched (Supplement 44).** A Wilson-reflection quadratic-residue sieve ([`scripts/brocard_hunter.py`](./scripts/brocard_hunter.py)) with independent routes and verifiable certificates finds no solution for $8\le n\le10^9$, nor for the first $10^8$ values past the published $10^{15}$ bound. Each block is recomputed by a second route.
- **Why searching buys little (Supplement 45).** No congruence can exclude a large $n$ ([`scripts/brocard_bounds.py`](./scripts/brocard_bounds.py)). The Pell conductor bound is sharpened to $k\le(n+2)/4$. The kernel unit of $\mathbb Z[\sqrt{K_n}]$ alone, with no sieve, excludes every $8\le n\le8000$. Under Baker's explicit abc the solutions are only $4,5,7$ (Bolvardizadeh 2022, reproduced). The open target that would prove Brocard: the kernel unit exceeds $2\sqrt{n!}+2$ for every $n\ge29$ (Open 45.8).
- **The exponent is 1, 2, 3 or 6 (Theorem 46.3).** For every $n\ge2\cdot10^6$, a solution is the fundamental unit itself ($j=1$) or comes from one of three fixed equations $n!=P_j(u)$, $j=2,3,6$ ([`scripts/brocard_j.py`](./scripts/brocard_j.py)). It is proved for every such $n$ at once, with no search. The proof is computer-assisted, in certified interval arithmetic. An earlier external review's four points are addressed in 46.7, the constants were recomputed independently in Review 48.6, and an independent human check is still pending.
- **What the zeta function sees (Supplement 47).** Dirichlet's class number formula ties the kernel unit to the class group ([`scripts/brocard_class.py`](./scripts/brocard_class.py)). The narrow class groups, exact to $n=52$ and computed with PARI to $n=170$, are a genus part forced by Gauss times a principal genus $g_n$ that is usually 1, with odd part and 4-rank at Cohen–Lenstra and Fouvry–Klüners frequencies. Open 45.8 becomes an explicit ceiling, $g_n<G_n$, tightest at $n=33$ ($6$ against $6.83$) and growing exponentially after. The zeta function sees only the product $h^+R^+$, and Brocard needs the split, so this explains the target without proving it. Correction: the target fails at 20 values below 29, not 21.
- **The ledger (Supplement 48).** The refined test that would leave $j=1$ as the whole problem, run at every $n$ up to $10^7$ ([`scripts/brocard_ledger.py`](./scripts/brocard_ledger.py)). For $j=3,6$ the parity of the exponents in $n!$ alone suffices at every $n$; the worst cases are Berend points, where many small primes have even exponent at once. For $j=2$ the test is a balance (the odd-exponent primes must carry half of $\ln n!$), and it fails at 17 values of $n$ up to 10540. Proving it for all $n$ would take primes in short intervals, digit sums in many bases at once, and Legendre symbols of factorials (Open 48.5); explicit prime counts in progressions certify at most about 7% of the pool, where a third is needed.

### Stepping back (Supplement 49, 17 October)

All the open problems, side by side, in case one crosses over to another.
- **Open 17.6 is a Brocard-type problem (Logged 49.1).** The distance from $\mathrm{lcm}(1,\dots,n)$ to the next square is a square exactly when that lcm has a divisor very close to its square root. Brocard asks the same of $n!$, with a far narrower window. One divisor-counting model fits both stops, after $n=36$ and after $n=7$. Heuristic, so Logged.
- **The 5040 twists of no. 9 (Proposition 49.2)** are the involution class $2B$ of $J_2.2$, each counted twice by sign. Their $7!$ is $\lvert J_2\rvert=5!\cdot7!$, with no link to Brocard's $7!$.
- **The primes 11 and 23 are out of reach (Corollary 49.4).** No $\sqrt{-7}$ structure on the Leech lattice has a symmetry of order 11 or 23.
- **The hard core is a few problems of known kinds:** regulators (45.8), short intervals and digit sums (48.5), and the $[72,36,16]$ code. None of the framework's own tools reaches them yet. Residue classes cannot decide 48.5(b): the parity of $\nu_2(n!)$ is $n$ plus the Thue–Morse sequence (Remark 49.3).

### Reviews and audits

- **An external review (Supplement 42, 12 October).** An adversarial review by another AI system reproduced the 5040/71 arithmetic, the Brocard range and the Geometric Sorting counts. It also found two real defects in a machine-learning experiment (kept privately, outside this repository); both are corrected and tested, and the corrections are listed [below](#corrections-on-record). The claims index ([`scripts/claims_index.py`](./scripts/claims_index.py)) now runs on every change, text included.
- **The Brocard–Pell audit (Supplement 43, 12 October).** Every implication of §§1–7 rechecked by hand, every table recomputed ([`scripts/brocard_audit.py`](./scripts/brocard_audit.py)). The dictionary stands, now fully proved for $n\ge3$. Lemma 5.1 is corrected, and the claim that Brocard is "reduced to Type C" is withdrawn: all three types are Brocard solutions, so none is excluded above $10^{15}$. New: $71$ divides the Pell $y$ of $13!$ because its rank, 12, divides the conductor index 48.
- **An audit of Supplements 44–48 (Review 48.6, 17 October).** Every program rerun; Theorem 46.3 and the ledger recomputed by a second program that shares no routine with the first ([`research/brocard/audit_46_48.py`](./research/brocard/audit_46_48.py), mpmath and NumPy); the proofs read line by line. Nothing stated as proved or computed was false. Four printed bounds had been rounded the wrong way in the last digit, one step lacked its proof, and a list missed one prime; all are corrected. The parity scan to $10^7$ is now decided in exact integer arithmetic.
- **An external gap review (Review 49.6, 17 October).** Another AI system's review of Masters 11 and 12 proposed seven forward paths. Each was checked against the record, and none is both new and workable. Two of the checks are recorded: a reduction of $\mathbb Z[\sqrt{n!}]$ modulo 5040 sees every $n\ge7$ as $n=7$ (Proposition 49.7), and Dirichlet characters cannot produce the character degrees of $W(F_4)$ (Remark 49.8).

---

## Atlas: AI that reads and edits without losing anything

**Atlas keeps an exact record of your document or picture, so an AI can read all of it and change only what you ask, with nothing else lost, ever.**

| | without Atlas | with Atlas |
|---|---|---|
| **Long document** (81,000 tokens, 16 questions) | cut off at the budget: **2 / 16** answered | **16 / 16**, at a fifth of the reading of the next-best method |
| **Picture edited 40 times** | redrawn each time: picture destroyed | everything not asked about stays **exact**; undo returns the original |
| **Large floor plan** (7200×5100, small print) | **5 / 12**, with 7 wrong part numbers | **12 / 12** |

![40 real edits: original, whole-picture redraw, Atlas, ideal](./figures/atlas/real_edits_montage.png)

**Atlas** · v0.4.0 · runs locally, uploads nothing itself · plugs into Claude Desktop and Claude Code · 61 automated tests, passing on Linux and Windows · **source code private:** available for licensing, pilots and evaluation on request (davidfreehahn@gmail.com)

### How it works

Long working documents decay when an AI reads them. The app truncates them, pulls out fragments, or compacts the conversation, and the model works from the gist. Corrections, open items and late supplements go first, because they are short and scattered. Over two years this repeatedly cost this research record material.

Atlas reorganizes the document before the model sees it, on the prime/composite idea behind this program:

| layer | contents | role |
|---|---|---|
| **core** (primes) | the heading map, every key statement (Theorem, Correction, Open, Decision:, Update: …), a pointer to every other block | read completely, first, within a token budget |
| **detail** (composites) | every other block verbatim, each with an ID and SHA-256 | fetched by ID when needed |
| **filler** | exact repeats, stored once | never re-read |

- **Lossless.** A manifest rebuilds the source byte for byte, including encoding and line endings, and `verify` proves it.
- **Edit by block ID.** Every earlier version is logged, and the original is always recoverable.
- **Connects to AI apps.** It ships as an MCP connector with 17 tools (9 for documents, 8 for pictures) that runs locally (Claude Desktop, Claude Code); the connector itself uploads nothing.

### The tests

**On Part 2 of the research record** (81,247 tokens), 16 plain-language questions at a 20,000-token budget, each method read by a fresh model that had never seen the document:

| method | correct | what was read |
|---|---|---|
| truncate at the budget | 2 / 16 | the first quarter of the file |
| per-question retrieval | 16 / 16 | 20,000 tokens for every question |
| **Atlas** | **16 / 16** | the 19,645-token core once, plus 3 block fetches (about a fifth of retrieval's reading) |

**Images, too.** The same idea works for pictures: a coordinate profile logged once, an overview read first, full-detail tiles by ID, and edits locked to the exact area they change. A real AI image model redrew the picture after every edit.

- **40 real edits** (badge and helmet recoloured, alternating). Redrawing the whole picture destroyed it and made the name tag unreadable. Under Atlas, everything but the two objects stayed exact, and undo returned the exact original.
- **100 and 1000 edits.** Not one never-edited pixel changed under Atlas, at 384 and at 1024 pixels.
- **Large images.** On a 7200×5100 floor plan with small annotations, a reader given the image as the app delivers it got 5 of 12, with 7 wrong part numbers; with the Atlas overview and tiles, 12 of 12.


At a 40,000-token budget the core holds all 252 key statements in full. 61 automated tests (40 for documents, 21 for pictures) cover round trips (including 4,000 fuzzed documents, CRLF, Windows-1252 and BOM), edit semantics and history, budget behaviour, label packs, logic-safe filler trimming, masks, tamper detection, patch storage, and the connector end to end over MCP. They pass on Linux and on Windows 11.


**Status.** Working prototype, installed and tested on Windows with Claude Code as well as on Linux.

- **Done:** the question test with fresh AI readers (16/16 on Part 2 of the record, above).
- **Next:** the same questions through the API kit with several models, and tests on real documents and large images.

The Atlas source code, its test report, the quality-assurance record and a comparison with 14 related tools are not in this repository; they are available on request for licensing, pilots or evaluation.

---

## Work with me

I build careful, verifiable tools and research, and I'm looking for the right place to put them to work.

- **Career opportunities.** Roles in AI tooling and evaluation, research engineering, and data and verification work: anywhere a result has to be checked before it is trusted.
- **Study and scholarships.** I'm a former student of Kent State University at Tuscarawas, hoping to go back to college and take classes. I'd welcome scholarship, sponsored-study or continuing-education opportunities, and faculty who want to check or extend a result here.
- **Professional collaboration.** Research partnerships, consulting, and licensing or piloting Atlas.

Every result here is graded, regenerated from exact arithmetic or tested, and retracted in public when it fails. That is the standard I bring to shared work.

**Contact:** davidfreehahn@gmail.com · New Philadelphia, Ohio

---

## Programs

Each program is a standalone Python 3 file using only the standard library and exact integer or rational arithmetic. Each prints its checks and exits 0 only if all of them pass. CI ([`verify.yml`](./.github/workflows/verify.yml)) reruns every one of them on every change to code, together with two independent cross-checks in [`research/brocard/`](./research/brocard/) (SymPy for Supplement 43; mpmath and NumPy for Supplements 46 and 48). Changes to text alone skip that run to save Actions minutes, but always run the claims index ([`claims.yml`](./.github/workflows/claims.yml)), which fails if a document cites a program that does not exist or that CI does not run. A recorded re-run of all 42 workflow steps outside CI, with each step's full output, is in [`docs/VERIFICATION.md`](./docs/VERIFICATION.md) (9 December 2026: 42 of 42 pass).

| Program | What it certifies | Runtime |
|---|---|---|
| [`framework_defs.py`](./scripts/framework_defs.py) | Canonical definitions (GS, GS$_-$, Sophie Germain classes, chain lanes, cells), each checked against its defining property | < 1 s |
| [`master11_checks.py`](./scripts/master11_checks.py) | The theorems of Part 1 (foundations): R3, 5, 8, 9, 14, 15, 67, 75, 90, 92, 107 | < 1 s |
| [`supp26_checks.py`](./scripts/supp26_checks.py) | Exact continued fraction of $\log_2 3$ and $\log_7 2$; Rabinowitsch for every $A<5000$; the 720720 / 1001 ladder | ~1 s |
| [`octoleech_bars.py`](./scripts/octoleech_bars.py) | Same bar gives $E_8^3$ (720 roots in three slot-blocks); opposite bars give Leech (0 roots) | ~1 min |
| [`octoleech_tensor.py`](./scripts/octoleech_tensor.py) | $s^2+s+2=0$ and the $\mathbb{Z}[\alpha]$-module structure; $L/Ls\cong L/L\bar s\cong\mathbb{F}_2^4$; all 16 codes of length 3 give even unimodular lattices: 2 Leech, 14 $E_8^3$; $\mathrm{Aut}_{\mathbb{Z}[\alpha]}(E_8,s)=2{\cdot}A_7$ | ~80 s |
| [`nebe72_counts.py`](./scripts/nebe72_counts.py) | $R_s$ and $L_s$ are Hermitian $\mathbb{Z}[\alpha]$-structures on Wilson's Leech lattice; Barnes $\otimes$ Leech has 1008000 and 612864 norm-6 vectors (Nebe's structures no. 8 and no. 7) | ~2 min |
| [`nebe72_extremal.py`](./scripts/nebe72_extremal.py) | Builds $\Lambda'$ from Wilson's $\Lambda_{\mathbb O}$ and two octonion triples: even unimodular, $s$-stable, 196560 minimal vectors; Wilson's rule on $\Lambda'$ has no norm-6 vectors, so it is extremal of rank 72 | ~1 min |
| [`left_right_split.py`](./scripts/left_right_split.py) | Supplement 36: hand-proof ingredients for $sL\subseteq L$, $Ls\subseteq L$; $L_s$ and $R_s$ commute, agree on $\mathbb Z[\alpha]s$ and are conjugate on $A_6$; $\Lambda_{\mathbb O}$ splits as Barnes (rank 6, 42) $\perp$ rank 18 (5418), index $7^3$; $L_s$ does not preserve $\Lambda'$ | ~30 s |
| [`s_to_monster.py`](./scripts/s_to_monster.py) | Supplement 37: $w^2=-7$ and the octonion $i$ in $s$; the step $x\mapsto sxs^{-1}$ has cosine $-3/4$; $\pm\mathrm{PSL}_2(7)$ (Barnes) and $2{\cdot}A_7$ preserve $\Lambda_{\mathbb O}$ and commute; 54 frame shapes, all $\mathrm{Co}_0$ classes; 39 fixed-point-free, 39 Monster classes | ~20 s |
| [`s_twist.py`](./scripts/s_twist.py) | Supplement 38: $\tau$ = reflect in $s$, reverse indices; $\tau(xs)=\tau(x)\bar s$; the involution $\sigma$ preserves $\Lambda_{\mathbb O}$, swaps $R_s,R_{\bar s}$, normalizes $G$ with outer action on both factors; coset census: 18 frame shapes, 7 new Monster classes | ~1 min |
| [`co1_maximal.py`](./scripts/co1_maximal.py) | Supplement 39: exactly 35280 and 2352 automorphisms of $\Lambda_{\mathbb O}$ commute with order-7 elements of frame shapes $7^4/1^4$ and $1^37^3$, so the centralizers in $\mathrm{Co}_1$ are $7\times A_7$ and $7\times L_2(7)$; on $\Lambda'$, two generators give 15600 $=|\mathrm{SL}_2(25)|$ and an involution $\sigma'$ swaps $R_s,R_{\bar s}$ and normalizes it | ~75 s |
| [`lab_certify.py`](./scripts/lab_certify.py) | Supplement 39: the 1026 slot-wise operators on $\Lambda_{\mathbb O}$ and 2 on $\Lambda'$; diagonal $L_t$ for the 16 Hamming-code patterns; norm-6 counts class by class; the code map at length 4 (67 codes, 8 rootless, 146880 norm-4 vectors) and the root criterion | ~35 s |
| [`twist_codes.py`](./scripts/twist_codes.py) | Supplement 40: three self-dual $[12,6,6]$ codes over $\mathbb F_7$ (bordered circulant, negacirculant, Paley); each $\Lambda(D_{12}^\pm,C)$ is a Leech lattice with norm-6 counts 0 / 1008000 / 2419200 (nos. 1, 8, 9); explicit isometries carry $\Lambda'$ and $\Lambda_{\mathbb O}$ onto them with $\sigma',\sigma\mapsto$ complex conjugation | ~40 s |
| [`twisted_structures.py`](./scripts/twisted_structures.py) | Supplement 41: 64 self-dual $[12,6]$ codes over $\mathbb F_7$, with automorphism groups by backtracking and completeness by the mass formula; for each code and glue, an explicit root or a Leech lattice; the 8 Leech lattices identified by norm-6 counts as nos. 1, 2, 3, 6, 7, 7, 8, 9 | ~3 min |
| [`k3_order7.py`](./scripts/k3_order7.py) | Supplements 50–52: the octonion index shift as a symplectic K3 automorphism of order 7; $\Lambda_-\cong\Omega_7(-1)$ explicitly; all 392 twists of no. 7 invert it; the Klein quartic K3; Garbagnati–Sarti's automorphism rebuilt and an explicit isometry carrying $g$ to it | ~30 s |
| [`registry_logged_sweep.py`](./scripts/registry_logged_sweep.py) | Supplement 54: the 14 Logged entries of Part 1 (Registry 36, 58, 80, 87, 97–101, 122–125, 135) regenerated with base-rate controls; 31 checks, ~2 s |
| [`brocard_lock127.py`](./scripts/brocard_lock127.py) | Supplement 55: the 71/127 lock on the Brocard–Pell unit for $4\le n\le55$ (Proposition 43.7, ranks dividing $p\mp1$, comparison with Proposition 45.2 and the quadratic-residue sieve, the 32 classes mod 5040); 260 checks, ~5 s |
| [`quaternionic_leech.py`](./scripts/quaternionic_leech.py) | Supplements 56–57: Wilson's quaternionic Leech lattice from Basak's congruences (rank 24, det 1, 196560 norm-4 vectors); $W$ as a scalar with frame shape $1^{12}6^{12}/2^{12}3^{12}$; the $\mathbb F_4$ layers and the hexacode; $\lvert\mathrm{Aut}_{\mathbb Z[s]}(L)\rvert=5040$ and the 56/14 theorem; the 35 Hurwitz orders in $2{\cdot}A_7$; $E_8$ over $\mathcal H\otimes\mathbb Z[s]$ with explicit $c$; the isometry $\Lambda_{\mathbb H}\to\Lambda_{\mathbb O}$; monomial automorphisms $\mathrm{PSL}_2(5)$, $\mathrm{PGL}_2(5)$; 46 checks | ~3–5 min |
| [`prime_word_psl2z.py`](./scripts/prime_word_psl2z.py) | Supplement 58: the engine's closed form; the prime word in $\mathrm{PSL}_2(\mathbb Z)$; twin absorption from $(ST)^3=1$ and its exact constellation count below $10^7$; $\xi$ and its continued fraction; Hardy–Littlewood counts with the box constants; 22 checks | ~30 s |
| [`twin_box_variance.py`](./scripts/twin_box_variance.py) | Supplement 59: the walk against null models; the absorption identity for every $x$; $\xi$ irrational; the box's first and second moments; the twin variance identity and its Hardy–Littlewood prediction on ten moduli, no free parameters; 18 checks (19 with `FULL=1`) | ~20 s |
| [`kaprekar_collapse.py`](./scripts/kaprekar_collapse.py) | Supplement 60: the base-free Kaprekar map on prime factors. The closed form against the Lab's definition on five weight systems to $10^5$; the zero set is the prime powers; the 0-traps of $x\mapsto f(x+c)$; the collapse criterion (binary weights, 20 exact weight sets, necessity witnesses); the census of $2\le n\le2000$; the audited shift report. 29 checks, about 15 s (`FULL=1`: 36); `PLANT=1..3` must fail |
| [`adinkra_codes.py`](./scripts/adinkra_codes.py) | Supplement 53: Adinkra codes, Construction A lattices, cospectral $N=16$ graphs, $N=4$ Hurwitz order and its frames, $E_8$ frames and the 675/27 control, $\varphi(m!)$ against Weyl orders, the $Q\rtimes S_4$ isomorphism, $\langle R_q\rangle=W(E_8)^+$, $\chi(T^4/W(F_4))$, the 71×71 grid, order 7 in PSL(2,71), Pisano periods; 81 checks, ~12 s | Supplement 53 |
| [`verify_pari.py`](./scripts/verify_pari.py) | Appendix P: the PARI census of [`verify.gp`](./scripts/verify.gp) (kernels, integer continued fractions, Pell units, Carmichael $\lambda$, CRT, Legendre) without PARI | < 1 s |
| [`claims_index.py`](./scripts/claims_index.py) | Not a certificate: every cited program exists and runs in CI; withdrawn statements stay withdrawn; prints which programs each supplement cites (Supplements 42, 43) | < 1 s |
| [`lab_observations.py`](./scripts/lab_observations.py) | Supplement 30: sublattice products in $L$; $\Lambda_{\mathbb O}$ and $\Lambda'$ minimal vectors, shared 12240, slot shapes, characters; $s$ on the quotients; 168 images of $\Lambda'$ | ~1 min |
| [`code72.py`](./scripts/code72.py) | Supplement 31: extended QR codes $p=7,23,31,47,71$ (doubly even, self-dual, exact minimum distance); Gleason enumerators at length 72; exact $A_{12}=2982$ for QR72 | ~10 s |
| [`code72_order5.py`](./scripts/code72_order5.py) | Supplement 32: order-5 automorphism ($e_8\oplus e_8$ fixed code, Burnside and design congruences, word-filter strength, mass-formula search size, seven-point Jacobi test: 815 survivors) | ~50 s |
| [`brocard_pell.py`](./scripts/brocard_pell.py) | Theorems 2.1 and 4.1 on $4\le n\le 14$ (or `--upto`): kernel $n!=S_n^2K_n$, integer continued fraction of $\sqrt{n!}$, Pell unit, conductor $k$, $V_k=S_n$; Prop. 2.5; Cor. 4.3; Prop. 2.0 on every $D\le$ `--prop20` | < 1 s |
| [`brocard_audit.py`](./scripts/brocard_audit.py) | Supplement 43: the audit of §§1–7, checking on finite ranges what the text proves. The units of 3640 orders $\mathbb Z[S\sqrt K]$, Theorem 4.1 for $3\le n\le20$ (false at $n=2$), Proposition 6.1 on $K\le3000$, $k\le64$, Lemma 5.1's counterexamples $n=4,5$, the rank of 71 at $n=13$ (12), the rule behind Computation 2.9, even $k$ iff $(m\pm1)/2$ square; every table of §§1–7 recomputed; helpers checked against independent routes, and against SymPy in [`research/brocard/`](./research/brocard/) | ~20 s |
| [`brocard_hunter.py`](./scripts/brocard_hunter.py) | Supplement 44: the hunter. Wilson-reflection sieve with routes F, N, D; certificates (`--cert`, `--verify-cert`); resumable hunts (`--hunt`, `--report`, `--verify-log`); `--at N` for any $n<3.3\times10^{24}$; a menu when run without arguments | ~10 s |
| [`brocard_bounds.py`](./scripts/brocard_bounds.py) | Supplement 45: local blindness; the bound $j\le(n+2)/4$ (rank halving, primitive divisors, conductors to $n=28$); the kernel-unit test (`--kernel-test N`); explicit abc; what each search bound buys | ~11 s |
| [`brocard_j.py`](./scripts/brocard_j.py) | Supplement 46: Lemma 46.1 on the cyclotomic factors of $U_j(2u,1)$; Theorem 46.3 ($j\in\lbrace1,2,3,6\rbrace$ for $n\ge2\cdot10^6$) from exact sums to $10^6$ and Bennett–Martin–O'Bryant–Rechnitzer; survivors (`--survivors N`); the refined test (`--refined N`) | ~3 s |
| [`brocard_class.py`](./scripts/brocard_class.py) | Supplement 47: exact narrow class groups of $\mathbb Z[\sqrt{K_n}]$ by cycles of reduced forms (`--table N`), genus theory class by class, the regulator on every cycle, the class number formula numerically; Open 45.8 as the principal-genus bound $g_n<G_n$ | ~5 s |
| [`brocard_ledger.py`](./scripts/brocard_ledger.py) | Supplement 48: the ledger for Open 46.6 (interval parity, small-prime parity, sign); Proposition 48.1; every-$n$ scans (`--scan`, `--sign-scan`, `--candidates`); explicit-Dirichlet reach (`--project`) | ~4 s |
| [`ring5040.py`](./scripts/ring5040.py) | $\varphi=1152$, $\lambda=12$, the unit-order census, 71 as the smallest involution, sandwich primes, the 18 solutions of $x^2-y^2=5040$, $\mathrm{GP}(12,6)$, $196560=39\cdot7!$ | < 1 s |
| [`gs_rotation.py`](./scripts/gs_rotation.py) | GS: 40 classes mod 630, contains 71 and 83, holds 30 of the 45 Sophie Germain classes; predicted ratio $26/5$ checked against primes to $10^6$ (`--full`: $10^7$); GS$_-$ and the second kind; chain lanes mod 210 | < 1 s / ~1 s |
| [`golay_standard.py`](./scripts/golay_standard.py) | Golay standard: self-dual, doubly even, 759 octads, explicit map onto the cyclic code | < 1 s |
| [`octoleech_symmetry.py`](./scripts/octoleech_symmetry.py) | $g_1,g_2$ fix $L$, $Ls$, $L\bar s$; `--order` closes $H$ to 40320 elements with centre $\lbrace\pm1\rbrace$ | 1 s / ~10 s |
| [`gross_zagier.py`](./scripts/gross_zagier.py) | Factorization of $J(d_1,d_2)^2$ from $d_1,d_2$ alone | < 1 s |
| [`archive_checks.py`](./scripts/archive_checks.py) | Every number in the Supplement 24 archive audit | ~1 s |

```bash
git clone https://github.com/DavidFreehahn/freehahn-research-portfolio && cd freehahn-research-portfolio
python3 scripts/framework_defs.py
python3 scripts/master11_checks.py
python3 scripts/supp26_checks.py
python3 scripts/octoleech_bars.py
python3 scripts/octoleech_tensor.py
python3 scripts/nebe72_counts.py
python3 scripts/nebe72_extremal.py
python3 scripts/left_right_split.py
python3 scripts/s_to_monster.py
python3 scripts/s_twist.py
python3 scripts/co1_maximal.py
python3 scripts/lab_certify.py
python3 scripts/twist_codes.py
python3 scripts/twisted_structures.py
python3 scripts/k3_order7.py
python3 scripts/adinkra_codes.py
python3 scripts/registry_logged_sweep.py
python3 scripts/brocard_lock127.py
python3 scripts/lab_observations.py
python3 scripts/code72.py
python3 scripts/code72_order5.py
python3 scripts/brocard_pell.py
python3 scripts/brocard_audit.py --full
python3 scripts/brocard_hunter.py --selftest
python3 scripts/brocard_bounds.py --selftest
python3 scripts/brocard_j.py --selftest
python3 scripts/brocard_class.py --selftest
python3 scripts/brocard_ledger.py --selftest
python3 scripts/ring5040.py
python3 scripts/gs_rotation.py --full
python3 scripts/golay_standard.py
python3 scripts/octoleech_symmetry.py --order
python3 scripts/gross_zagier.py -43 -163
python3 scripts/archive_checks.py --full
python3 scripts/verify_pari.py
python3 scripts/claims_index.py
```

No installation, no dependencies, Python ≥ 3.9. The two cross-checks in [`research/brocard/`](./research/brocard/) need SymPy, and mpmath with NumPy.

---

## Documents

In [`docs/`](./docs/): **one research record, in two parts**, with a summary to start from ([the record's start page](./docs/README.md)).

| Document | What it is |
|---|---|
| [**Current results**](./docs/CURRENT-RESULTS.md) | **Start here.** The definitions in force and the results as of 2 October 2026, with no revision history; later results are in Part 2's supplements and on this page |
| [**Research record, Part 1: Foundations**](docs/part-1/README.md) | The residue system mod $5040=7!$ and the registry of 159 entries with statements and proofs, to 11 September 2026 ([TeX source](docs/part-1/foundations.tex)) |
| [**Research record, Part 2: Brocard, Pell and the lattices**](docs/part-2/README.md) | §§0–14, the PARI/GP appendix, Supplements 15–62 and the status of every registry entry, 18 September – 9 December 2026 |
| [Research program](./docs/PROGRAM.md) | Premise, the Brocard–Ramanujan literature, what is proved, reproducibility |
| [Proofs: the Brocard–Pell dictionary](./docs/PROOFS-BROCARD-PELL.md) | Proposition 2.0, Theorems 2.1 and 4.1, Lemma 5.1, Proposition 2.5 |
| [Lemmas](docs/lemmas/README.md) · [How GS was derived](./docs/GS-DERIVATION.md) | The lemma record for the $n!$ machine; the Supplement 25 companion |

Part 1 was earlier called *Master Reference 11* and Part 2 *Master Supplement 12*; inside the record, "Master 11" and "Master 12" mean those parts. Every formula in these documents renders on GitHub.

### Grading standard

Every claim carries one grade. No floating-point value supports a promoted claim.

| Grade | Meaning |
|---|---|
| Theorem / Proposition / Lemma | Proved. Proof given or classical. |
| Identity | Direct integer equality. |
| Census / Computation | Exact arithmetic on a stated finite range. |
| Correction | Repair of a recorded figure. The old statement is named. |
| Refuted | A previously entertained identification shown false. |
| Logged | Two constructions hit the same integer; no generating map. Not promoted, not discarded. |
| Open | Well-posed, unproved. |

---

## Other research

### [Pentagonal Zero Enrichment](./research/pentagonal_zero_enrichment/)
`riemann-zeta` `statistics` `python`

Tests whether zeta-zero anomaly indices sit near generalized pentagonal numbers. Monte Carlo null, Bonferroni correction, Wilson intervals; CLI, FastAPI service and notebook. The README states its limits: significance does not establish a structural connection.

### [Base-free Kaprekar maps on prime factors](./research/kaprekar/)
`number-theory` `dynamics` `python`

The standalone master record of Supplements 60–62, its data files (prime-gap spectrum, entry values by weight system, descent to $2^{25}$, runs at 25 digits), the program that recomputes and draws the two figures above, and the Kaprekar Orbit Explorer: a page that runs the map with exact arithmetic in a browser, draws orbits live and exports every step, with its engine, a cross-check against the certificate and a script that rebuilds its runs. Supplements 60–63 are certified in [`scripts/`](./scripts/). The [Shift Perturbation Lab](./research/kaprekar/shift-lab/), the original page of Supplement 60 and its fixed copy (Supplement 63.5), is there too.

### [Wilson's Leech lattice and Nebe's 72-dimensional construction](./research/nebe72/)
`lattices` `octonions` `python`

Builds Wilson's octonionic Leech lattice with its 196560 minimal vectors, puts $\mathbb{Z}[\tfrac12(-1+\sqrt{-7})]$-structures on it from octonion multiplications, and counts norm-6 vectors of the 72-dimensional Barnes tensor products. Finds Nebe's structures no. 8 and no. 7 on Wilson's lattice, reaches all nine by a neighbour walk, and builds the extremal no. 1 (Supplement 29). The search that identified the rank-18 part with the K3 lattice $\Omega_7$ is in [`k3/`](./research/nebe72/k3/) (Supplement 50). Exploration in numpy; certificate in [`scripts/nebe72_counts.py`](./scripts/nebe72_counts.py).

---

## Repository layout

```
docs/           the research record (Part 1, foundations; Part 2, Brocard, Pell and the lattices), current results, proofs, program
scripts/        thirty-nine certified programs and the claims index (standard library only)
research/       pentagonal zero enrichment; kaprekar (master record, data, figures, orbit explorer and the Shift Perturbation Lab, Supplements 60–63); nebe72 (exploration code for Supplements 28–41; F_7 codes and the twists of no. 9, Supplement 49; K3, Supplement 50); brocard (SymPy cross-check, Supplement 43; hunt logs, Supplement 44; kernel-unit log, Supplement 45; class-group table and PARI data, Supplement 47; ledger logs, Supplement 48; mpmath/NumPy audit, Review 48.6; square-distance model and review checks, Supplement 49)
tools/          github-math (converts new text into the math forms GitHub renders); the Freehahn Lab and s-Structure Lab explorers; the prime-flip engine (Supplements 58–59)
```

Earlier exploratory projects, the earlier framework papers, the machine-learning experiments and the revision history are kept privately, outside this repository. Nothing there is part of the graded record; the claims they made that the audits regraded or excluded are listed under [Corrections on record](#corrections-on-record) below and in Part 2, Supplement 24 and Note 24.13.

---

## Corrections on record

The archive audit (Part 2, Supplement 24 Part B), the external review (Supplement 42), the Brocard–Pell audit (Supplement 43) and the later audits (47.5, Review 48.6) regraded headline numbers that earlier versions of this repository presented as validated. They stay listed so the old statements are traceable. The signal-decay and lattice-drift rows refer to experiments kept privately. In this table "GS" means the earlier residue list, now the companion set GS$_-$.

| Old claim | Now | Ref. |
|---|---|---|
| GS prime density 5/18 "formally proven" | Computation: $40/144$ classes mod 630, fixed by the choice of $S_{210}$; Dirichlet gives the density | 24.1 |
| GS classes enriched 1.56× (twins), 1.58× (Sophie Germain) | Depleted: 0.66 and 0.06, forced mod 3. The current GS is enriched 5.2× for Sophie Germain, as predicted | 24.2, 25.6 |
| 71 and 83 are GS; both Sophie Germain | Neither is GS; $2\cdot71+1=143=11\cdot13$. 83 is Sophie Germain ($41\to83\to167$). Both **are** GS primes under the current definition | 24.3, 25.3 |
| $71+5040k$, $83+5040k$ give runs of four primes | Only $k=0,2$ are prime | 24.4 |
| $\alpha^{-1}=N_{\mathrm{eff}}\varphi$ "to 0.0003%" | Logged near miss: $(84+\ln2)\varphi=137.036391$, 2.86 ppm off CODATA 2022 (~$2\times10^4\thinspace\sigma$) | 24.5 |
| Faraday bridge $\ln2/4\approx5/(18\varphi)$ | Refuted as a derivation; near-equality Logged | 24.6 |
| Mersenne exponents mod 9, $p=0.00024$ | $\chi^2=4.41$, 5 d.f., $p=0.49$: no signal | 24.9 |
| prime–zeta correlation $r=0.995$ | Refuted as evidence (any two increasing sequences; $n\log n$ gives 0.9994) | 24.10 |
| $\varphi(5040)=\lvert W(F_4)\rvert$ "not a coincidence" | Equal integers; groups not isomorphic | 20.2 |
| $\lambda(720720)=5!$ | $\lambda(720720)=60$ | 9.1.3 |
| Medical / brainwave / healing-frequency claims | Excluded from the corpus | 24.13 |
| Signal decay: `DualPathChecksum` validates integrity and recovers a lost path | Its check $1\le\mathrm{DR}\le9$ could never fail, and erasing path A gave 0; rebuilt with digest checks, tested by fault injection | 42.2 |
| Signal decay: `FreehahnContraction` applies $V_{k+1}=cV_k+\sigma^2$ across depth ("ordered phase") | It computed $c\thinspace\mathrm{Var}(x)+\sigma^2$ from each input; the recurrence is now a separate mode; the ordered-phase claim is withdrawn | 42.3 |
| Signal decay: Lattice degrades ~2× slower because of the contraction | Slower decay holds (1.9× in AUC, matched weights); the cause is the final norm's output scale, matched by LayerNorm with gain 0.5 on its final norm | 42.5 |
| Lattice drift: double-difference advantage for divisor-rich dimensions | 0 of 8 paired CIs exclude zero at 5 seeds; not distinguishable from noise | 42.6 |
| Brocard–Ramanujan "reduced to Type C" (Types A and B excluded by the $10^{15}$ search) | Withdrawn: all three types are Brocard solutions (Theorem 4.1); the search excludes all three below $10^{15}$ and none above | 43.5 |
| Lemma 5.1: Brocard at $n$ is equivalent to "$k=2$ and $V_2=S_n$" | False at $n=4,5$ ($k=1$); the lemma holds with "Brocard and $k=2$" | 43.4 |
| Computation 7.5: the rank of 71 at $n=13$ is 48 | It is 12 (it must divide 72) | 43.6 |
| Open 45.8 fails at all 21 exact-power values $n\le28$ | It fails at 20 of them; at $n=8$ it holds | 47.5 |
| Theorem 46.3: printed constants, e.g. base constant $\ge1.063904$, $H_A\ge2.4122$ | Four bounds were rounded the wrong way in the last digit ($\ge1.063903$, $\ge2.4121$, …); the program's checks always used the interval ends, and no margin changes | 48.6 |

---

## Citation and contact

Citation metadata: [`CITATION.cff`](./CITATION.cff). License: all rights reserved. You may read, cite and fork on GitHub, and download and run the programs unmodified to check the results (non-commercial); any other use needs written permission ([`LICENSE`](./LICENSE)). Corrections and checks are welcome as issues ([`CONTRIBUTING.md`](./CONTRIBUTING.md)); security reports go to [`SECURITY.md`](./SECURITY.md).

David Freehahn · Perception Research Group · New Philadelphia, Ohio · davidfreehahn@gmail.com · open to roles, scholarship and study opportunities, and collaborations ([details](#work-with-me))
