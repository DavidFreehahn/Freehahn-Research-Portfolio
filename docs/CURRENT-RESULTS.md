# Current results

**Current definitions and results, 2 October 2026.** Perception Research Group · David Freehahn · New Philadelphia, Ohio

This is the baseline: what the framework says now, with the definitions in force. It carries no correction history. The working record behind it (proofs in full, every revision, the registry, the audits) is [RECORD-PART-2-BROCARD-AND-LATTICES.md](RECORD-PART-2-BROCARD-AND-LATTICES.md). References in brackets point there. Canonical residue lists live in code in [`scripts/framework_defs.py`](../scripts/framework_defs.py), which checks itself.

Grades: **Theorem / Proposition / Lemma** (proved), **Identity** (integer equality), **Computation** (exact arithmetic on a stated range), **Prediction** (conditional on a named conjecture), **Logged** (coincidence of integers, no map), **Open**.

---

## 1. The setting: $`7!=5040`$ and $`71`$

**Identity 1.1.** $`71^2=5041=7!+1`$. This is the largest of the three known solutions $`(4,5),(5,11),(7,71)`$ of Brocard's equation $`n!+1=m^2`$. No other solution exists with $`n\le10^{15}`$ (Epstein–Glickman 2020). [9.2]

**Identity 1.2 (the unit group).** $`5040=2^4\cdot3^2\cdot5\cdot7`$, and by CRT $`(\mathbb Z/5040)^\times\cong(\mathbb Z/16)^\times\times(\mathbb Z/9)^\times\times(\mathbb Z/5)^\times\times(\mathbb Z/7)^\times`$, of order $`\varphi(5040)=1152`$ and exponent $`\lambda(5040)=12`$. The order census is:

| order | 1 | 2 | 3 | 4 | 6 | 12 |
|--:|--:|--:|--:|--:|--:|--:|
| units | 1 | 31 | 8 | 96 | 248 | 768 |

$`7!`$ is the last factorial with $`\lambda=12`$. [9.1, 9.1.5]

**Identity 1.3 (71 as an involution).** $`71^2\equiv1\pmod{5040}`$, and $`71`$ is the smallest unit of order $`2`$. Of the $`18`$ ways to write $`5040=x^2-y^2`$, $`(71,1)`$ is the only one with $`x`$ prime and $`y`$ a unit. [9.1.4, 9.4.2]

**Identity 1.4 (sandwich primes).** The primes with $`p\pm1\mid5040`$ are $`\{2,3,5,7,11,13,17,19,29,41,71\}`$. $`71`$ is the largest. [9.4]

**Identity 1.4a (the 720720 ladder).** For $`16\le n\le24`$ exactly, $`\mathop{\mathrm{lcm}}\nolimits (1..n)=6!\cdot\prod_{7\le p\le n}p`$, because $`6!=2^4\cdot3^2\cdot5`$ is the full $`\{2,3,5\}`$-part of $`\mathop{\mathrm{lcm}}\nolimits (1..n)`$ on that range. At $`n=16`$: $`720720=6!\cdot1001=7!\cdot143=24\cdot13\#`$, so $`720720-17\#=7\cdot13\#=210\cdot1001`$. $`\lambda(720720)=60`$. [26.7]

**Identity 1.5 (the order-6 operator).** $`w=1361\equiv(1,2,1,3)\pmod{(16,9,5,7)}`$ has order $`6`$. Its cube $`881`$ acts as $`-1`$ modulo $`9`$ and $`7`$ and as $`1`$ modulo $`16`$ and $`5`$. The fixed points of multiplication by $`w`$ are the $`80`$ multiples of $`63`$. [9.6, 15.3]

**Theorem 1.6 (Pell $`x`$-coordinates of 5040).** In $`x_k+y_k\sqrt{5040}=(71+\sqrt{5040})^k`$, a prime $`x_k`$ can occur only when $`k`$ is a power of $`2`$. Through $`k=256`$ the only prime is $`x_1=71`$. [17.9, 17.10]

**Theorem 1.7 (prime kernels).** The square-free part $`K_n`$ of $`n!`$ is prime only for $`n=2,6,10`$. [17.8]

**Logged 1.8.** $`\varphi(5040)=1152=\lvert W(F_4)\rvert`$ as integers. The groups are not isomorphic: one is abelian of exponent $`12`$, the other is non-abelian with elements of order $`8`$ (orders $`1,2,3,4,6,8,12`$ with counts $`1,139,80,228,464,144,96`$). [20.2]

---

## 2. Brocard's equation as a Pell statement

Write $`n!=S_n^2K_n`$ with $`K_n`$ square-free (OEIS A055204). Let $`\varepsilon_K=u+v\sqrt{K_n}`$ be the fundamental unit of $`\mathbb Z[\sqrt{K_n}]`$ and $`\varepsilon_K^k=U_k+V_k\sqrt{K_n}`$.

**Theorem 2.1.** For $`n\ge2`$, the following are equivalent: $`n!+1=m^2`$; the continued fraction of $`\sqrt{n!}`$ is $`[a_0;\overline{1,2a_0}]`$; the fundamental $`+1`$ solution of $`x^2-n!\,y^2=1`$ has $`y=1`$. [2.1; proofs file]

**Theorem 2.2.** For $`n\ge3`$, Brocard holds at $`n`$ if and only if $`V_k=S_n`$, where $`k`$ is the least index with $`S_n\mid V_k`$. The proof rests on the fact that the $`+1`$ Pell unit of $`\mathbb Z[\sqrt{n!}]`$ is $`\varepsilon_K^k`$ for that $`k`$, which holds for every $`n\ge3`$ (units of an order of conductor $`S_n`$). [4.1, 3.1; 43.2]

**Identity 2.3.** $`71+\sqrt{5040}=(6+\sqrt{35})^2`$: the solution $`(7,71)`$ is the square of the fundamental unit of $`\mathbb Q(\sqrt{35})`$. [3.2]

**Proposition 2.4 (period 2).** For non-square $`D`$ with $`a_0=\lfloor\sqrt D\rfloor`$ and $`\delta=D-a_0^2`$, the continued fraction of $`\sqrt D`$ has period $`2`$ if and only if $`\delta\ge2`$ and $`\delta\mid2a_0`$. [2.0]

**Proposition 2.5 (what is left).** A fourth solution $`(n,m)`$ has $`n>10^{15}`$ and is of Type A ($`k=1`$), B ($`k=2`$) or C ($`3\le k\le n+1`$); all three are Brocard solutions by Theorem 2.2, and none is excluded above $`10^{15}`$. Every type satisfies $`k\le n+1`$ (Bilu–Hanrot–Voutier), $`v\mid S_n`$ with $`v`$ $`(n/2)`$-smooth, $`m\equiv\pm1\pmod{2^{\nu_2(n!)-1}}`$, and: $`k`$ is even iff $`(m+1)/2`$ or $`(m-1)/2`$ is a square. [7.13, 7.18; 43.5, 43.9]

**Proposition 2.7 (when $`p\mid y`$).** For $`p>n`$ prime with $`p\nmid v`$, $`p`$ divides the Pell $`y`$ of $`n!`$ iff the rank $`r`$ of $`p`$ in $`(V_k/v)`$ divides $`k`$, and then $`x\equiv U_r^{k/r}\pmod p`$. At $`n=13`$, $`p=71`$: $`r=12`$, $`k=48`$, so $`x\equiv1\pmod{71}`$. [43.7]

**Open 2.6.** Brocard–Ramanujan for $`n>10^{15}`$ (the search covers $`8\le n\le10^{15}`$): show that no such $`n`$ has $`V_k=S_n`$ with $`1\le k\le n+1`$. [7.3; 43.5]

---

## 3. Geometric Sorting (GS)

Work modulo $`630=2\cdot3^2\cdot5\cdot7`$. Let
```math
T_{210}=\{11,23,41,53,71,83,101,113,131,143,157,173,191,197\}.
```

**Definition 3.1 (GS).**
```math
\mathrm{GS}=\{\,r\in(\mathbb Z/630)^\times:\ r\bmod210\in T_{210},\ \ r\bmod9\in\{1,2,5,8\}\,\}.
```
A prime $`p>7`$ is a **GS prime** if $`p\bmod630\in\mathrm{GS}`$. The **companion set** is $`\mathrm{GS}_-=-\mathrm{GS}`$, the image under the half-turn $`r\mapsto-r`$. The two sets share exactly the pair $`\{53,577\}`$.

**Lemma 3.2 (size and density).** $`\lvert\mathrm{GS}\rvert=40`$ of the $`144`$ unit classes. By Dirichlet, GS primes have density $`40/144=5/18`$ among all primes. The same holds for $`\mathrm{GS}_-`$, because $`r\mapsto-r`$ is an automorphism of the unit group. □

**Identity 3.3.** The GS primes below $`100`$ are $`11,23,41,53,71,83`$. These are the corners of the Euler cells (§4), $`71`$, and the Cunningham chain $`41\to83\to167`$.

**Lemma 3.4 (the Sophie Germain classes).** If $`p>7`$ and $`2p+1`$ are both prime, then $`r=p\bmod630`$ satisfies $`\gcd(2r+1,630)=1`$. Exactly $`45`$ unit classes do. GS contains $`30`$ of them. *Reason:* $`13`$ of the $`14`$ residues of $`T_{210}`$ are $`\equiv2\pmod3`$, the side on which $`2p+1`$ escapes the factor $`3`$; the remaining exclusions are modulo $`5`$ and $`7`$. □

**Prediction 3.5 (Hardy–Littlewood).** Under the Bateman–Horn heuristic the Sophie Germain primes are shared equally among the $`45`$ admissible classes. Then:

- two thirds ($`30/45`$) of all Sophie Germain primes are GS primes;
- a GS prime is $`\dfrac{30/40}{15/104}=\dfrac{26}{5}=5.2`$ times as likely to be Sophie Germain as a prime outside GS;
- for lower twins ($`p+2`$ prime) the same count gives $`26/15\approx1.733`$.

This is conditional: the infinitude of Sophie Germain primes is itself open.

**Computation 3.6.** On primes $`11\le p<10^7`$: density of GS $`0.2778`$; Sophie Germain ratio $`5.24`$; share $`0.669`$; lower-twin ratio $`1.754`$. [25.6]

**Lemma 3.7 (the companion is the second kind).** For every $`r`$, $`2(-r)+1=-(2r-1)`$. So $`-r`$ admits $`(p,2p+1)`$ exactly when $`r`$ admits $`(p,2p-1)`$. Hence $`\mathrm{GS}_-`$ holds $`30`$ of the $`45`$ classes admissible for Cunningham pairs of the second kind $`(p,2p-1)`$, with the same predicted ratio $`26/5`$ and share $`2/3`$. Observed to $`10^7`$: $`5.17`$ and $`0.666`$. □ [25.8]

**Lemma 3.8 (chain lanes).** Let $`\sigma(r)=2r+1`$ act on $`\mathbb Z/210`$. Counting how many terms $`r,\sigma r,\sigma^2r,\dots`$ stay coprime to $`210`$, the $`48`$ units split $`33/7/4/4`$ into depth $`1,2,3,\infty`$. The four classes of infinite depth are
```math
\{89,149,179,209\}\pmod{210}.
```
So every $`p>7`$ with $`p,2p+1,4p+3,8p+7`$ all prime lies in one of these lanes ($`890`$ such $`p`$ below $`10^7`$; Correction 25.9.1). Neither GS nor $`\mathrm{GS}_-`$ contains a lane. *Proof:* $`\sigma`$ fixes $`-1`$ and is conjugate to doubling via $`r\mapsto r+1`$; the orbits modulo $`3,5,7`$ reach $`0`$ within three steps except from $`-1\bmod 3`$, $`-1\bmod5`$ and $`\{2,4,5,6\}\bmod7`$. □ [25.9]

**Scope 3.9.**

1. The enrichment in 3.5–3.6 is a local effect modulo $`3,5,7`$, and its size is fixed by the class count. It shows that GS is the Sophie-Germain-compatible part of the residue circle. It is not independent evidence of further structure.
2. GS was fixed once that class structure was understood. Among all $`144`$ unit multiples of $`\mathrm{GS}_-`$, the best captures $`33`$ admissible classes; $`-\mathrm{GS}_-=\mathrm{GS}`$ captures $`30`$. The half-turn is the natural choice, not the optimum.
3. Long Cunningham chains live in the lanes of 3.8, outside GS. GS is the home of Sophie Germain pairs, not of chains.

Certificates: [`scripts/gs_rotation.py`](../scripts/gs_rotation.py), [`scripts/framework_defs.py`](../scripts/framework_defs.py).

---

## 4. Cells

**Identity 4.1 (Euler cells).** The offsets $`0,12,30,42`$ give the all-prime quadruples $`(11,23,41,53)`$, $`(17,29,47,59)`$, $`(29,41,59,71)`$, $`(41,53,71,83)`$, with hub $`41`$. Heegner discriminants of class number $`1`$ appear as $`11\mapsto-43`$, $`17\mapsto-67`$, $`41\mapsto-163`$. [9.5]

**Theorem 4.1a (Rabinowitsch, with Heegner–Stark).** For $`A\ge2`$, $`n^2+n+A`$ is prime for all $`0\le n\le A-2`$ if and only if $`1-4A`$ is a fundamental discriminant of class number $`1`$; the only such $`A`$ are $`2,3,5,11,17,41`$. Checked exactly for every $`A<5000`$; "fundamental" is necessary ($`A=7`$, discriminant $`-27`$). So the cell anchors $`11,17,41`$ are exactly the Euler lucky numbers above $`5`$. *Cited, with Computation.* [26.4, 26.5]

**Lemma 4.2 (the 31-cell is unique).** If $`p,p+16,p+40,p+56`$ are all prime then $`p=3`$. Modulo $`3`$ the offsets are $`1,1,2`$, so one of the four is divisible by $`3`$ unless $`p=3`$. The cell $`\{3,19,43,59\}`$ is the only one of its shape. [24.8]

**Identity 4.3.** $`T(12,6)=12^2+12\cdot6+6^2=252`$, and the icosahedral Goldberg polyhedron $`\mathrm{GP}(12,6)`$ has $`V=20T=5040`$ vertices. [9.21]

---

## 5. Codes and lattices

**Identity 5.1 (Mersenne and Golay).** $`M_{11}=2047=23\cdot89`$. Of the $`186`$ irreducible binary polynomials of degree $`11`$, exactly two have order $`23`$, and they are the two generator polynomials of the cyclic Golay code $`[23,12,7]`$. [24.A1]

**Theorem 5.2.** Every self-dual doubly-even binary $`[24,12]`$ code has $`A_8=759-4A_4\ge495`$. The Golay code is the case $`A_4=0`$, $`A_8=759`$. A certified standard generator, mapped explicitly onto the cyclic and MOG constructions, is in [`scripts/golay_standard.py`](../scripts/golay_standard.py). [22.0, 22.1]

**Identity 5.3.** The Leech lattice has $`196560=39\cdot7!`$ minimal vectors. [9.10]

**Theorem 5.4.** In the octonionic Leech lattice $`\Lambda_{\mathbb O}`$, the linear maps fixing the three lattices $`L`$, $`Ls`$, $`L\bar s`$ form $`H\cong2{\cdot}A_8`$, of order $`40320=8!`$, acting diagonally. With signs and slot permutations they give a frame-preserving group of order $`967680`$. Certificate: [`scripts/octoleech_symmetry.py`](../scripts/octoleech_symmetry.py). [23.1, 23.2]

**Proposition 5.4a (one bar decides Leech or $`E_8^3`$).** With the same bar on both conditions ($`x+y,\,y+z,\,z+x\in Ls`$ and $`x+y+z\in Ls`$), subtraction gives $`x,y,z\in Ls`$ separately, so the lattice is $`Ls\times Ls\times Ls\cong E_8\oplus E_8\oplus E_8`$, with $`720`$ roots and theta series $`E_4^3`$. With opposite bars the slots stay coupled and the lattice is the Leech lattice, with no roots and theta series $`E_4^3-720\Delta`$. Certificate: [`scripts/octoleech_bars.py`](../scripts/octoleech_bars.py). [26.8, 26.9]

**Proposition 5.4b (the bars are the two primes above 2; codes give lattices).** $`s^2+s+2=0`$, so $`x\cdot\alpha:=xs`$ makes $`L`$ a free module of rank $`4`$ over $`\mathbb Z[\alpha]`$, $`\alpha=\tfrac12(-1+\sqrt{-7})`$ (class number $`1`$). In that ring $`2=s\bar s`$, and $`L/Ls\cong L/L\bar s\cong\mathbb F_2^4`$ with $`Ls\cap L\bar s=2L`$. For a binary code $`C`$ of length $`n`$, let $`\Lambda(C)\subseteq L^n`$ be cut out by $`C`$ modulo $`s`$ and $`C^\perp`$ modulo $`\bar s`$; this is $`L\otimes_{\mathbb Z[\alpha]}M(C)`$. Wilson's lattice is $`\Lambda(\text{repetition})`$, and the same-bar lattice of 5.4a is $`\Lambda(0)`$. At length $`3`$ all $`16`$ codes give even unimodular lattices: the repetition and even-weight codes (the two that do not split over the coordinates) give Leech, and the other $`14`$ give $`E_8^3`$. The isometries of $`E_8`$ commuting with $`s`$ form $`2{\cdot}A_7`$ (5040 elements), so Wilson's lattice is Hermitian Leech structure no. 8 of Hentschel–Nebe. The constructions are classical (Quebbemann 1984; Tits 1980; Lepowsky–Meurman 1982; Nebe 2010, Remark 2.7). New here, as a Remark: Wilson's $`s`$ is that structure, with the certified table. The tie $`s^2+s+2=0\leftrightarrow`$ Rabinowitsch $`A=2`$ (4.1a) is Logged. Certificate: [`scripts/octoleech_tensor.py`](../scripts/octoleech_tensor.py). At every length, $`\Lambda(C)`$ is even unimodular, $`\Lambda(C)\cong\Lambda(C^\perp)`$, and it has roots exactly when $`C`$ or $`C^\perp`$ has a word of weight 1 or $`C\cap C^\perp`$ has a word of weight 2; at length 4 this leaves 8 of the 67 codes, giving extremal lattices of rank 32 (Certificate: [`scripts/lab_certify.py`](../scripts/lab_certify.py)). [27.1–27.8, 39.9–39.10]

**Computation 5.4c (two of the nine Hermitian Leech lattices).** Right and left multiplication by $`s`$, slot by slot, are Hermitian $`\mathbb Z[\alpha]`$-structures on $`\Lambda_{\mathbb O}`$. Tensored with the Barnes lattice they give $`72`$-dimensional even unimodular lattices with exactly $`1008000`$ and $`612864`$ vectors of norm $`6`$. These are Nebe's Table 1 entries for Hentschel's structures no. 8 ($`\mathrm{PSL}_2(7)\times2.A_7`$) and no. 7, so Wilson's $`s`$ realises both. Certificate: [`scripts/nebe72_counts.py`](../scripts/nebe72_counts.py). Structure no. 1 is reached in 5.4d. The two structures commute: they agree on a Barnes sublattice of $`\Lambda_{\mathbb O}`$ (rank 6, 42 minimal vectors) and are Galois conjugates on its rank-18 complement, so no. 7 is no. 8 twisted there; and $`sL\subseteq L`$ has a hand proof (Certificate: [`scripts/left_right_split.py`](../scripts/left_right_split.py)). The automorphism group of structure no. 8, $`\mathrm{PSL}_2(7)\times2{\cdot}A_7`$, is built from $`s`$ alone inside $`\mathrm{Co}_0`$; its 54 frame shapes are all $`\mathrm{Co}_0`$ classes, and the 39 fixed-point-free ones correspond under moonshine to 39 Monster classes (Certificate: [`scripts/s_to_monster.py`](../scripts/s_to_monster.py)). An explicit involution of $`\Lambda_{\mathbb O}`$ swapping $`s`$ and $`\bar s`$ completes this to $`(\mathrm{PSL}_2(7)\times2{\cdot}A_7){:}2`$, the shape of a maximal subgroup of $`\mathrm{Co}_1`$, reaching 46 Monster classes (Certificate: [`scripts/s_twist.py`](../scripts/s_twist.py)). Exact centralizer counts ($`C_{\mathrm{Co}_1}=7\times A_7`$ and $`7\times L_2(7)`$ for the two classes of order 7) then prove that its image is that maximal subgroup, $`(A_7\times L_2(7)){:}2`$, up to conjugacy (Certificate: [`scripts/co1_maximal.py`](../scripts/co1_maximal.py)). [28.1–28.5, 35.6, 36.1–36.7, 37.1–37.5, 38.1–38.4, 39.1–39.3]

**Theorem 5.4d (Nebe's extremal lattice from Wilson's rule).** Let $`W(M)=\{(a,b,c)\in M^3: a+b,b+c,c+a\in Ms;\ a+b+c\in M\bar s\}`$. Then $`W(L)`$ is the Leech lattice (Wilson). There is a Leech lattice $`\Lambda'`$ of octonion triples, stable under $`x\mapsto xs`$, with $`\Lambda'=\{x\in\Lambda_{\mathbb O}:\langle x,y_1\rangle,\langle x,y_2\rangle\in\mathbb Z\}+\mathbb Zy_1+\mathbb Zy_2`$ for two explicit triples $`y_i\in(\tfrac18\mathbb Z)^{24}`$. For it, $`W(\Lambda')`$ is even unimodular of rank 72 with no vectors of norm 6, hence extremal (minimum 8), and is Nebe's $`\Gamma`$. The type of structure no. 1 forbids slot-wise or 7-symmetric operators (unique involution, no order 7). Certificate: [`scripts/nebe72_extremal.py`](../scripts/nebe72_extremal.py). $`\Lambda'`$ also has an involution $`\sigma'`$ with $`\sigma'R_s=R_{\bar s}\sigma'`$, normalizing Nebe's $`\mathrm{SL}_2(25)`$ (order 15600, generated explicitly); its frame shapes add Monster classes 10B, 13B, 26B (Certificate: [`scripts/co1_maximal.py`](../scripts/co1_maximal.py)). In coordinates both twists are complex conjugation. $`\Lambda'\cong D_{12}^+\otimes\mathbb Z[\alpha]+\tfrac1{\sqrt{-7}}E_{C_1}`$ and $`\Lambda_{\mathbb O}\cong D_{12}^-\otimes\mathbb Z[\alpha]+\tfrac1{\sqrt{-7}}E_{C_8}`$, for explicit self-dual $`[12,6,6]`$ codes over $`\mathbb F_7`$; $`C_1`$ has binary icosahedral symmetry, and a Paley code gives structure no. 9 (Certificate: [`scripts/twist_codes.py`](../scripts/twist_codes.py)). Running through all 64 self-dual $`[12,6]`$ codes over $`\mathbb F_7`$ (complete by the mass formula) gives exactly eight twisted Hermitian Leech lattices. Every Galois-invariant structure has an involutive twist, and no. 7 has two (Certificate: [`scripts/twisted_structures.py`](../scripts/twisted_structures.py)). [29.1–29.5, 39.4–39.5, 40.1–40.4, 41.1–41.4]

**Computation 5.4e (the two Leech lattices side by side).** With $`M=\Lambda_{\mathbb O}\cap\Lambda'`$: both quotients are $`(\mathbb Z/4)^2`$; $`x\mapsto xs`$ is $`-2`$ on $`\Lambda_{\mathbb O}/M`$ and $`1`$ on $`\Lambda'/M`$, so $`\Lambda_{\mathbb O}s^2\subseteq M`$ and $`\Lambda'\bar s^{\,2}\subseteq M`$. The lattices share $`12240`$ minimal vectors; the other minimal vectors of $`\Lambda_{\mathbb O}`$ lie $`12288`$ in each nonzero class of $`(\mathbb Z/4)^2`$. The $`336`$ slot and index symmetries of $`\Lambda_{\mathbb O}`$ carry $`\Lambda'`$ to $`168`$ distinct Leech lattices, each giving $`\Gamma`$. Also $`L\cdot L\subseteq L`$, and for roots $`ab\in L\bar s\iff b\in D_8`$. Certificate: [`scripts/lab_observations.py`](../scripts/lab_observations.py). [30.1–30.6]

**Computation 5.5 (the octavian ring).** With Wilson's rule $`i_ti_{t+1}=i_{t+3}`$ and $`L`$ the $`E_8`$ lattice in octonion coordinates, the twisted lattice $`A=\tfrac12(1+i_0)L`$ is a ring: $`240`$ units, all $`57600`$ products of units are units. Unit orders $`1,2,3,4,6`$ with counts $`1,1,56,126,56`$. [19.4]

**Computation 5.6 (the order-6 operator).** For each order-6 unit $`h`$, $`R_h`$ has characteristic polynomial $`\Phi_6^4`$, is $`\zeta_6`$-regular, lies in $`W(E_8)`$, and splits the $`240`$ roots into forty 6-cycles. Right multiplication by $`q_H=\tfrac12(1+i+j+k)`$ lies in $`W(F_4)`$ and splits the $`48`$ $`F_4`$ roots into eight 6-cycles. [19.7, 20.3]

**Computation 5.7 (order 12).** One-sided products $`(xa)b`$ have orders $`1,2,3,4,6`$ only. Two-sided multiplication $`x\mapsto axb`$ reaches order $`12`$ on $`34272`$ of $`57600`$ pairs, in five characteristic-polynomial classes, the largest $`\Phi_4^2\Phi_{12}`$ ($`16128`$ pairs). [19.5, 19.6]

**Computation 5.8 (the 1344 dictionaries).** Exactly $`1344=8\cdot168`$ signed permutations carry the Cayley–Dickson octonion table onto Wilson's. All preserve $`L`$; $`192`$ preserve $`A`$; together they carry $`A`$ onto the $`7`$ maximal integral octonion orders. [20.4]

**Computation 5.9 (the MOG and Leech).** The hexacode and the MOG rule give the Golay code with enumerator $`1+759x^8+2576x^{12}+759x^{16}+x^{24}`$. From it, the Leech minimal vectors: $`97152`$ of shape $`(\pm2^8,0^{16})`$, $`98304`$ of shape $`(\mp3,\pm1^{23})`$, $`1104`$ of shape $`(\pm4^2,0^{22})`$. $`E_4^3-720\Delta=1+196560q^2+\cdots`$, and $`j=q^{-1}+744+196884q+\cdots`$. [19.8, 19.10, 19.11]

**Computation 5.11 ($`\log_2 3`$, exactly).** $`\log_2 3=[1;1,1,2,2,3,1,5,2,\dots]`$, computed by exact comparison of integer powers. Its convergent denominators are $`1,1,2,5,12,41,53,306,665`$ (the equal temperaments $`12,41,53`$). Because the partial quotient after $`41`$ is $`1`$, the recurrence gives $`53=41+12`$, the $`12`$-offset of the 41-cell. The denominator $`306`$ is shared with $`\log_7 2`$ ($`7^{108}<2^{306}<7^{109}`$); such shared denominators occur at about the expected rate ($`1`$ observed, $`1.45`$ expected over $`208`$ prime ratios). *Computation and Identity; the link to framework integers is Logged.* [26.1–26.3]

**Pointer 5.10 (certified).** The extended quadratic-residue codes for $`p\equiv7\pmod8`$ are doubly even, self-dual and extremal at lengths $`8,24,32,48`$. At $`p=71`$ the code is $`[72,36,12]`$ with exactly $`2982`$ words of weight $`12`$, short of the bound $`16`$. A $`[72,36,16]`$ code would have $`A_{16}=249849`$ (Gleason). Whether one exists is open (Sloane 1973); its automorphism group must be $`1,C_2,C_3,C_5`$ or $`C_2\times C_2`$ (Borello 2014; Yorgov–Yorgov 2014), so no construction with the framework's large symmetry groups can produce it. The extremal lattice of rank 72 exists (Nebe 2010; octonionic construction 5.4d); Construction A cannot link the two. Certificate: [`scripts/code72.py`](../scripts/code72.py). [31.1–31.5]

---

## 6. Singular moduli

**Theorem 6.1 (Gross–Zagier, used as a predictor).** For coprime fundamental discriminants $`d_1,d_2<0`$, the prime factorization of $`J(d_1,d_2)^2`$ is determined in advance. A prime $`p`$ can occur only if $`p\le d_1d_2/4`$ and $`p`$ is non-split. [`scripts/gross_zagier.py`](../scripts/gross_zagier.py) agrees with direct evaluation in $`102`$ of $`102`$ cases. [24.A3]

**Computation 6.2.** $`1361`$ first appears at $`(-24,-227)`$ and $`4159`$ at $`(-127,-131)`$, each with exponent $`2`$. Over the $`35`$ class-number-$`1`$ pairs, the cell primes appear $`1.30`$ times on average against $`4.56`$ for other primes up to $`83`$: appearances of framework numbers in singular moduli are explained by 6.1, and the cells are not enriched there. [24.A4, 24.A5]

---

## 7. Open

1. Brocard–Ramanujan for $`n>10^{15}`$, all three types. [7.3; 43.5]
2. The infinitude of Sophie Germain primes, on which 3.5 and 3.7 are conditional (classical).
3. A map from $`\lambda(5040)=12`$ to the cell offset $`12`$; a map from Leech rank $`24`$ to the conductor $`k`$. Both Logged, not claimed.
4. Existence of a $`[72,36,16]`$ code (literature; automorphism group at most order 5, 31.4). For an automorphism of order 5 the fixed code is $`e_8\oplus e_8`$, the cheap design congruences all hold, and a direct search faces at least $`2.9\times10^{14}`$ classes; the non-search routes are listed in Open 32.6 ([`scripts/code72_order5.py`](../scripts/code72_order5.py)).
5. A more symmetric $`\Lambda'`$ for Theorem 5.4d, showing $`\mathrm{SL}_2(25)`$; it must come from outside the 336 slot and index symmetries, which move $`\Lambda'`$ to 168 copies (Open 29.5, refined in 30).

---

## 8. The foundations theorems (Part 1)

Part 1 (11 September 2026) graded $`20`$ of its $`159`$ registry entries as Theorems and $`2`$ as Lemmas, alongside $`81`$ Computational Results. All $`159`$ are indexed with their status in Part 2 §R. The ones already restated above are $`\varphi(5040)=1152`$ (1.2, 1.8), the CRT decomposition (1.2), $`q_H`$ of order $`6`$ (5.6), the Heegner–Euler cells (4.1), the octavian order obstruction (5.5), $`R_h`$ and $`\zeta_6`$-regularity (5.6), the octonionic Leech lattice (5.4), the Brocard relation (1.1) and the GS digital-root collapse (3.2). The rest, restated and checked by [`scripts/master11_checks.py`](../scripts/master11_checks.py):

**Theorem 8.1 (R3, core-cell corner).** $`2\cdot41+1=83=41+42`$: the Sophie Germain step from $`41`$ lands on the far corner of the $`41`$-cell.

**Theorem 8.2 (R5, cell family).** The equation $`2p+1=p+k`$ with $`k\in\{12,30,42\}`$, the three offsets of the Euler cell, has the solutions $`p=11,29,41`$. Each is prime and Sophie Germain ($`23,59,83`$).

**Theorem 8.3 (R8, mod-5 obstruction).** Under $`r\mapsto2r+1`$ the residues mod $`5`$ run $`1\to3\to2\to0`$, with $`4`$ fixed. So a Cunningham chain of the first kind starting at a prime $`p>5`$ with $`p\not\equiv4\pmod5`$ has at most $`3`$ terms. The bound is attained ($`41\to83\to167`$). Checked on all $`p<2\cdot10^5`$.

**Theorem 8.4 (R9, the fixed point).** For an odd prime $`p`$, the map $`r\mapsto2r+1`$ on $`\mathbb Z/p`$ has exactly one fixed point, $`r\equiv-1`$. It is conjugate to $`r\mapsto2r`$ by $`r\mapsto r+1`$.

**Theorem 8.5 (R14, R15, twin-admissible counts).** Let $`A(N)`$ count residues $`x`$ mod $`N`$ with $`x`$ and $`x+2`$ both coprime to $`N`$. Then $`A(mn)=A(m)A(n)`$ for coprime $`m,n`$ (CRT), and $`A(5040)=A(16)A(9)A(5)A(7)=8\cdot3\cdot3\cdot5=360`$.

**Theorem 8.6 (R67, period spectrum).** For a prime $`p`$, the set of multiplicative orders $`\{\mathop{\mathrm{ord}}\nolimits _p(b)\}`$ is exactly the set of divisors of $`p-1`$, since $`(\mathbb Z/p)^\times`$ is cyclic.

**Theorem 8.7 (R90, twin splitting law).** For twin primes $`(p,p+2)`$ with $`p>3`$: $`p\equiv2\pmod3`$ is inert and $`p+2\equiv1\pmod3`$ splits in $`\mathbb Z[\omega]`$; in $`\mathbb Z[i]`$ exactly one of the two splits, because exactly one is $`\equiv1\pmod4`$.

**Theorem 8.8 (R107, the 71-walk).** On any $`w\times h`$ torus with $`wh=5040`$, $`71`$ steps of residue stride $`71`$ move by $`71^2\equiv1\pmod{5040}`$.

**Theorem 8.9 (R75, multiplication by 71 is the transpose).** Write each residue mod $`5040`$ as $`r=a+71b`$ with $`0\le a,b\le70`$ (the $`71\times71`$ Brocard grid; $`0`$ and $`5040`$ are its two folded corners). Then $`71\,r\equiv b+71a\pmod{5040}`$, so multiplication by $`71`$ is the transpose $`(a,b)\mapsto(b,a)`$; $`-1`$ is the half-turn $`(a,b)\mapsto(70-a,70-b)`$, and $`-71`$ is the anti-transpose. $`\{1,71,-1,-71\}`$ is a Klein four-group. $`71`$ fixes exactly the multiples of $`72`$ (the diagonal), $`-71`$ exactly the multiples of $`70`$, and none of the three fixes a unit. The mechanism is general (multiplication by $`m`$ on $`\mathbb Z/(m^2-1)`$ swaps base-$`m`$ digits); that $`5040=71^2-1`$ is the Brocard relation. [Part 1 §37]

**Lemma 8.10 (R92, the fiber involution).** Let $`N=63M`$ with $`\gcd(M,63)=1`$, $`M>2`$, and $`w\equiv(g_9,g_7,1)\pmod{(9,7,M)}`$ with $`g_9,g_7`$ generators of the two order-6 factors. Among the involutions $`t\equiv(1,1,x)`$, exactly one has $`-1\in\langle w,t\rangle`$, namely $`t\equiv(1,1,-1)`$. At $`M=80`$ this is $`t_0=4159`$, and $`\langle w,t_0\rangle`$ is the order-12 group $`\{1,479,881,1361,1759,2399,2641,3281,3679,4159,4561,5039\}`$. The criterion "the stabilizer contains $`-1`$" is a hypothesis; the uniqueness given it is proved. [Part 1 §40]

**Status 8.11 (R13, the central dichotomy).** Part 1 states that "under the action of $`W(F_4)`$ on the reduced residue system" the 96 cells and the 96 edges are inequivalent $`W(F_4)`$-sets. There is no such action: $`W(F_4)`$ and $`(\mathbb Z/5040)^\times`$ are not isomorphic (Part 2 §20.2), and the 5 September status already lists the strong form as Refuted. What survives is a comparison of two separate actions: $`(\mathbb Z/5040)^\times`$ acts on itself with trivial stabilizers, and $`W(F_4)`$ acts on the $`96`$ edges of the 24-cell with stabilizers of order $`1152/96=12`$. Graded as an observation, not a theorem.

The full statements and proofs of all 159 Part 1 entries are in [RECORD-PART-1-FOUNDATIONS.md](RECORD-PART-1-FOUNDATIONS.md) (rendered from [the TeX source](RECORD-PART-1-FOUNDATIONS.tex)).

---

## 9. Reproducing this document

Every statement above that is not cited from the literature is regenerated by a standard-library program in [`../scripts/`](../scripts/):

```bash
python3 scripts/framework_defs.py        # definitions of §3-§4 check themselves
python3 scripts/ring5040.py              # §1
python3 scripts/brocard_pell.py          # §2
python3 scripts/gs_rotation.py --full    # §3
python3 scripts/golay_standard.py        # §5.2
python3 scripts/octoleech_symmetry.py --order   # §5.4
python3 scripts/gross_zagier.py -24 -227 # §6
python3 scripts/archive_checks.py        # Lemma 4.2 and the archive numbers
python3 scripts/master11_checks.py       # §8
python3 scripts/supp26_checks.py         # 1.4a, 4.1a, 5.11
python3 scripts/octoleech_bars.py        # 5.4a
python3 scripts/octoleech_tensor.py      # 5.4b
python3 scripts/nebe72_counts.py         # 5.4c
python3 scripts/nebe72_extremal.py       # 5.4d
python3 scripts/lab_observations.py      # 5.4e
python3 scripts/code72.py                # 5.10
python3 scripts/code72_order5.py         # open item 4
```
