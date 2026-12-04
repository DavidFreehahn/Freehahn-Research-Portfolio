# Prime-Triggered Flip Engine

One page (`index.html`) for the side project filed in Master 12, Supplements 58–59. Open it in any browser. It loads Tailwind CSS from its CDN and sends nothing else anywhere. The hosted copy is a private claude.ai artifact.

| View | What it does |
|---|---|
| Term flip | Walks $n=1,\dots,N$ from a start value, applying $+$, $-$, $\times$ or $\div$ by $n/B$, and flips the operation on steps chosen by a trigger (step $n$ prime; $n$ or $B$ prime; the reduced $n/B$ has a prime part). It plots the normal and flipped paths and lists every step in a ledger. In $+$ mode it checks the exact difference against the closed form $\Delta_N=-\tfrac1B\sum_{p\le N}p-B\sum_{p\le N}\tfrac1p$ (58.1(2)) in BigInt rationals. In $\times/\div$ mode the flip is the identity (58.1(1)). |
| State flip · PSL(2,Z) | The prime word of 58.2: $S:x\mapsto-1/x$ at a prime step, $T:x\mapsto x+1$ otherwise. Runs the walk with renormalisation and plots its residual against null models (block, global and mod-6-class shuffles of the gaps; Markov-1). Shows the growth against $2\sum\log(g-1)$, the adjacent-gap-pair table, and the first 40 gap steps in exact arithmetic. An exact check reruns the walk in BigInt. |

**Fixed against the original (Correction 59.0).** The Step Shift column showed the running total; values below $10^{-9}$ were rounded to 0; the symmetry note tested a float, not the exact difference; `1e3` crashed the parser; and $B$ was capped at 2000. All five are fixed, and $B$ now goes to 1,000,000.

**Status of what it shows.** The page is an explorer. The certified statements are in [`scripts/prime_word_psl2z.py`](../../scripts/prime_word_psl2z.py) (Supplement 58) and [`scripts/twin_box_variance.py`](../../scripts/twin_box_variance.py) (Supplement 59), and the walk's residual is graded there as local constellations, not new structure (59.1).
