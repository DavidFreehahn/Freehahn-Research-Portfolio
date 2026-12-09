# Figures

The figures on the landing page, and the programs that draw them. Each program recomputes every number it draws by a route separate from the certificate that proves it (for example, the octavian unit orders from the inner products of the $E_8$ roots, or the prime constellations from a fresh sieve), asserts each one against the record, and exits 1 on any mismatch. A number that only a certificate can give, such as the norm-6 count of a rank-72 lattice, is read from that certificate's recorded run in [`docs/verification/`](../docs/verification/) and labelled as such in the caption.

| Program | Draws | Needs | Time |
|---|---|---|---|
| [`make_highlights.py`](make_highlights.py) | `highlights/`: Brocard periods and the searched range; $E_8$ from the octavian units in 3D, with a rotating GIF; the eigenvalues of the order-7 index shift | NumPy, Matplotlib, Pillow | about 10 s |
| [`make_latest.py`](make_latest.py) | `latest/`: the Hurwitz units in three frames, with a GIF of $W$ acting; the two $N=16$ Adinkras; the prime word and Hardy–Littlewood; the twin variance law; the 71/127 lock | NumPy, Matplotlib, Pillow | about 20 s (a sieve to $10^8$) |

```
python3 figures/make_highlights.py
python3 figures/make_latest.py
```

The 3D pictures and animations are projections of objects in 4, 8 or 24 dimensions. They show structure, not proofs.
