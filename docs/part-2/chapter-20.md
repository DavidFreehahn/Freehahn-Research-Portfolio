**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 20 of 20** · [← Chapter 19](chapter-19.md)

---

## 63. Supplement, 27 December 2026: closing gaps left open by Supplements 58 to 62

This supplement closes or narrows five Opens and gives corrected wording for the eight Supplement 61 figures that the certificate of Supplements 61–62 ([`scripts/kaprekar_orbits.py`](../../scripts/kaprekar_orbits.py)) reports as `[DIFF]`. The text of Supplements 58–62 is left as filed; the corrections are recorded here. In short:

- **Corrections** (63.0). Five figures were rounded or summed from rounded parts. Three counts follow a rule the text never states. Each gets corrected wording. In every case the conclusion stands.
- **Open 60.7(2) is refuted** (63.1). Under weights that meet (C) with first gap 1, such as binary weights and $`W_i=i`$, the shifted map $`x\mapsto f(x+c)`$ has cycles other than $`\{0\}`$ when $`c=1`$ and when $`c=4`$, and for every even $`c`$ with $`3c-5`$ and $`2c-3`$ prime.
- **Open 61.12(3) is proved, in a sharper form** (63.2). Under binary weights, $`h(n)\le5`$ for every $`n\ge2`$, not only for $`n\ge2^{15}`$, and 5 is attained. This also closes Open 62.5(2).
- **Open 58.7(2) / 59.7(3) is answered** (63.3). On 68,032 partial quotients, the continued fraction of $`\xi`$ is far from the Gauss–Kuzmin law. The reason is structural: Proposition 58.4.2 forces almost every second partial quotient to be 1.
- **Open 60.7(1) is closed** (63.5). The Shift Perturbation Lab, the page that Correction 60.5.5 audits, was supplied on 27 December 2026. A fixed copy removes all four faults, and its iterated mode now reproduces the census of the Supplement 60 certificate exactly.
- **Open 62.5(1) is advanced** (63.4). Every start below $`2^{28}`$ ends in 0, $`Z(80)`$ or $`Z(1900)`$. This extends 62.3.1 by a factor of 8.

Certificate: [`scripts/supp63_checks.py`](../../scripts/supp63_checks.py) (standard library; 16 checks; about 10 seconds; all pass) for 63.1–63.3. The figures of 63.0 are those printed by `FULL=1 python3 scripts/kaprekar_orbits.py` (156 of 156 checks hold, 8 of them `[DIFF]`, 103 s, run 27 December 2026). For 63.4: [`scripts/kaprekar_descent.py`](../../scripts/kaprekar_descent.py). For 63.5: [`research/kaprekar/shift-lab/test.js`](../../research/kaprekar/shift-lab/test.js) (Node.js; 16 checks; about 5 seconds).

---

### 63.0 Corrections to Supplement 61

Each line below gives the recorded figure, the recomputed one, and the proposed wording.

**Correction 63.0.1 (rounding; five figures).**

| Place | Recorded | Recomputed (exact) | Proposed |
|---|---|---|---|
| Table 61.8, $`\Omega=4`$, $`B_{12}`$ | 34.7% | 255 of 736 = 34.647% | 34.6% |
| Table 61.8, $`\Omega=3`$, $`B_{23}`$ | 7.0% | 140,336 of 2,019,783 = 6.948% | 6.9% |
| Table 61.11, first form ($`\Omega=3`$, $`a_3-a_1=16`$) | 47.47% | 63,812 of 134,403 = 47.478% | 47.48% |
| Table 61.11, total | 94.70% | 127,293 of 134,403 = 94.710% | 94.71% |
| Table 61.18, geometric $`\pi`$, "19 further cycles" | 0.03% in total | 295 of 1,432,283 = 0.021% | 0.02% in total |

The three figures in Tables 61.11 and 61.18 were formed by adding or subtracting already-rounded shares. The two in Table 61.8 are slips in the last digit. Nothing that depends on them changes.

**Correction 63.0.2 (61.8.6, "by twin pair": an unstated rule).** The recorded counts for $`(5,7)`$ (59,919 starts) and $`(11,13)`$ (20,112) count each start only under the **smallest** twin pair it contains. This is why the four classes add up to the 306,137 starts with a gap-2 pair in Table 61.20. Counting every start that contains the pair gives 89,878 and 21,998. Proposed wording:

> By the smallest twin pair a start contains: (3, 5), 209,715 starts, 3.175%; (5, 7), 59,919, 3.283%; (11, 13), 20,112, 3.038%; larger pairs, 16,391, 3.093% (the four classes partition the 306,137 starts of Table 61.20, $`g=2`$).

**Correction 63.0.3 (61.8.8, passage counts: an unstated rule; two figures).** The passage counts (261,059 through twin primes, 788,987 through other primes, and 10,332 twin-prime passages on surviving orbits, 3,560 of them at 29,641,879) stop when the orbit first falls below 4,096. Table 61.21 follows whole orbits, as the text says. On whole orbits the counts are 394,496 and 1,033,500, and 16,125 with 6,116 (37.9%) at 29,641,879. Proposed wording keeps the recorded numbers and states the rule:

> Counting passages until the orbit first falls below 4,096, starts passed through twin primes 261,059 times and through other primes 788,987 times. Of the 10,332 twin-prime passages on surviving orbits, 3,560 (34.5%) are at the single value 29,641,879, … (On whole orbits: 394,496, 1,033,500 and 16,125, of which 6,116 at 29,641,879.)

The "45.8% at five values" was not recomputed under either rule. It stays with the recorded convention.

- **Grade.** 63.0.1–3 Correction (exact; `kaprekar_orbits.py`). With these in place, the certificate's eight `[DIFF]` lines become `[PASS]` once its recorded strings are updated.

---

### 63.1 The shifted map under collapsing weights (Open 60.7(2))

Open 60.7(2) asks: for weights meeting (C), and $`c`$ equal to 1 or a prime power $`\ge4`$ (the shifts under which 0 is absorbing, 60.3), is 0 the only end point of $`x\mapsto f(x+c)`$?

**Refuted 63.1.1.** No. Let the weights satisfy $`W_1-W_0=1`$. This holds for binary weights and $`W_i=i`$, which meet (C), and also for the capped primorial and unit-gap weights. Write $`g_c(x)=f(x+c)`$. Then:
1. $`c=1`$: for every prime $`p\ge3`$, $`x=p-1`$ is a fixed point of $`g_1`$.
2. $`c=4`$: $`(3,6)`$ is a 2-cycle of $`g_4`$.
3. For every even $`c`$ with $`3c-5`$ and $`2c-3`$ both prime, $`(2c-5,\,3c-6)`$ is a 2-cycle of $`g_c`$. This covers $`c=4,8,16`$ among the prime powers: the cycles $`(3,6)`$, $`(11,18)`$, $`(27,42)`$.

*Proof.* With $`W_1-W_0=1`$, Theorem 60.2.1 gives $`f(p)=p-1`$ for a prime $`p`$ (digits $`(1,p)`$) and $`f(2q)=q-2`$ for a prime $`q\ge3`$. (1) $`g_1(p-1)=f(p)=p-1`$. (3) $`g_c(2c-5)=f(3c-5)=3c-6`$, and $`g_c(3c-6)=f(4c-6)=f(2(2c-3))=2c-5`$. (2) is (3) at $`c=4`$. □

**Computation 63.1.2.** Under binary weights, with all starts below 20,000, each of $`c=1,4,8,9,16,25,27,32,49,64,81,121,125,128`$ has at least one cycle of $`g_c`$ other than $`\{0\}`$ (for example $`c=9`$: the fixed points 3 and 5 and a 2-cycle through 4; $`c=64`$: cycles through 18, of length 8, and 1425, of length 2). The same holds for $`W_i=i`$ at every listed $`c`$.

- **Scope.** (C) bounds growth ($`f(x+c)\le x+c-1`$, 60.4) but cannot force descent of $`g_c`$. A fixed point needs $`f(x+c)=x`$, which (C) allows with equality exactly when $`c=1`$. The question survives only for weights with first gap $`W_1-W_0<1`$, where $`f(p)<p-1`$.
- **Grade.** 63.1.1 Refuted (with proof); 63.1.2 Computation (exact). Open 60.7(2) is closed. It is replaced by 63.7(1).

---

### 63.2 Halving under binary weights (Open 61.12(3), Open 62.5(2))

$`h(n)`$ is the least $`r`$ with $`2f^r(n)\le n`$ (61.4), with binary weights $`W_i=2^i`$ throughout this section.

**Theorem 63.2.1.** $`h(n)\le5`$ for every $`n\ge2`$. The bound is attained: the least $`n`$ with $`h(n)=5`$ is 36,997, and there are 46 such $`n`$ below $`2^{22}`$. Below $`2^{15}`$, $`h(n)\le4`$.

Write $`x_r=f^r(n)`$. The proof rests on three lemmas.

**Lemma 63.2.2 (parity).** $`f`$ sends a power of 2 to 0, any other even number to an odd number, and an odd number to an even number or 0.
*Proof.* Proposition 62.1.1 ($`W_0`$ odd, $`W_i`$ even for $`i\ge1`$): $`f(n)\equiv a_k-a_1\pmod2`$, with $`a_1=1`$ for a prime. □

**Lemma 63.2.3 (odd composites drop by a factor 3).** If $`N`$ is odd and composite, then $`f(N)<N/3`$.
*Proof.* Let $`\Omega(N)=k\ge2`$ and $`N=mP`$. Each difference $`a_{k+1-j}-a_j`$ is less than $`P`$, so $`f(N)<P\,C_k`$ with $`C_k=\sum_j(2^{k-j}-2^{j-1})`$. Every factor is at least 3, so $`m\ge3^{k-1}`$. Then $`C_k\le3^{k-2}`$: equality for $`k=2,3,4`$ ($`C_k=1,3,9`$), $`C_5=21<27`$, and for $`k\ge6`$, $`C_k<2^k\le3^{k-2}`$. Hence $`f(N)/N<C_k/3^{k-1}\le1/3`$. □

**Lemma 63.2.4 (even numbers with a prime image).** Let $`x>2^{14}`$ be even, and let $`f(x)`$ be an odd prime. Then $`f(x)<0.6714\,x`$.
*Proof.* Let $`P`$ be the largest prime factor of $`x`$ ($`P\ge3`$; a power of 2 has image 0), $`m=x/P=2^bu`$ with $`b\ge1`$, $`u`$ odd, and $`k-1=b+\Omega(u)`$ the number of factors of $`m`$, so $`D_1=2^{k-1}-1`$.
- $`u=1`$. All inner pairs are $`(2,2)`$, so $`f(x)=(P-2)(2^b-1)`$. This is prime only if $`b=1`$, giving $`f=P-2<x/2`$, or $`P=3`$, giving $`f=2^b-1<x/3`$.
- $`u>1`$. Bound the outer pair by $`(P-2)D_1`$, and each inner pair $`j\ge2`$ by $`a_{k-1}D_j`$, with $`\sum_{j\ge2}D_j<2^{k-1}`$. This gives $`f(x)<P\,D_1+a_{k-1}2^{k-1}`$, so
```math
\frac{f(x)}{x}<\frac{2^{\Omega(u)}}{u}\Bigl(1+\frac{a_{k-1}}{P}\Bigr)\le 2\cdot\frac{2^{\Omega(u)}}{u}.
```
  The right side exceeds $`1/2`$ only if $`u/2^{\Omega(u)}<4`$, that is, only if $`u\in U=\{3,5,7,9,15,27\}`$ (each odd prime factor contributes at least $`3/2`$). For those $`u`$, $`2^{\Omega(u)}/u\le2/3`$ and $`a_{k-1}\le7`$. So if $`P>1000`$, $`f(x)/x<\tfrac23(1.007)<0.6714`$.
- $`u\in U`$, $`P\le1000`$. If $`b\ge\Omega(u)+1`$, every lower digit paired with the top $`\Omega(u)+1`$ digits $`t_1=P\ge t_2\ge\dots`$ is a 2, and all other pairs are $`(2,2)`$. Then
```math
\frac{f(x)}{x}=\frac{1}{uP}\sum_{j=1}^{\Omega(u)+1}(t_j-2)\bigl(2^{\Omega(u)+1-j}-2^{\,j-1-b}\bigr),
```
  which increases with $`b`$ to a limit. The limits are $`\tfrac{2P-3}{3P}`$, $`\tfrac{2P-1}{5P}`$, $`\tfrac{2P+1}{7P}`$, $`\tfrac{4P-5}{9P}`$, $`\tfrac{4P-1}{15P}`$, $`\tfrac{8P-9}{27P}`$ for $`u=3,5,7,9,15,27`$, all below $`2/3`$. For $`b\le40`$, the exact values with $`x>2^{14}`$ are all below $`0.66567`$ (largest at $`u=3`$, $`P=997`$). This is a finite check (63.2.6, B3–B4). □

*Proof of Theorem 63.2.1.* Let $`n\ge2^{15}`$ and suppose $`h(n)\ge6`$. Then $`x_1,\dots,x_5>n/2\ge2^{14}`$, and $`x_{r+1}<x_r`$ for all $`r`$ (Theorem 60.4.1). If some $`x_r`$ with $`r\le4`$ were odd and composite, then $`x_{r+1}<x_r/3<n/2`$ (63.2.3), a contradiction. A power of 2 would map to 0. So by 63.2.2, in $`x_0,\dots,x_4`$ the odd terms are primes, and every even term among $`x_0,\dots,x_3`$ has a prime image.
- *$`n`$ odd* (so $`n`$ is prime). $`x_1=n-1`$ and $`x_3=x_2-1`$ are even with prime images $`x_2`$ and $`x_4`$. Here $`x_4`$ may be composite, but then $`x_5<x_4/3<n/2`$. Otherwise $`x_5=x_4-1<0.6714\,x_3<0.6714^2\,x_1<n/2`$, since $`0.6714^2=0.4508`$.
- *$`n`$ even.* $`x_1`$ and $`x_3`$ are primes, so $`x_5<x_4<x_3<0.6714\,x_2<0.6714\,x_1<0.6714^2\,n<n/2`$.

Either way $`x_5<n/2`$, a contradiction. For $`n<2^{15}`$, the exact census gives $`h\le4`$ (63.2.6). □

**Remark 63.2.5 (why 5 and not less).** The same argument allows $`h=5`$ with only one constrained even step. The 46 cases below $`2^{22}`$ are all of one shape: a prime $`p`$, then $`p-1=2^b\cdot3\cdot q`$ with $`b\in\{2,4,8,12\}`$ (30, 14, 1 and 1 cases; the family $`u=3`$, ratio near $`2/3`$), then a prime, then $`2^bQ`$ with large $`b`$ (ratio near $`1-2^{-b}`$), then an odd composite. For example, $`36997\to36996=2^2\cdot3\cdot3083\to21569\to21568=2^6\cdot337\to21105\to984`$. The sampled bound $`h\le3`$ near $`10^{24}`$ (62.4.2) reflects how rare this shape is, not a different law.

**Computation 63.2.6.** Exact. For $`2\le n<2^{22}`$: $`h=1,2,3,4,5`$ for 3,659,269; 496,985; 36,068; 1,934; 46 starts. For $`2\le n<2^{15}`$: $`h\le4`$ (26,120; 5,856; 725; 65). The finite steps of 63.2.3 ($`C_k\le3^{k-2}`$, $`k\le200`$) and 63.2.4 (the set $`U`$; $`P\le1000`$, $`b\le40`$; limits; monotonicity) are checks B1–B7.

- **Grade.** 63.2.1 Theorem, computer-assisted (finite steps and the census below $`2^{15}`$ by exact computation); 63.2.2 Lemma (from 62.1.1); 63.2.3 Lemma; 63.2.4 Lemma, computer-assisted; 63.2.5 Remark; 63.2.6 Computation (exact). Open 61.12(3) is closed, in a stronger form (all $`n\ge2`$). Open 62.5(2) is closed.
- **New here, as far as we know.** The halving bound and its proof. No literature search was made.

---

### 63.3 The continued fraction of $`\xi`$ (Open 58.7(2), carried as 59.7(3))

**Computation 63.3.1.** Exact. The minus continued fractions $`[[a_1,\dots,a_K]]`$ of 58.4.1 (with $`a_k=g_k-1`$) were evaluated as exact rationals for $`K=40{,}000`$ and $`K=41{,}000`$. Their regular continued fractions agree in the first 68,038 partial quotients, so these belong to $`\xi=0.72954836537051\ldots`$. The first 68,032 after the integer part $`0`$ begin $`1,2,1,2,3,3,1,2,1,2,2,2,1,1,1,3,1,17,\dots`$. Against Gauss–Kuzmin ($`\log_2(1+1/(k(k+2)))`$):

| $`k`$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $`\xi`$ | 52.37% | 3.65% | 8.76% | 0.04% | 4.66% | 1.85% | 3.32% | 1.49% | 4.45% | 0.01% |
| Gauss–Kuzmin | 41.50% | 16.99% | 9.31% | 5.89% | 4.06% | 2.97% | 2.27% | 1.79% | 1.45% | 1.20% |

$`\chi^2=21{,}308`$ on 10 degrees of freedom (bins 1 to 10 and the tail). 96.34% of the odd-indexed partial quotients are 1, against 8.40% of the even-indexed ones. The values 2, 4 and 10 are nearly absent. The geometric mean is 2.6744 (Khinchin's constant 2.6855), and $`\tfrac1n\log q_n=1.1406`$ (Lévy's constant $`\pi^2/(12\ln2)=1.1866`$).

**Proposition 63.3.2 (why).** By Proposition 58.4.2, the regular continued fraction of a minus continued fraction $`[[c_1,c_2,\dots]]`$ with $`c_k\ge2`$ is $`[c_1-1;1,c_2-2,1,c_3-2,\dots]`$ with zeros merged. After full reduction of the gap word (58.3.2; Theorem 59.3.1 keeps every reduced entry $`\ge2`$), every second partial quotient of $`\xi`$ is a forced 1, apart from merges where a reduced entry equals 2. The others are reduced entries minus 2. Since $`a_k=g_k-1`$ is odd for $`g_k\ge4`$, these are mostly odd, which is why 2, 4 and 10 almost never occur. □

- **Reading.** $`\xi`$ is a re-encoding of the prime gaps (58.4), so its partial quotients carry the gaps' arithmetic: forced 1s and a parity bias. They do not follow the law of a typical real. The closeness of the geometric mean to Khinchin's constant is a numerical accident on this range. It is not claimed as anything.
- **Grade.** 63.3.1 Computation (exact; the frequencies are of a finite prefix); 63.3.2 Proposition (from 58.4.2 and 59.3.1). Open 58.7(2) / 59.7(3) is closed as a comparison. Whether the share of 1s tends to a limit, and what that limit is, is 63.7(2).

---

### 63.4 Descent beyond $`2^{25}`$ (Open 62.5(1))

**Computation 63.4.1 (descent from $`2^{25}`$ to $`2^{28}`$).** Exact, with the caveat below. Range $`2^{25}\le n<2^{28}`$, 268,435,456 starts, every one followed until an iterate falls below it. Every start has an iterate below itself. No run reached the caps of 3,000 steps or $`10^{40}`$.

| Block | Starts | In $`G`$ | First step already below | Most steps needed | Largest value met |
|---|---|---|---|---|---|
| $`[2^{25},2^{26})`$ | 33,554,432 | 5,657,806 | 27,896,626 (83.14%) | 22 (at 55,419,868) | $`9.67\times10^{23}`$ |
| $`[2^{26},2^{27})`$ | 67,108,864 | 10,933,921 | 56,174,943 (83.71%) | 21 (at 87,150,464) | $`9.96\times10^{21}`$ |
| $`[2^{27},2^{28})`$ | 134,217,728 | 21,137,640 | 113,080,088 (84.25%) | 22 (at 149,441,408) | $`9.89\times10^{24}`$ |

The program was first run on $`[2^{24},2^{25})`$ and reproduces Computation 62.3.1: 13,847,677 starts (82.54%) descend at the first step, and 2,929,539 lie in $`G`$.

**Corollary 63.4.2.** Under capped primorial weights, the only cycles other than $`\{0\}`$ with a member below $`2^{28}`$ are $`Z(80)`$ and $`Z(1900)`$. By Lemma 62.1.3, any further cycle has its least member, an element of $`G`$, at or above $`2^{28}`$.

- **Caveat.** Factoring above $`2^{28}`$ uses Miller–Rabin with the 13 prime bases from 2 to 41, which is deterministic below $`3.3\times10^{24}`$, and Pollard–Brent. A few orbits in the last block passed values up to $`9.9\times10^{24}`$. There a strong pseudoprime to all 13 bases could be taken for a prime. None is known, and the run would have to meet one by chance, but the claim is exact only up to that test.
- **Method.** [`scripts/kaprekar_descent.py`](../../scripts/kaprekar_descent.py) (numpy sieve below the block's upper end; standard library otherwise; checks the anchors $`f(1296),f(44),f(24),f(80),f(627)`$ before it runs; random seed 2026 for Pollard–Brent). Run times: 160 s, 327 s and 668 s on 4 cores (one used). Outputs: [`descent_2p25_2p26.json`](../../research/kaprekar/data/descent_2p25_2p26.json), [`descent_2p26_2p27.json`](../../research/kaprekar/data/descent_2p26_2p27.json), [`descent_2p27_2p28.json`](../../research/kaprekar/data/descent_2p27_2p28.json).
- **Grade.** 63.4.1 Computation (exact, with the caveat); 63.4.2 Corollary. Open 62.5(1) is advanced from $`2^{25}`$ to $`2^{28}`$. It stays open.

---

### 63.5 The Lab page fixed (Open 60.7(1))

D. F. supplied the original Shift Perturbation Lab page on 27 December 2026 (`Shift Perturbation Lab original.html`, 34,686 bytes, SHA-256 `ca90080e…7e541`, sent with the Complete Record of that date as the file attached on 7 December, unchanged). It is kept as it was, as [`research/kaprekar/shift-lab/shift-perturbation-lab-original.html`](../../research/kaprekar/shift-lab/shift-perturbation-lab-original.html). [`make_fixed_lab.py`](../../research/kaprekar/shift-lab/make_fixed_lab.py) writes the fixed copy [`shift-perturbation-lab-fixed.html`](../../research/kaprekar/shift-lab/shift-perturbation-lab-fixed.html) by exact text replacement, so every change can be read in one place.

**Correction 63.5.1 (the four faults of 60.5.5, removed).**
1. *An orbit reaching 1 was labelled "Fixed: 1".* Orbits are now followed until a value repeats. In initial mode 1 maps to 0, which is fixed. In iterated mode 1 is an ordinary state of $`x\mapsto f(x+c)`$.
2. *Iterated mode stopped at 0 or 1 before applying the shift.* The loop no longer stops at values below 2, so re-injection through 0 and 1 is followed. A cycle that contains 0 is shown as "through 0".
3. *Orbits longer than 90 steps, or above $`10^{12}`$, were labelled as fixed points.* The value cap is removed and the step cap is raised to 10,000. A capped orbit is shown as "Unresolved" and counted in a separate column. No orbit of the benchmark reaches the cap.
4. *`factorize()` was exact only below $`6.25\times10^{10}`$, and Number arithmetic only below $`2^{53}`$.* The engine now runs in BigInt, using trial division to 1,000, Miller–Rabin with the prime bases 2 to 41 (deterministic below $`3.3\times10^{24}`$, and the page says so if a larger value occurs), and Pollard–Brent with a fixed seed. The zeta engines evaluate Definition 60.1 exactly: the Lab's double-precision weights are taken as exact dyadic rationals, then rounded half up. Before, the page summed in floating point.

The benchmark now has the record's three outcome columns (0 fixed, cycle through 0, avoids 0) and an Unresolved count. A banner on the page states the fix.

**Computation 63.5.2 (the fixed page against the record).** The page's own engine was run under Node.js ([`test.js`](../../research/kaprekar/shift-lab/test.js), which also fails on the original page), along with the benchmark in a headless browser.
1. *Iterated mode, primorial, $`n=2,\dots,2000`$, $`c=0,\dots,12`$.* All 13 rows agree with the census printed by `FULL=1 python3 scripts/kaprekar_collapse.py` (Refuted 60.5.3, Correction 60.6.4), in the counts of the three outcomes and the three largest basins. For example, $`c=3`$ gives $`(0,2,4,6)`$ 1,069, the 52-cycle through 269 with maximum 654,081,136,751,462,713 716, and $`(87)`$ 87. $`c=10`$ gives $`(2,5)`$ 1,996, never reaching 0.
2. *Standard Zeta, exact.* 1297 lies on a 10-cycle with maximum 46,977,821, $`(41,275,65,55)`$ and $`(134,448)`$ are cycles, and 250,191 numbers $`n\le10^6`$ grow, the first being 2, 3, 5, 6. All four agree with the `[recorded]` values of the Supplement 60 certificate, so exact rounding changes none of them.
3. *The original page, same census.* For example, at $`c=0`$ it reports 929 drains and 1,012 "Fixed: 1" against the true 1,941 drains, and it labels escapes as fixed points (6,393,618,532,671 at $`c=3`$). Its 0-drain share runs from 10.3% to 98.7% for $`c\ge1`$, which is the "10–99%" that Correction 60.5.5(2) quotes.
4. *In a browser* (Chromium, Tailwind's CDN blocked), the iterated benchmark completes with 0 unresolved and no script error from the page's own code.

- **Grade.** 63.5.1 Correction (the page); 63.5.2 Computation (exact). Open 60.7(1) is closed for the Shift Perturbation Lab. The Primorial Lab (`research/kaprekar/explorer/kaprekar-lab.html`, proposed separately) is a different page with its own open conventions.

### 63.6 The Complete Record of 27 December 2026

D. F.'s `Base-Free Kaprekar Complete Record` reproduces Supplements 60–62 and `kaprekar_collapse.py` in full. Against Chapters 17–19 of this record and `scripts/kaprekar_collapse.py` (commit 6edbdbe), compared line by line after normalising the formula markup:
- Every statement, figure and grade is the same, including the eight figures of 63.0.
- The certificate script is identical.
- The differences are file locations only. The Complete Record places the Supplement 61 data files in a Team-Perception repository (`kaprekar/…`), where the portfolio text has `research/kaprekar/data/…`, and it writes the Supplement 62 paths without links.
- The Complete Record says Supplements 61–62 have no certificate yet. `scripts/kaprekar_orbits.py` is that certificate, and it is the source of the figures in 63.0.

No change to 63.0–63.4 follows from the Complete Record.

### 63.7 Opens

**Open 63.7.**
1. (Replaces 60.7(2).) For weights meeting (C) with first gap $`W_1-W_0<1`$, and $`c`$ equal to 1 or a prime power $`\ge4`$, is 0 the only end point of $`x\mapsto f(x+c)`$?
2. Does the share of 1s among the partial quotients of $`\xi`$ tend to a limit? Under Hardy–Littlewood, find it from the densities of the reduction patterns of 58.3.
3. Under binary weights, are there infinitely many $`n`$ with $`h(n)=5`$? Remark 63.2.5 gives the shape: it needs primes $`p`$ with $`(p-1)/12`$ prime and the next prime in the chain of the right form, a Dickson-type condition.

### Grade and scope
- **Grades.** 63.0.1–3 Correction; 63.1.1 Refuted (with proof); 63.1.2 Computation; 63.2.1 Theorem, computer-assisted; 63.2.2–3 Lemma; 63.2.4 Lemma, computer-assisted; 63.2.5 Remark; 63.2.6 Computation; 63.3.1 Computation; 63.3.2 Proposition; 63.4.1 Computation; 63.4.2 Corollary; 63.5.1 Correction; 63.5.2 Computation; 63.7 open.
- **Opens closed.** 60.7(1) by 63.5; 60.7(2) by 63.1.1; 61.12(3) and 62.5(2) by 63.2.1; 58.7(2) / 59.7(3) by 63.3. 62.5(1) advanced to $`2^{28}`$ by 63.4. Added: 63.7(1)–(3).
- **Not checked.** No literature search was made for 63.1 and 63.2.

**Floor, 27 December 2026 (closing gaps).** Supplement 63 is filed with a 16-check certificate (`supp63_checks.py`) and a 16-check test of the fixed Lab page (`research/kaprekar/shift-lab/test.js`), all passing. Eight figures of Supplement 61 are corrected; Open 60.7(2) is refuted; Opens 61.12(3) and 62.5(2) are closed by Theorem 63.2.1; Open 58.7(2) is answered; Open 60.7(1) is closed by the fixed page; Open 62.5(1) is checked to $`2^{28}`$. Opens 63.7(1)–(3) are added.

---

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 20 of 20** · [← Chapter 19](chapter-19.md)
