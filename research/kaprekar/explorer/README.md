# Kaprekar Orbit Explorer

A single page that runs the base-free Kaprekar map with exact integer arithmetic in a browser: download [`kaprekar-orbit-explorer.html`](kaprekar-orbit-explorer.html) and open it. It draws each orbit as it climbs and falls, keeps live counts (endings, descent times, growth after growth, parity of growth points, the largest prime factor against the Dickman law) and exports every step and orbit as CSV and the counts as JSON.

| File | What it holds |
|---|---|
| [`kaprekar-orbit-explorer.html`](kaprekar-orbit-explorer.html) | The page, with the engine built in. |
| [`engine.js`](engine.js) | The engine: the map under capped primorial and binary weights, factoring (Miller–Rabin with bases 2 to 41, exact below 3.3 × 10²⁴, and Pollard–Brent), orbits and start generators. |
| [`test.js`](test.js), [`cases.json`](cases.json) | `node test.js`: the engine against `scripts/kaprekar_collapse.py` on 2,932 values up to 10²⁴ under both weight systems; exits non-zero on any mismatch. |
| [`rebuild.js`](rebuild.js) | `node rebuild.js MODE EXP WEIGHTS COUNT [SKIP] [SEED]`: reruns a run from its seed and prints the explorer's orbit rows, with steps to 0 and halving steps added. |

The results the explorer was used for are Supplement 62 of [Part 2](../../../docs/part-2/README.md) and §§3–5 of the [master record](../Base-Free-Kaprekar-Master-Record.md); the data files are in [`../data/`](../data/).

## Kaprekar Lab

[`kaprekar-lab.html`](kaprekar-lab.html) is a second page, for the shifted maps of Definition 60.1(2): download it and open it. It shows each step's arithmetic, the orbit, and the end cycle of every start from 2 to 10,001. Mode 1 uses the primorial weights held at 29#, with no shift, an initial shift (iterate f from n + c) or an iterated shift (x → f(x + c)), c = 1 to 12. The iterated shift is applied at 0 and 1 too, so 0 is an end only when f(c) = 0. Mode 2, a variant that places primes of prime index first, is not part of the record and has no shift.

| File | What it holds |
|---|---|
| [`kaprekar-lab.html`](kaprekar-lab.html) | The page, with its engine built in. |
| [`lab-test.js`](lab-test.js) | `node lab-test.js`: runs the page's own engine against the certificate's values: single steps to 10²⁴, every end cycle from n = 2..2000 for c = 0..12 under both shifts, the table of Refuted 60.5.3, and the four points of Correction 60.5.5. Exits non-zero on any mismatch. |
| [`lab-cases.json`](lab-cases.json), [`make_lab_cases.py`](make_lab_cases.py) | The end-cycle counts, and the program that computes them with the functions of `scripts/kaprekar_collapse.py`. |
