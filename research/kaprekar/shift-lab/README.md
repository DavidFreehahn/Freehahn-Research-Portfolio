# Shift Perturbation Lab

The page that Supplement 60 audits (Correction 60.5.5): the `+1 to +12 Additive Shift Perturbation Lab`, which runs the base-free Kaprekar map on prime factors under three weight engines, with an initial shift ($n+c$, then $f$) or an iterated shift ($x\mapsto f(x+c)$). Supplement 63.5 closes Open 60.7(1) by fixing it.

| File | What it is |
|---|---|
| [`shift-perturbation-lab-original.html`](shift-perturbation-lab-original.html) | The page as supplied by D. F. on 27 December 2026 (the file attached on 7 December, unchanged; SHA-256 `ca90080ee747ee47c6805bd9e3952d2e5d1801c342e39af3e9df7f150d97e541`). |
| [`shift-perturbation-lab-fixed.html`](shift-perturbation-lab-fixed.html) | The fixed page: exact BigInt arithmetic (Miller–Rabin with bases 2 to 41, Pollard–Brent), the iterated mode followed through 0 and 1, every orbit followed to a repeated value with a 10,000-step cap shown as Unresolved, the zeta engines evaluated exactly, and a benchmark with the record's three outcomes (0 fixed, cycle through 0, avoids 0). |
| [`make_fixed_lab.py`](make_fixed_lab.py) | Builds the fixed page from the original by exact text replacements, so every change can be read in one place: `python3 make_fixed_lab.py shift-perturbation-lab-original.html shift-perturbation-lab-fixed.html` reproduces the committed file byte for byte. |
| [`test.js`](test.js) | Runs the page's own engine under Node.js: the iterated census for $n=2,\dots,2000$ and $c=0,\dots,12$ against `FULL=1 python3 scripts/kaprekar_collapse.py`, row by row, and the recorded Standard Zeta figures of the same certificate. 16 checks, about 5 seconds; run in CI. `node test.js shift-perturbation-lab-original.html` shows the original's faults (13 checks fail). |

Open the fixed page in a browser; it needs no server. Tailwind's styles load from its CDN.
