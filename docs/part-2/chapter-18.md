**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 18 of 19** · [← Chapter 17](chapter-17.md) · [Chapter 19 →](chapter-19.md)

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

Certificate: [`scripts/kaprekar_orbits.py`](../../scripts/kaprekar_orbits.py), with Supplement 62 (added 26 December 2026; it lists the recorded figures that do not reproduce and the claims it cannot check). Exact claims are recorded with their ranges, methods and seeds in 61.13; the anchors of 61.1 are asserted before each run.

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
6. Write the certificate for this supplement. (Written 26 December 2026: `scripts/kaprekar_orbits.py`.)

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

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 18 of 19** · [← Chapter 17](chapter-17.md) · [Chapter 19 →](chapter-19.md)
