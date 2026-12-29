**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 19 of 20** · [← Chapter 18](chapter-18.md) · [Chapter 20 →](chapter-20.md)

---

## 62. Supplement, 9 December 2026: the base-free Kaprekar map — parity, descent and the largest prime factor

This supplement continues Supplement 61 with the work of 9 December 2026 on the map of Definition 60.1 under capped primorial weights, with binary weights for comparison. It proves a parity rule and what it implies for cycles, reduces Open 61.12(1) to the growth set, treats the family $`4P`$, counts the odd cofactors that allow growth, extends the census to $`2^{25}`$, and measures orbits at 25 digits: how much a step shrinks, why growth rarely follows growth, and how the collapse time under binary weights grows. The runs at 25 digits used the Kaprekar Orbit Explorer, an in-browser program whose engine agrees with `kaprekar_collapse.py` on 2,932 values up to $`10^{24}`$.

In short:
- **Parity and cycles** (62.1). $`f(n)\equiv a_k-a_1\pmod 2`$; nonzero cycles alternate parity and have even length; the least member of a nonzero cycle is a growth point; $`f(4P)=5(P-2)`$, and the orbit is below $`4P`$ at the next step when $`\Omega(P-2)\le3`$.
- **Odd growth points** (62.2). At most 23 prime factors; the odd cofactors below the outer gap number 1, 3, 19, 133, 1,111, … for $`k=4,5,6,7,8,\dots`$ and none for $`k\ge22`$.
- **Orbits at large heights** (62.3). Every start below $`2^{25}`$ ends in 0, $`Z(80)`$ or $`Z(1900)`$. At 25 digits the survival rate is 3.200% for the family $`4P`$ and 2.90% for random starts. A step behaves as $`f(n)=D_1P(n)+R(m)`$: the largest prime factor plus a fading weight term. Growth rarely follows growth because of parity, but a two-step contraction at growth points is refuted.
- **Binary weights at large $`n`$** (62.4). The mean number of steps to 0 grows like $`\ln\ln n`$ up to $`10^{24}`$; halving takes at most 3 steps in every sampled start.

Certificate: [`scripts/kaprekar_orbits.py`](../../scripts/kaprekar_orbits.py), with Supplement 61 (added 26 December 2026; `RUNS=1` replays the runs at 25 digits). Ranges, methods and seeds are in 62.6.

### 62.1 Parity, cycles and the family $`4P`$

**Proposition 62.1.1 (parity rule).** Let the weights be integers with $`W_0`$ odd and $`W_i`$ even for $`i\ge1`$; capped primorial and binary weights qualify. Then for every $`n\ge2`$, with $`a_1,a_k`$ as in Definition 60.1,
```math
f(n)\equiv a_k-a_1 \pmod 2 .
```
Hence: if $`n`$ is odd, $`f(n)`$ is even; if $`n`$ is even and not a power of 2, $`f(n)`$ is odd; $`f(2^e)=0`$ for $`e\ge2`$, and $`f(2)=1`$.

*Proof.* The outer gap $`D_1=W_{k-1}-W_0`$ is even minus odd, hence odd, since $`k-1\ge1`$. For $`j\ge2`$, both indices of $`D_j=W_{k-j}-W_{j-1}`$ are at least 1, so $`D_j`$ is even. Taking the sum modulo 2 and dropping the absolute value, which does not change parity, gives $`f(n)\equiv a_k-a_1`$. If $`n`$ is odd, every $`a_i`$ is odd (for a prime, $`a_1=1`$), so $`a_k-a_1`$ is even. If $`n`$ is even and not a power of 2, $`a_1=2`$ and $`a_k`$ is odd. If $`n=2^e`$ with $`e\ge2`$, every $`a_i=2`$ and every term vanishes; $`f(2)=2-1=1`$. □

Computation (exact): no failure for $`3\le n\le10^6`$, for 20,000 random $`n\in[10^{12},10^{18})`$ (seed 20261209), and on all 491,134 consecutive pairs of values in the 24,000 rebuilt orbits of Computation 62.3.2.

**Corollary 62.1.2 (cycles alternate parity).** Under the weights of Proposition 62.1.1, no cycle other than $`\{0\}`$ contains a power of 2, its members alternate between odd and even, and its length is even.

*Proof.* A power $`2^e`$ with $`e\ge2`$ maps to 0, and $`2\mapsto1\mapsto0`$, so a cycle containing a power of 2 contains 0 and is $`\{0\}`$. For the other members, Proposition 62.1.1 sends odd to even and even to odd. A closed sequence that alternates has even length. □

$`Z(80)`$ has length 2 and $`Z(1900)`$ length 6.

**Lemma 62.1.3 (least member of a cycle).** Let $`Z`$ be a cycle other than $`\{0\}`$, with least member $`v`$. Then $`v\in G`$, and every iterate of $`f`$ at $`v`$ is at least $`v`$. Consequently, if for some bound $`B`$ every $`v\in G`$ with $`v\ge B`$ has an iterate below $`v`$, then every cycle other than $`\{0\}`$ has its least member below $`B`$.

*Proof.* $`f(v)`$ lies in $`Z`$, so $`f(v)\ge v`$ and $`v\in G`$. Every iterate of $`v`$ lies in $`Z`$, so none is below $`v`$. The last statement is the contrapositive. □

It sharpens Lemma 61.2.10. With Computation 62.3.1, Open 61.12(1) follows if every $`v\in G`$ with $`v\ge2^{25}`$ has an iterate below $`v`$.

**Proposition 62.1.4 (the family $`4P`$).** Let $`P\ge11`$ be prime. Then $`f(4P)=5(P-2)>4P`$. Moreover:

1. If $`\Omega(P-2)\le3`$, then $`f(f(4P))<4P`$.
2. If $`P-2=27q`$ with $`q\ge7`$ prime, or $`P-2=45q`$ with $`q\ge23`$ prime, then $`f(f(4P))=209q-571>4P`$.

*Proof.* For $`4P`$ the factors are $`(2,2,P)`$ and $`D^{(3)}_1=W_2-W_0=5`$, so $`f(4P)=5(P-2)`$, which exceeds $`4P`$ for $`P\ge11`$. Write $`N=5(P-2)`$; $`P-2`$ is odd and at least 9, so every prime factor of $`N`$ is at least 3. All terms of Definition 60.1 are non-negative (proof of Theorem 61.2.1).

- $`\Omega(P-2)=1`$: $`P-2=q`$ is a prime at least 11, and $`f(N)=(q-5)\,D^{(2)}_1=q-5<4P`$.
- $`\Omega(P-2)=2`$: $`N`$ has three prime factors, the least at least 3 and the largest at most $`\max\bigl(5,(P-2)/3\bigr)`$. By the outer-gap rule (Proposition 61.5.1), $`f(N)=5(a_3-a_1)\le5\max\bigl(2,(P-2)/3-3\bigr)<4P`$.
- $`\Omega(P-2)=3`$: $`N`$ has four prime factors and $`D^{(4)}=(29,4)`$, so $`f(N)=29(a_4-a_1)+4(a_3-a_2)\le33a_4-99`$, since $`a_1,a_2\ge3`$ and $`a_3\le a_4`$. Here $`P-2\ge27`$, so $`4P\ge116`$. If $`a_4\le5`$, then $`f(N)\le66`$. Otherwise $`a_4`$ is the largest factor of $`P-2`$, so $`a_4\le(P-2)/9`$ and $`f(N)\le\tfrac{33}{9}(P-2)-99<4P`$.
- $`P-2=27q`$: $`N=3^3\cdot5\cdot q`$ with factors $`(3,3,3,5,q)`$ and $`D^{(5)}=(209,28)`$, so $`f(N)=209(q-3)+28(5-3)=209q-571`$, which exceeds $`4P=108q+8`$ for $`q\ge6`$. $`P-2=45q`$: the factors are $`(3,3,5,5,q)`$ and the same computation gives $`209q-571`$, which exceeds $`4P=180q+8`$ for $`q\ge20`$. □

Example: $`P=270{,}191=27\cdot10{,}007+2`$ gives $`f(4P)=1{,}350{,}945`$ and $`f(f(4P))=2{,}090{,}892=209\cdot10{,}007-571`$. Computation 62.3.2 tests the proposition at 25 digits.

### 62.2 Odd elements of the growth set

**Corollary 62.2.1 (odd elements of the growth set).** Under capped primorial weights, let $`n\in G`$ be odd with $`\Omega(n)=k`$. Then $`k\ge2`$, the cofactor $`m`$ is odd, $`3^{k-1}\le m<C_k`$, and $`k\le23`$.

*Proof.* Primes are not in $`G`$ (proof of Theorem 61.2.8), so $`k\ge2`$. The cofactor of an odd number is odd, with $`k-1`$ odd prime factors, so $`m\ge3^{k-1}`$. Lemma 61.2.3 gives $`m<C_k\le C^\ast`$. Since $`3^{22}=31{,}381{,}059{,}609<C^\ast<3^{23}=94{,}143{,}178{,}827`$, $`k-1\le22`$. □


**Computation 62.2.2 (odd cofactors below the outer gap).** Exact. By Corollary 61.2.2, an odd $`mP`$ with $`m<D_1`$ is in $`G`$ for every admissible prime $`P\ge-R(m)/(D_1-m)`$. The number of odd integers with $`k-1`$ prime factors below $`D_1`$ is:

*Table 62.1. Odd cofactors below the outer gap.*

| $`k`$ | $`D_1`$ | Odd cofactors $`m<D_1`$ | $`k`$ | $`D_1`$ | Odd cofactors $`m<D_1`$ |
|---|---|---|---|---|---|
| 2, 3 | 1, 5 | 0 | 12 | 6,469,693,229 | 387,230 |
| 4 | 29 | 1 (27) | 13 | 6,469,693,229 | 112,343 |
| 5 | 209 | 3 (81, 135, 189) | 14 | 6,469,693,229 | 32,012 |
| 6 | 2,309 | 19 | 15 | 6,469,693,229 | 9,004 |
| 7 | 30,029 | 133 | 16 | 6,469,693,229 | 2,464 |
| 8 | 510,509 | 1,111 | 17 | 6,469,693,229 | 661 |
| 9 | 9,699,689 | 9,815 | 18 | 6,469,693,229 | 171 |
| 10 | 223,092,869 | 102,150 | 19 | 6,469,693,229 | 41 |
| 11 | 6,469,693,229 | 1,315,425 | 20 | 6,469,693,229 | 9 |
| | | | 21 | 6,469,693,229 | 2 |

For $`k\ge22`$ there are none, since $`3^{21}>D_1`$. The odd cofactors need not be multiples of 27: for $`k=6`$ they include $`1{,}125=3^2\cdot5^3`$ and $`1{,}875=3\cdot5^4`$, for $`k=7`$ also $`15{,}625=5^6`$. The odd elements of $`G`$ with $`m>D_1`$ lie in the finite sets $`E_k`$ (Theorem 61.2.6).

### 62.3 Orbits at large heights

**Computation 62.3.1 (descent below $`2^{25}`$).** Exact. Range $`2^{24}\le n<2^{25}`$, 16,777,216 starts. Every start has an iterate below itself. The first such iterate is the first step for 13,847,677 starts (82.54%) and comes within 9 steps for 99.961%. The most steps needed is 23, at $`n=22{,}876{,}224`$; next are 21 at 19,481,067 and 20 at 25,726,224. The largest ratio of orbit peak to start is about $`4.77\times10^{16}`$, at $`n=20{,}275{,}029`$. The largest value reached is $`967{,}145{,}114{,}607{,}083{,}321{,}472{,}451\approx9.7\times10^{23}`$, below $`3.3\times10^{24}`$, where the primality test of the program is exact. With Computation 61.3.1 and induction on $`n`$, every start below $`2^{25}=33{,}554{,}432`$ ends in 0, $`Z(80)`$ or $`Z(1900)`$.

**Computation 62.3.2 (the family $`4P`$ at 25 digits).** Sampled. Starts $`4P`$, where $`P`$ is the least prime at or above $`10^{24}+r`$ and $`r`$ is a uniform 24-digit string (Kaprekar Orbit Explorer, seed 1209): 381,155 starts. The first 196,423 were exported and rebuilt row for row with the same engine, and the first 24,000 were rebuilt with every step. 210 of the 196,423 orbits passed a value above $`3.3\times10^{24}`$ whose factorization used a probable-prime test.

- Every start has $`f(4P)>4P`$ (Proposition 62.1.4). The first iterate below $`4P`$ comes at step 2 for 376,061 starts (98.66%), at step 3 for 4,416, step 4 for 613, step 5 for 50, step 6 for 14 and step 7 for 1.
- Of the 196,423 exported starts, 2,619 need 3 or more steps. In every one, $`\Omega(P-2)\ge4`$, as Proposition 62.1.4 requires. By $`\Omega(P-2)`$ they number 661 (4), 679 (5), 499 (6), 347 (7), 223 (8), 130 (9), 62 (10), 12 (11), 3 (12), 1 (13) and 2 (14). The most frequent cofactors of $`P-2`$ among them are 27 (355), 45 (306), 81 (131), 135 (97), 189 (84) and 225 (65).
- 12,197 starts (3.200%) survive: 8,938 (73.28% of survivors) end in $`Z(80)`$ and 3,259 in $`Z(1900)`$.

The counts for all 381,155 starts are the explorer's summary counts less the 3,577 random starts near $`10^{12}`$ that preceded them in the same run (their rows head the export).

**Computation 62.3.3 (random starts at 25 digits).** Sampled. 3,000 starts uniform in $`[10^{24},2\cdot10^{24})`$ (explorer generator, seed 1209). 87 survive (2.90%; 66 in $`Z(80)`$, 21 in $`Z(1900)`$), $`z=-0.94`$ from 3.2033%. 2,826 (94.2%) have at least one growth step, and 160 (5.33%) reach or pass their start at some step. The 2,913 orbits that reach 0 take 21.2 steps on average and at most 66. Under binary weights the same 2,913 starts take 11.87 steps on average (Computation 62.4.1).

**Identity 62.3.4 (step size).** For $`\Omega(n)=k\ge2`$, Theorem 61.2.1 gives $`f(n)=D_1P(n)+R(m)`$, so
```math
\frac{\log f(n)}{\log n}=\frac{\log P(n)}{\log n}+\frac{\log D_1}{\log n}+\frac{\log\bigl(1+R(m)/(D_1P(n))\bigr)}{\log n}.
```
Under capped primorial weights $`D_1\le29\#-1`$, so the middle term is at most $`22.59/\ln n`$. For random $`n`$ the first term has the Dickman distribution in the limit, with mean $`\lambda=0.624330`$ (the Golomb–Dickman constant) and median $`1/\sqrt e=0.606531`$.

The two constants were recomputed from their integrals.

**Computation 62.3.5 (step size, random numbers and orbits).** Sampled.

*Table 62.2. Random $`n`$ uniform in $`[10^e,2\cdot10^e)`$, seed 20261209; values with $`f(n)\le1`$ dropped. Means.*

| $`n`$ near | Starts | $`\log P/\log n`$ | $`\log f/\log n`$ | $`\log D_1/\log n`$ | Remainder |
|---|---|---|---|---|---|
| $`10^6`$ | 3,000 | 0.644 | 0.878 | 0.236 | −0.001 |
| $`10^{12}`$ | 3,000 | 0.637 | 0.805 | 0.167 | 0.000 |
| $`10^{18}`$ | 2,000 | 0.632 | 0.763 | 0.131 | 0.000 |
| $`10^{24}`$ | 600 | 0.645 | 0.749 | 0.104 | 0.000 |

*Table 62.3. Orbits from 1,500 starts in each of $`[10^e,2\cdot10^e)`$, $`e=9,12,15,18`$ (seed 1210), followed while at or above $`10^6`$, against 1,500 random integers in each size range.*

| Values in | Steps | Growth share, orbit / random | Mean $`\log f/\log x`$, orbit / random |
|---|---|---|---|
| $`[10^6,10^9)`$ | 12,350 | 19.1% / 14.5% | 0.876 / 0.845 |
| $`[10^9,10^{12})`$ | 7,664 | 13.0% / 11.1% | 0.825 / 0.808 |
| $`[10^{12},10^{15})`$ | 4,058 | 10.0% / 8.3% | 0.802 / 0.778 |
| $`[10^{15},10^{18})`$ | 2,520 | 8.1% / 6.7% | 0.782 / 0.771 |
| $`[10^{18},10^{21})`$ | 1,700 | 6.6% / 5.1% | 0.764 / 0.753 |

All 6,000 orbits fell below $`10^6`$. In the 24,000 rebuilt orbits of Computation 62.3.2, 163,034 ordinary steps start at values of at least $`10^6`$; 3.52% of them are at primes, and the mean of $`\log f(x)/\log x`$ is 0.7737. For composite $`x`$, $`\log P(x)/\log x`$ averages 0.6038 and $`\log D_1/\log x`$ averages 0.1619; their sum, 0.7656, matches the measured 0.7655.

**Computation 62.3.6 (growth after growth).** Sampled. Pairs of consecutive values both at least $`10^6`$.

- In the run of Computation 62.3.2 (all 384,732 orbits, including the 3,577 random starts near $`10^{12}`$), the step after a growth step grows in 17,447 of 749,242 cases (2.33%); the step after an ordinary step, in 344,831 of 2,057,614 (16.76%). Of the 749,242 growth points, 718,133 (95.85%) are even. The next step grows after 1.40% of the even growth points and 23.71% of the odd ones.
- Parity accounts for the difference. In the 24,000 rebuilt orbits, among values reached by an ordinary step, 2.13% of the odd values and 25.92% of the even values grow. Matching each image of a growth step with values of the same parity and number of digits predicts growth rates of 1.36% for odd images (observed 1.52%, 55,129 images) and 29.37% for even images (observed 26.87%, 2,166 images). By Proposition 62.1.1, the image of an even growth point is odd.
- Odd growth points in the run of Computation 62.3.2 show 3,092 distinct pairs $`(k,m)`$. 3,084 have $`m<D_1`$ (Computation 62.2.2), and every odd cofactor below $`D_1`$ for $`k=4,5,6,7`$ occurs (1, 3, 19 and 133 of them), as do 771 of the 1,111 for $`k=8`$. The other 8 have $`m>D_1`$ and so lie in the finite sets $`E_k`$: $`m=30{,}051`$ ($`k=7`$); 511,029, 511,515, 514,431 and 520,425 ($`k=8`$); 224,784,315 ($`k=10`$); 6,682,043,025 ($`k=13`$); 7,694,992,305 ($`k=14`$). The largest $`k`$ among odd growth points is 15.

**Refuted 62.3.7 (two-step contraction at growth points).** The statement that every $`n\in G`$ outside a thin set satisfies $`f(f(n))<n`$ (proposed in the session of 9 December 2026) is false. In the 24,000 rebuilt orbits of Computation 62.3.2, 5,811 of 46,769 growth points at or above $`10^6`$ (12.42%) have $`f(f(n))\ge n`$, against 4.65% of ordinary values. Counterexample: $`n=92{,}347{,}148{,}855{,}408{,}618{,}792{,}448`$, with $`\Omega(n)=12`$ and $`m=4{,}608`$. Then $`f(n)=7Q`$ with $`Q`$ prime, and $`f(f(n))=Q-7=18{,}522{,}374{,}865{,}677{,}462{,}828{,}650{,}751{,}712>n`$. An odd value $`pQ`$ with two prime factors steps to $`Q-p`$, since $`D^{(2)}_1=1`$, and so loses only the factor $`p`$. Growth rarely follows growth directly (Computation 62.3.6), but it can return after one step.

**Computation 62.3.8 (the largest climb of the run).** Sampled. In the run of Computation 62.3.2, the start $`4P=4{,}649{,}201{,}287{,}203{,}330{,}463{,}337{,}548`$ reaches $`15{,}410{,}761{,}735{,}271{,}767{,}716{,}103{,}505{,}241{,}076{,}867\approx1.54\times10^{34}`$, about $`3.3\times10^9`$ times the start, after 5 steps, and reaches 0 after 21. The step ratios are 1.25, 1/63, $`1.40\times10^6`$, 1/7 and $`8.32\times10^5`$. The two large ones are $`D_1/m`$ with $`D_1=29\#-1`$: $`m=4{,}608=2^9\cdot3^2`$ ($`\Omega=12`$) and $`m=7{,}776=2^5\cdot3^5`$ ($`\Omega=11`$). Between them is the step $`7Q\mapsto Q-7`$ of Refuted 62.3.7.

### 62.4 Binary weights at large $`n`$

Let $`s(n)`$ be the steps to 0 and $`h(n)`$ the least $`r`$ with $`2f^r(n)\le n`$, as in 61.4.

**Computation 62.4.1 (steps to 0 at large $`n`$).** Sampled. Binary weights; explorer generator, seed 1209. The 51,047 starts in $`[10^{24},2\cdot10^{24})`$ of the run of 9 December 2026, rebuilt row for row, and 2,000 starts in each of $`[10^e,2\cdot10^e)`$ for $`e=6,9,12,16,20`$. All values are below $`3.3\times10^{24}`$, so every primality decision is exact. Every orbit reaches 0, with $`f(x)<x`$ at every step (Theorem 60.4.1).

*Table 62.4. Steps to 0 under binary weights.*

| Starts in | Starts | Mean $`s`$ | Largest $`s`$ |
|---|---|---|---|
| $`[10^6,2\cdot10^6)`$ | 2,000 | 8.47 | 17 |
| $`[10^9,2\cdot10^9)`$ | 2,000 | 9.45 | 17 |
| $`[10^{12},2\cdot10^{12})`$ | 2,000 | 10.26 | 18 |
| $`[10^{16},2\cdot10^{16})`$ | 2,000 | 10.94 | 19 |
| $`[10^{20},2\cdot10^{20})`$ | 2,000 | 11.43 | 19 |
| $`[10^{24},2\cdot10^{24})`$ | 51,047 | 11.86 | 23 |

- From $`10^9`$ to $`10^{24}`$ the means fit $`\bar s\approx2.03+2.45\ln\ln n`$, with residuals at most 0.06. The same line gives 8.01 and 8.87 for $`B_{16}`$ and $`B_{23}`$, against the exact 7.59 and 8.72 of Computation 61.4.1.
- The largest $`s`$ near $`10^{24}`$ is 23, at $`n=1{,}320{,}862{,}233{,}863{,}294{,}998{,}632{,}759`$. The bound $`s(n)\le\log_2n+1.68`$ of Computation 61.4.1, 81 to 82 steps here, and the rule $`\max s\le b+2`$ hold for every sampled start.
- Each step multiplies $`\log x`$ by $`\theta=\log f(x)/\log x`$. Over the 55,944 exported steps of the run from values of at least $`10^9`$ in the run, the mean of $`\theta`$ is 0.6998 and the mean of $`-\ln\theta`$ is 0.3889; a constant mean $`-\ln\theta`$ would give $`\bar s`$ a slope of $`1/0.3889=2.57`$ in $`\ln\ln n`$. If $`\theta`$ had the Dickman distribution of $`\log P(n)/\log n`$, the slope would be $`1/E[-\ln U]=1.916`$, with $`E[-\ln U]=0.52191`$ for a Dickman-distributed $`U`$ (Open 62.5(3)).

**Computation 62.4.2 (halving at large $`n`$).** Sampled. For the 51,047 starts near $`10^{24}`$ of Computation 62.4.1, $`h(n)=1`$ for 49,506, $`h(n)=2`$ for 1,517 and $`h(n)=3`$ for 24; no start needs more than 3 steps. In each of the five smaller samples, $`h(n)\le3`$. The share with $`h(n)\ge3`$ near $`10^{24}`$ is 0.047%, against 0.65% in $`B_{23}`$ (Computation 61.4.2).

### 62.5 Opens

**Open 62.5.**
1. Open 61.12(1) is verified below $`2^{25}`$ (62.3.1). By 62.1.3 it follows if every $`v\in G`$ with $`v\ge2^{25}`$ has an iterate below $`v`$.
2. Open 61.12(3): $`h(n)\le3`$ for all 61,047 sampled starts from $`10^6`$ to $`2\cdot10^{24}`$ (62.4.2).
3. Under binary weights, the mean of $`s(n)`$ over $`[x,2x)`$ is $`\bigl(1/E[-\ln U]+o(1)\bigr)\ln\ln x`$, where $`U`$ has the Dickman distribution of $`\log P(n)/\log n`$; the constant is $`1/E[-\ln U]=1.916`$. The sampled slope from $`10^9`$ to $`10^{24}`$ is 2.45 (62.4.1).
4. Write the certificate for Supplements 61 and 62 (extends 61.12(6)). (Written 26 December 2026: `scripts/kaprekar_orbits.py`.)

### 62.6 Computation record

| Computation | Range | Method | File |
|---|---|---|---|
| Descent below $`2^{25}`$ (62.3.1) | $`2^{24}\le n<2^{25}`$ | `f` and `factor` of `kaprekar_collapse.py`; caps 3,000 steps and $`10^{40}`$, not reached; 416 s | [`descent_2p24_2p25.json`](../../research/kaprekar/data/descent_2p24_2p25.json) |
| Parity rule, $`4P`$ checks, step size (62.1.1, 62.1.4, 62.3.5) | $`n\le10^6`$; samples from $`10^6`$ to $`10^{24}`$ | `kaprekar_collapse.py`; seeds 20261209 (parity, Table 62.2), 1209 ($`4P`$ by $`\Omega(P-2)`$) and 1210 (Table 62.3) | Session record, 9 December 2026 |
| Runs at 25 digits, capped primorial and binary (62.3.2, 62.3.3, 62.3.6–62.3.8, 62.4) | $`4P`$ with $`P\in[10^{24},2\cdot10^{24})`$; starts in $`[10^e,2\cdot10^e)`$, $`e=6,\dots,24`$ | Kaprekar Orbit Explorer: BigInt arithmetic, Miller–Rabin with bases 2 to 41 (exact below $`3.3\times10^{24}`$), Pollard–Brent; seed 1209. Exports rebuilt row for row with the same engine under Node.js ([`rebuild.js`](../../research/kaprekar/explorer/rebuild.js)) | [`explorer_run_4p_summary.json`](../../research/kaprekar/data/explorer_run_4p_summary.json), [`explorer_run_binary_summary.json`](../../research/kaprekar/data/explorer_run_binary_summary.json), [`binary_collapse_samples.csv`](../../research/kaprekar/data/binary_collapse_samples.csv), [`random_1e24_primorial.csv`](../../research/kaprekar/data/random_1e24_primorial.csv) |

The data files and the explorer are in [research/kaprekar/](../../research/kaprekar/). The [standalone Kaprekar master record](../../research/kaprekar/Base-Free-Kaprekar-Master-Record.md) carries the same results as Proposition 3.12 to Computation 5.5.

### Grade and scope
- **Grades.** 62.1.1 Proposition; 62.1.2 Corollary; 62.1.3 Lemma; 62.1.4 Proposition; 62.2.1 Corollary; 62.2.2 Computation (exact); 62.3.1 Computation (exact); 62.3.2–3 Computation (sampled); 62.3.4 Identity; 62.3.5–6 Computation (sampled); 62.3.7 Refuted; 62.3.8 Computation (sampled); 62.4.1–2 Computation (sampled); 62.5 open.
- **Not checked.** No literature search was made for the statements of this supplement.
- **Not new.** Dickman's function and the Golomb–Dickman constant; Miller–Rabin and Pollard–Brent.

**Floor, 9 December 2026 (base-free Kaprekar, orbit dynamics).** Supplement 62 is filed without a certificate; its claims are recorded with ranges, methods and seeds (62.6). The parity rule is proved; every start below $`2^{25}`$ ends in 0, $`Z(80)`$ or $`Z(1900)`$; at 25 digits the map's step is the largest prime factor times a fading weight, growth after growth is rare for a reason of parity, and a proposed two-step contraction at growth points is refuted. Opens 61.12(1) and 61.12(3) are advanced; Open 62.5(3) is added.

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

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 19 of 20** · [← Chapter 18](chapter-18.md) · [Chapter 20 →](chapter-20.md)
