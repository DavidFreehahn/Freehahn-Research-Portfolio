# Kaprekar Orbit Explorer

A single page that runs the base-free Kaprekar map with exact integer arithmetic in a browser: download [`kaprekar-orbit-explorer.html`](kaprekar-orbit-explorer.html) and open it. It draws each orbit as it climbs and falls, keeps live counts (endings, descent times, growth after growth, parity of growth points, the largest prime factor against the Dickman law) and exports every step and orbit as CSV and the counts as JSON.

| File | What it holds |
|---|---|
| [`kaprekar-orbit-explorer.html`](kaprekar-orbit-explorer.html) | The page, with the engine built in. |
| [`engine.js`](engine.js) | The engine: the map under capped primorial and binary weights, factoring (Miller–Rabin with bases 2 to 41, exact below 3.3 × 10²⁴, and Pollard–Brent), orbits and start generators. |
| [`test.js`](test.js), [`cases.json`](cases.json) | `node test.js`: the engine against `scripts/kaprekar_collapse.py` on 2,932 values up to 10²⁴ under both weight systems; exits non-zero on any mismatch. |
| [`rebuild.js`](rebuild.js) | `node rebuild.js MODE EXP WEIGHTS COUNT [SKIP] [SEED]`: reruns a run from its seed and prints the explorer's orbit rows, with steps to 0 and halving steps added. |

The results it was used for are Supplement 62 of [Part 2](../../../docs/part-2/README.md) and §§3–5 of the [master record](../Base-Free-Kaprekar-Master-Record.md); the data files are in [`../data/`](../data/).
