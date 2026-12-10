**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 17 of 19** · [← Chapter 16](chapter-16.md) · [Chapter 18 →](chapter-18.md)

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

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 17 of 19** · [← Chapter 16](chapter-16.md) · [Chapter 18 →](chapter-18.md)
