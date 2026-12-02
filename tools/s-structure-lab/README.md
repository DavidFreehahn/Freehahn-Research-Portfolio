# s-Structure Lab

One self-contained page (`index.html`) for the octonion and lattice work of Master 12, Supplements 26–36. Open it in any browser: nothing is installed and nothing is sent anywhere. The hosted copy is a private claude.ai artifact.

All arithmetic is exact: BigInt rationals for typed octonions, and integers for lattice work. The heavy jobs run in a Web Worker.

| Tab | What it does |
|---|---|
| Multiply | Wilson's table (i_t i_{t+1} = i_{t+3}), with expressions in `1, i0…i6, s, sb, t, tb`. Shows products, commutators and associators with t. Tests membership in L, 2L, D8, Lt, Lt̄, tL and t̄L. The multiplier t is picked on a Fano plane whose arrows show the table. |
| Left & right | Supplement 36 for any of the 128 elements t = ½(−1 ± i₀ ± ⋯ ± i₆). Covers the four products and the split 7x = y + z with D = L_t − R_t (D³ = −7D, y ∈ ℤ2 + ℤt, z ∈ A₆). Also: the 240-root census, mod-2L intersections, the theta counts of Λ₊ and Λ₋, and a table of all 128 multipliers. |
| Code map | Supplement 27's Λ(C) for every binary code of length 1–4. Gives theta counts to N = 6 from the label classes of L/2L, plus root systems from explicit roots. A vector checker tests a typed vector against any code, including Wilson's rule and the same-bar rule. |
| Structures | Any slot-wise operator, built from left or right multiplication by some t in each slot, on Λ_O or on Λ′ (Theorem 29.4). It tests preservation, A² + A + 2 = 0 and the Hermitian property. It counts the norm-6 vectors of Γ(A) = P_b ⊗ (Λ, A) and names the row in Nebe's Table 1, with per-class contributions. A scan finds every one of the 256³ operators that preserves the lattice, then names each structure. |
| Checks | Twenty in-browser recomputations of certified statements: the table, shells, 36.1–36.5, 26.8, 27.4–27.5, 28.1–28.4, 29.2, 35.6 and 36.7. All pass; the full run takes about 40 seconds. |

The two 24 × 24 Leech bases are the ones certified in `scripts/lab_observations.py` (Supplement 30), copied from the Freehahn Lab.

**Sources** are in `src/`. Rebuild with `python3 tools/s-structure-lab/src/build.py`. Test the arithmetic with `node tools/s-structure-lab/src/test_core.js` (about 40 s). It reproduces 196560, 1008000 / 612864 / 0, and the 1026 operators of 28.4 (2 → no. 8, 1024 → no. 7).

**Status of what it shows.** The page recomputes certified results. Anything new it reveals is a lab observation until a `scripts/` certificate is written and the result is entered in Master 12.
