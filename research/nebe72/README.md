# Wilson's Leech lattice in the Hentschel–Nebe classification (exploration)

These scripts found the results of Master 12, Supplement 28. They use numpy for speed. The certificate is [`scripts/nebe72_counts.py`](../../scripts/nebe72_counts.py), which uses the standard library only and runs in CI.

| Script | Does | Time |
|---|---|---|
| `build_lambda.py` | Builds Wilson's $\Lambda_{\mathbb O}$ (24 × 24 basis, Gram matrix of determinant 1), its 196560 minimal vectors, and $R_s$ on it; writes `lam.npz` | ~1 min |
| `count6.py` | Counts the norm-6 vectors of $P_b\otimes_{\mathbb Z[\alpha]}(\Lambda_{\mathbb O},A)$ by classes mod $\Lambda A$ and $\Lambda\bar A$: **1008000** for $A=R_s$ | < 1 s |
| `search_slot_structures.py` | Tries left or right multiplication by each of the 128 octonions $t=\tfrac12(-1\pm i_0\pm\cdots\pm i_6)$, chosen separately in each slot. Keeps the slot-triples that preserve $\Lambda_{\mathbb O}$ and counts norm-6 vectors for each | ~3 min |
| `crosscheck_labels.py` | Checks the class labels against direct membership tests, both ways | < 1 s |

**Search result.** All 256 one-slot operators preserve $E_8$. Of the $256^3$ slot-triples, 1026 preserve $\Lambda_{\mathbb O}$:

- 2 give 1008000 norm-6 vectors (Hermitian Leech structure no. 8, which includes $R_s$ in every slot);
- 1024 give 612864 (structure no. 7, which includes $L_s$ in every slot).

None gives 0, so none is the extremal structure no. 1 (Nebe 2010, Table 1).

**Structure no. 1 (Supplement 29).** It is reached by keeping $x\mapsto xs$ fixed and walking through the $s$-stable even unimodular lattices by Kneser 2-neighbours. At a lattice with roots, the step is chosen over $\mathbb F_2$ to kill every root at once. The walk reproduces all nine rows of Nebe's Table 1 and finds structure no. 1 four steps from Wilson's lattice. Two octonion triples then describe that lattice: $\Lambda'=\lbrace x\in\Lambda_{\mathbb O}:\langle x,y_1\rangle,\langle x,y_2\rangle\in\mathbb Z\rbrace+\mathbb Zy_1+\mathbb Zy_2$. Wilson's rule applied to $\Lambda'$ is Nebe's extremal lattice. Certificate: [`scripts/nebe72_extremal.py`](../../scripts/nebe72_extremal.py).

| Folder / script | Does |
|---|---|
| `walk/build_lambda.py`, `walk/count6.py` | Wilson's lattice and the norm-6 counter (the same files as above) |
| `walk/walk.py`, `walk/walk_target.py` | $s$-stable 2-neighbours; root-killing steps |
| `walk/two_step.py`, `walk/four_step.py` | Samples Leech lattices at distance 2, 4 or 6 from $\Lambda_{\mathbb O}$ and classifies them (`python3 four_step.py SEED N 2`) |
| `walk/ucode.py`, `walk/usearch.py` | Lattices between $2L^3$ and $L^3$ from subspaces $U\subset(L/Ls)^3$ (nos. 2, 4/5, 6, 7, 8, 9; never no. 1, by Corollary 29.2) |
| `walk/analyse.py`, `walk/quot.py`, `walk/twovec.py`, `walk/pretty.py` | Position of the structure-1 lattice relative to $\Lambda_{\mathbb O}$; the two generating triples |
| `lambda_prime_frames.py` | Rebuilds $\mathrm{SL}_2(25)=\mathrm{Aut}_{\mathbb Z[\alpha]}(\Lambda',R_s)$ and its twisted coset $\sigma'\thinspace\mathrm{SL}_2(25)$ from the generators certified in [`scripts/co1_maximal.py`](../../scripts/co1_maximal.py), and prints all 21 frame shapes against the $\mathrm{Co}_0$ table: Monster classes 10B, 13B, 26B are new relative to Supplement 38 (Master 12, Computation 39.5; ~6 s) |
| `l2_25_cosets.py` | Outer-coset order statistics of $\mathrm{PGL}_2(25)$, $\mathrm{P\Sigma L}_2(25)$ and $L_2(25).2_3$; only $\mathrm{P\Sigma L}_2(25)$ matches the image of $\sigma'\thinspace\mathrm{SL}_2(25)$ in $\mathrm{Co}_1$ (Computation 39.5; standard library, ~5 s) |
| `code_auts.py` | Full signed automorphism groups of the three $\mathbb F_7$ codes of Supplement 40: 120 (binary icosahedral), 144, 480 (several minutes) |
| `icosian/` | The icosian ring as $E_8$ and the icosian Turyn construction: run `shells.py`, `hsearch.py`, `leech_ico.py` in order (480 polarising $h$, all giving Leech) |

**Next for us (Open 29.5).** A more symmetric $\Lambda'$ that shows the $\mathrm{SL}_2(25)$ symmetry, and $W$ applied once more, in rank 216.

```bash
pip install numpy fpylll cysignals
python3 build_lambda.py && python3 count6.py
python3 search_slot_structures.py && python3 crosscheck_labels.py
```
