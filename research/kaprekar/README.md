# Base-free Kaprekar map on prime factors

Kaprekar's routine (sort the digits descending, subtract them sorted ascending, repeat) depends on a base. This module replaces the digits by the prime factors of \(n\), which no base can change, and gives the places weights \(W_0<W_1<\cdots\) in the role of a base's place values. A prime \(p\) is read as \((1,p)\). With prime factors \(a_1\le\dots\le a_k\),

$$
f_W(n)=\operatorname{rd}\Bigl|\sum_{j=1}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)\bigl(W_{k-j}-W_{j-1}\bigr)\Bigr| .
$$

The graded statements are Supplements 60 and 61 of [Master 12](../../docs/FREEHAHN-MASTER-12.md). This folder holds the standalone master record, its data files, the figures of the landing page and the program that draws them.

## Results

- **Collapse criterion** (Theorem 60.4.1). \(f(n)<n\) for every \(n\ge2\), so every orbit reaches 0, exactly when \(W_1-W_0\le1\) and \(W_{m-1}-W_0\le2^{m-1}\) for every \(m\ge3\). Binary weights sit on the boundary; primorial weights pass at primes and fail at three and four factors.
- **The growth set has density 0** (Theorems 61.2.5, 61.2.8, 61.2.9). Under primorial weights capped at \(29\#\), every \(n\) with \(f(n)\ge n\) has cofactor \(n/P(n)<64{,}463{,}596{,}641\) and at most 36 prime factors; for three to five factors the growth set is described exactly.
- **Two cycles** (Computation 61.3.1). Below \(2^{24}\) the only cycles other than \(\{0\}\) are \(Z(80)=(80,627)\) and \(Z(1900)=(1900,3637,3636,20719,20718,33321)\); 3.2033% of starts end in one of them, and the rate in each doubling block from \(2^{12}\) to \(2^{22}\) lies between 3.09% and 3.25% (whether it converges is Open 61.12(2)).
- **Gap-\(g\) pair powers** (Theorem 61.8.1, Corollaries 61.8.3 and 61.8.5). The image of \(p^r(p+g)^s\) does not depend on \(p\). For every twin pair, \(p^4(p+2)^5\) and \(p^5(p+2)^4\) never reach 0; for 16 gaps \(g\le200\) every pair power reaches 0.
- **Prime pairs barely move survival** (Computation 61.8.6). For starts in \([2^{20},2^{22})\) containing a prime pair of gap \(g\le63\), no gap moves survival by 3 standard errors from the overall rate. Whether an orbit later passes through such a pair does matter (61.8.8).

## Figures

![Survival by doubling block for five weight systems, and survival against growth-set share for capped primorial weights](figures/fig1_survival_by_block.png)

**Figure 1.** (a) Share of starts in each doubling block \(B_b=[2^b,2^{b+1})\), \(10\le b\le21\), whose orbit ends in a cycle other than \(\{0\}\), for five weight systems (Table 61.17). Each rate is flat across blocks. Geometric \(c\): \(W_i=c^i\); unit-gap \(c\): \(W_i=c^i/(c-1)\). (b) Capped primorial weights, \(6\le b\le21\): the survival rate (Table 61.9) against the share of the block in the growth set \(G=\{n:f(n)\ge n\}\) (Computation 61.3.4). The growth share falls; survival does not follow it. Every start below \(2^{22}\) is counted; the census was recomputed for the figure and matches the record's tables.

![Last values before the cycle, and survival of starts containing a prime pair by gap](figures/fig2_feeders_and_gaps.png)

**Figure 2.** Capped primorial weights, \(2\le n<2^{22}\). (a) The sixteen most frequent last values before an orbit enters a cycle, as shares of the 134,403 surviving starts that are not cycle members (Table 61.10), coloured by the cycle member they map to. Seven three-factor numbers with outer gap 16 map to 80 (Proposition 61.5.1). (b) Survival of starts in \([2^{20},2^{22})\) whose distinct prime factors include a pair with gap \(g\), for the 48 gaps \(g\le63\) with at least 200 such starts, with 95% Wilson intervals; the line is the overall rate, 3.204% (Computation 61.8.6). The largest \(|z|\) is 2.6. Eight of the 48 intervals miss the line, somewhat more than chance alone gives (the 48 values of \(z\) have standard deviation 1.2), so small effects of particular gaps are not ruled out. The figure's counts are recomputed and match `data/gap_spectrum_data.csv`.

## Contents

| File | What it holds |
|---|---|
| [`Base-Free-Kaprekar-Master-Record.md`](Base-Free-Kaprekar-Master-Record.md) | The master record: definitions, graded results (theorems with proofs, computations with ranges), tables, corrections, open problems and the computation record. The same material as Supplements 60–61. |
| [`data/gap_spectrum_exact.csv`](data/gap_spectrum_exact.csv) | For each gap \(g=1,\dots,200\): whether a three-factor number with outer gap \(g\) survives, how many of the 630 gap-\(g\) pair-power patterns survive, the fewest factors among survivors, and the surviving patterns with at most 6 factors (Computation 61.8.2). |
| [`data/gap_spectrum_data.csv`](data/gap_spectrum_data.csv) | For gaps \(g=1,\dots,63\) with at least 200 starts in \([2^{20},2^{22})\): survival of starts containing a gap-\(g\) prime pair, and of orbits passing one above 4,096 (Computations 61.8.6 and 61.8.8). |
| [`data/funnel_by_constant.json`](data/funnel_by_constant.json) | Entry values below 4,096 for five weight systems: sampled survival by block, permutation tests between blocks, and survival against two reference values (Computation 61.6.1). Keys: `primorial (held)` = capped primorial; `e^i`, `pi^i` = geometric; `e^i/(e-1)`, `pi^i/(pi-1)` = unit-gap geometric. |
| [`make_figures.py`](make_figures.py) | Recomputes the census below \(2^{22}\) under the five weight systems, checks it against the record's tables and the data file, and draws both figures. NumPy and Matplotlib; about 80 seconds and 2 GB of memory. |
| `figures/` | The two figures above (PNG). |

The three data files are byte-identical to the files written by the runs of 8 December 2026:

```
08442e861ec8a5e5357607e82ab57ae00b2366bfcabfab6867ddb8eee4c342da  data/gap_spectrum_exact.csv
c4abdf56716a8bb728d9907269e9e5c6bb46a8b535dd79ed7df420cbcef64051  data/gap_spectrum_data.csv
c1951c9adc940060ea3b3cb54b74945c266312c562262277a198ab6ed3250d7e  data/funnel_by_constant.json
```

## Status of the code

Supplement 60 is certified by [`scripts/kaprekar_collapse.py`](../../scripts/kaprekar_collapse.py) (standard library, 29 checks; `FULL=1` adds the recorded controls; `PLANT=1..3` must fail), which CI runs on every push. Supplement 61 has no certificate yet (Open 61.12(6)): its computations ran in interactive sessions on 7–9 December 2026, and §15 of the record gives ranges, methods and seeds. `make_figures.py` re-derives the figures' values from scratch and asserts them against the record, but it is not a certificate of the theorems.

The work began as a side question during the Kaggle Santa 2026 competition. This folder contains no competition code or data.
