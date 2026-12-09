**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 13 of 18** · [← Chapter 12](chapter-12.md) · [Chapter 14 →](chapter-14.md)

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

---

**[Research record](../README.md) › [Part 2: Brocard, Pell and the lattices](README.md) › Chapter 13 of 18** · [← Chapter 12](chapter-12.md) · [Chapter 14 →](chapter-14.md)
