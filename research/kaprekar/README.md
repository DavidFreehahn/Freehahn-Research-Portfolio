# Base-free Kaprekar map on prime factors

Kaprekar's routine (sort the digits descending, subtract them sorted ascending, repeat) depends on a base. This module replaces the digits by the prime factors of $n$, which no base can change, and gives the places weights $W_0<W_1<\cdots$ in the role of a base's place values. A prime $p$ is read as $(1,p)$. With prime factors $a_1\le\dots\le a_k$,

$$
f_W(n)=\mathrm{rd}\Bigl|\sum_{j=1}^{\lfloor k/2\rfloor}\bigl(a_{k+1-j}-a_j\bigr)\bigl(W_{k-j}-W_{j-1}\bigr)\Bigr| .
$$

The graded statements are Supplements 60, 61, 62 and 63 of [Part 2](../../docs/part-2/README.md). This folder holds the standalone master record, its data files, the figures of the landing page and the program that draws them, the [Kaprekar Orbit Explorer](explorer/), a page that runs the map live in a browser, and the [Shift Perturbation Lab](shift-lab/) of Supplement 60, as supplied and as fixed (Supplement 63.5).

## Results

- **Collapse criterion** (Theorem 60.4.1). $f(n)<n$ for every $n\ge2$, so every orbit reaches 0, exactly when $W_1-W_0\le1$ and $W_{m-1}-W_0\le2^{m-1}$ for every $m\ge3$. Binary weights sit on the boundary; primorial weights pass at primes and fail at three and four factors.
- **The growth set has density 0** (Theorems 61.2.5, 61.2.8, 61.2.9). Under primorial weights capped at 29#, every $n$ with $f(n)\ge n$ has cofactor $n/P(n)<64{,}463{,}596{,}641$ and at most 36 prime factors; for three to five factors the growth set is described exactly.
- **Two cycles** (Computation 61.3.1). Below $2^{24}$ the only cycles other than $\lbrace0\rbrace$ are $Z(80)=(80,627)$ and $Z(1900)=(1900,3637,3636,20719,20718,33321)$; 3.2033% of starts end in one of them, and the rate in each doubling block from $2^{12}$ to $2^{22}$ lies between 3.09% and 3.25% (whether it converges is Open 61.12(2)).
- **Parity and descent to $2^{25}$** (Proposition 62.1.1, Lemma 62.1.3, Computation 62.3.1). $f(n)$ has the parity of $a_k-a_1$, so the cycles alternate odd and even and have even length, and the least member of any cycle is a growth point. Every start below $2^{25}$ ends in 0, $Z(80)$ or $Z(1900)$.
- **The family $4P$** (Proposition 62.1.4, Computation 62.3.2). $f(4P)=5(P-2)$, and the orbit is back below $4P$ at the next step whenever $P-2$ has at most three prime factors. Among 381,155 starts at 25 digits, 98.66% are below $4P$ after two steps, and 3.200% end in a cycle, against 3.2033% below $2^{24}$.
- **A step is the largest prime factor times a fading weight** (Identity 62.3.4, Computations 62.3.5–62.3.6). $f(n)=D_1P(n)+R(m)$ exactly, so $\log f(n)/\log n$ is Dickman's $\log P(n)/\log n$ plus $\log D_1/\log n$, which fades as $n$ grows. Growth rarely follows growth (2.3% against 16.8%), because growth points are mostly even and their images odd; growth can still return one step later, so a two-step contraction at growth points is refuted (62.3.7).
- **Binary weights to $10^{24}$** (Computations 62.4.1–62.4.2). The mean number of steps to 0 grows like $\ln\ln n$, from 8.47 at $10^6$ to 11.86 at $10^{24}$; halving never took more than 3 steps in 61,047 sampled starts.
- **Halving in at most five steps** (Theorem 63.2.1). Under binary weights, $2f^5(n)\le n$ for every $n\ge2$, and five steps are needed for 46 starts below $2^{22}$, the least 36,997. The proof uses the parity rule, the drop of an odd composite below a third of itself, and a bound of $0.6714$ on the ratio $f(x)/x$ when $x$ is even and $f(x)$ prime.
- **Descent to $2^{28}$** (Computation 63.4.1). Every start below $2^{28}$ ends in 0, $Z(80)$ or $Z(1900)$.
- **The shifted map keeps other cycles** (Refuted 63.1.1). Under weights with $W_1-W_0=1$ that meet the collapse criterion, $x\mapsto f(x+c)$ has the fixed points $p-1$ for $c=1$ and the cycle $(3,6)$ for $c=4$.
- **Gap-$g$ pair powers** (Theorem 61.8.1, Corollaries 61.8.3 and 61.8.5). The image of $p^r(p+g)^s$ does not depend on $p$. For every twin pair, $p^4(p+2)^5$ and $p^5(p+2)^4$ never reach 0; for 16 gaps $g\le200$ every pair power reaches 0.
- **Prime pairs barely move survival** (Computation 61.8.6). For starts in $[2^{20},2^{22})$ containing a prime pair of gap $g\le63$, no gap moves survival by 3 standard errors from the overall rate. Whether an orbit later passes through such a pair does matter (61.8.8).

## Figures

![Survival by doubling block for five weight systems, and survival against growth-set share for capped primorial weights](figures/fig1_survival_by_block.png)

**Figure 1.** (a) Share of starts in each doubling block $B_b=[2^b,2^{b+1})$, $10\le b\le21$, whose orbit ends in a cycle other than $\lbrace0\rbrace$, for five weight systems (Table 61.17). Each rate is flat across blocks. Geometric $c$: $W_i=c^i$; unit-gap $c$: $W_i=c^i/(c-1)$. (b) Capped primorial weights, $6\le b\le21$: the survival rate (Table 61.9) against the share of the block in the growth set $G=\lbrace n:f(n)\ge n\rbrace$ (Computation 61.3.4). The growth share falls; survival does not follow it. Every start below $2^{22}$ is counted; the census was recomputed for the figure and matches the record's tables.

![Last values before the cycle, and survival of starts containing a prime pair by gap](figures/fig2_feeders_and_gaps.png)

**Figure 2.** Capped primorial weights, $2\le n<2^{22}$. (a) The sixteen most frequent last values before an orbit enters a cycle, as shares of the 134,403 surviving starts that are not cycle members (Table 61.10), coloured by the cycle member they map to. Seven three-factor numbers with outer gap 16 map to 80 (Proposition 61.5.1). (b) Survival of starts in $[2^{20},2^{22})$ whose distinct prime factors include a pair with gap $g$, for the 48 gaps $g\le63$ with at least 200 such starts, with 95% Wilson intervals; the line is the overall rate, 3.204% (Computation 61.8.6). The largest $|z|$ is 2.6. Eight of the 48 intervals miss the line, somewhat more than chance alone gives (the 48 values of $z$ have standard deviation 1.2), so small effects of particular gaps are not ruled out. The figure's counts are recomputed and match `data/gap_spectrum_data.csv`.

## Contents

| File | What it holds |
|---|---|
| [`Base-Free-Kaprekar-Master-Record.md`](Base-Free-Kaprekar-Master-Record.md) | The master record: definitions, graded results (theorems with proofs, computations with ranges), tables, corrections, open problems and the computation record. The same material as Supplements 60–62. |
| [`data/gap_spectrum_exact.csv`](data/gap_spectrum_exact.csv) | For each gap $g=1,\dots,200$: whether a three-factor number with outer gap $g$ survives, how many of the 630 gap-$g$ pair-power patterns survive, the fewest factors among survivors, and the surviving patterns with at most 6 factors (Computation 61.8.2). |
| [`data/gap_spectrum_data.csv`](data/gap_spectrum_data.csv) | For gaps $g=1,\dots,63$ with at least 200 starts in $[2^{20},2^{22})$: survival of starts containing a gap-$g$ prime pair, and of orbits passing one above 4,096 (Computations 61.8.6 and 61.8.8). |
| [`data/funnel_by_constant.json`](data/funnel_by_constant.json) | Entry values below 4,096 for five weight systems: sampled survival by block, permutation tests between blocks, and survival against two reference values (Computation 61.6.1). Keys: `primorial (held)` = capped primorial; `e^i`, `pi^i` = geometric; `e^i/(e-1)`, `pi^i/(pi-1)` = unit-gap geometric. |
| [`data/descent_2p24_2p25.json`](data/descent_2p24_2p25.json) | Every start in $[2^{24},2^{25})$: steps until the orbit first drops below its start (histogram), the longest descents, the largest climbs and the largest value reached (Computation 62.3.1). |
| [`data/descent_2p25_2p26.json`](data/descent_2p25_2p26.json), [`data/descent_2p26_2p27.json`](data/descent_2p26_2p27.json), [`data/descent_2p27_2p28.json`](data/descent_2p27_2p28.json) | Every start in $[2^{25},2^{28})$, one doubling range per file: starts, members of the growth set, steps until the orbit first drops below its start (histogram), the start needing most steps, and the largest value met (Computation 63.4.1; written by [`scripts/kaprekar_descent.py`](../../scripts/kaprekar_descent.py), seed 2026). |
| [`data/explorer_run_4p_summary.json`](data/explorer_run_4p_summary.json) | The explorer's summary of the run of 9 December 2026: 3,577 random starts near $10^{12}$, then 381,155 starts $4P$ at 25 digits (seed 1209). Endings, descent times, growth after growth, parity of growth points, odd growth cofactors, shrink exponents (Computations 62.3.2, 62.3.6). |
| [`data/explorer_run_binary_summary.json`](data/explorer_run_binary_summary.json) | The explorer's summary of the binary-weight run: 51,047 random starts near $10^{24}$ (seed 1209). |
| [`data/binary_collapse_samples.csv`](data/binary_collapse_samples.csv) | Binary weights: steps to 0 and halving steps for 61,047 starts, 2,000 in each of $[10^e,2\cdot10^e)$ for $e=6,9,12,16,20$ and the 51,047 of the run near $10^{24}$ (Computations 62.4.1–62.4.2). Columns `size_exp`, `start`, `steps_to_0`, `halving_steps`. |
| [`data/random_1e24_primorial.csv`](data/random_1e24_primorial.csv) | Capped primorial weights on the first 3,000 starts of the binary run: steps to 0, ending, number of growth steps, and whether the orbit reaches its start again (Computation 62.3.3). |
| [`data/kaprekar_dyadic_blocks.csv`](data/kaprekar_dyadic_blocks.csv) | For blocks $b=1,\dots,23$: survival and growth-set share under capped primorial weights; largest number of steps to 0, where it occurs, and halving steps under binary weights (Computations 61.3.2, 61.3.4, 61.4.1, 61.4.2; named in 61.13 as a session file). |
| [`explorer/`](explorer/) | The Kaprekar Orbit Explorer and its engine; see below. |
| [`shift-lab/`](shift-lab/) | The Shift Perturbation Lab audited in Correction 60.5.5, as supplied on 27 December 2026, its fixed copy, the script that builds the fix from the original, and `test.js`, which checks the fixed page against the Supplement 60 census (Supplement 63.5). |
| [`make_figures.py`](make_figures.py) | Recomputes the census below $2^{22}$ under the five weight systems, checks it against the record's tables and the data file, and draws both figures. NumPy and Matplotlib; about 80 seconds and 2 GB of memory. |
| `figures/` | The two figures above (PNG). |

The first three data files are byte-identical to the files written by the runs of 8 December 2026, the others to those of 9 December 2026:

```
08442e861ec8a5e5357607e82ab57ae00b2366bfcabfab6867ddb8eee4c342da  data/gap_spectrum_exact.csv
c4abdf56716a8bb728d9907269e9e5c6bb46a8b535dd79ed7df420cbcef64051  data/gap_spectrum_data.csv
c1951c9adc940060ea3b3cb54b74945c266312c562262277a198ab6ed3250d7e  data/funnel_by_constant.json
b4469dee5455d9a001e55508bc164f72534932e338860751cf3ae9eed2620836  data/descent_2p24_2p25.json
40af266ef7cfd161bf96469a1f1e2938662147f5282cb11b9b7bb2dd2293c3f3  data/explorer_run_4p_summary.json
6c12b16ec6d5aebc8a93802e5848fc58f75f5501f8b7e7d142aafeb4de294c5e  data/explorer_run_binary_summary.json
a13b3f4d7cc5a71c861ef4e9c70e35ab3c7e44af50e3ddd5c5a230355ae544ea  data/binary_collapse_samples.csv
dc541e09930251faeb9a307ef28537ca0be620cc04a7f64f098a738c8d30afb9  data/random_1e24_primorial.csv
```

`data/kaprekar_dyadic_blocks.csv` was added on 26 December 2026 from the owner's copy of the session file:

```
3aa4d185d7ca51958eb5b6bc2ab78d78f7309fe921c5b41a7201cccda6b31c49  data/kaprekar_dyadic_blocks.csv
```

## The Kaprekar Orbit Explorer

[`explorer/kaprekar-orbit-explorer.html`](explorer/kaprekar-orbit-explorer.html) is a single page: download it and open it in a browser. It runs the map with exact integer arithmetic, draws each orbit as it climbs and falls, and counts as it goes: endings, steps to drop below the start and to reach 0, growth after growth, the parity of growth points with their odd cofactors, and the largest prime factor of every value against the Dickman law. Starts can be random at a chosen size, the family $4P$, a range or one value, under capped primorial or binary weights, with a seed. It exports every step and every orbit as CSV and the counts as JSON; past 250,000 steps or 400,000 orbits the CSV files keep whole orbits sampled evenly across the run, and the summary always covers every orbit.

| File | What it holds |
|---|---|
| [`explorer/engine.js`](explorer/engine.js) | The engine the page runs: the map, factoring (trial division, Miller–Rabin with bases 2 to 41, exact below $3.3\times10^{24}$, and Pollard–Brent), orbits and the start generators. |
| [`explorer/test.js`](explorer/test.js), [`explorer/cases.json`](explorer/cases.json) | `node test.js` checks the engine against `kaprekar_collapse.py` on 2,932 values up to $10^{24}$, under both weight systems (0 mismatches). |
| [`explorer/rebuild.js`](explorer/rebuild.js) | `node rebuild.js MODE EXP WEIGHTS COUNT [SKIP] [SEED]` reruns a run from its seed and prints the explorer's orbit rows, with steps to 0 and halving steps added. The runs of 9 December 2026 rebuild row for row. |
| [`explorer/run_stats.js`](explorer/run_stats.js) | `node run_stats.js FROM TO [steps]` replays any block of the $4P$ run and prints its counts; `RUNS=1 python3 scripts/kaprekar_orbits.py` uses it. |

The same folder holds the [Kaprekar Lab](explorer/kaprekar-lab.html), a page for the shifted maps $x\mapsto f(x+c)$ of Definition 60.1(2), which follows them through 0 and 1. Its test is described in the [explorer's README](explorer/README.md#kaprekar-lab).

## Status of the code

Supplement 60 is certified by [`scripts/kaprekar_collapse.py`](../../scripts/kaprekar_collapse.py) (standard library, 29 checks; `FULL=1` adds the recorded controls; `PLANT=1..3` must fail), which CI runs on every push. Supplements 61 and 62 are certified by [`scripts/kaprekar_orbits.py`](../../scripts/kaprekar_orbits.py) (standard library, 140 checks; `FULL=1`, as CI runs it, follows every start below $2^{25}$; `RUNS=1` replays the runs at 25 digits with Node.js; `PLANT=1..3` must fail), which also lists the recorded figures that do not reproduce and the claims it cannot check. Their original computations ran in interactive sessions and in the explorer on 7–9 December 2026, and §15 of the record gives ranges, methods and seeds. `make_figures.py` re-derives the figures' values from scratch and asserts them against the record, but it is not a certificate of the theorems.

The work began as a side question during the Kaggle Santa 2026 competition. This folder contains no competition code or data.
