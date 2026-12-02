# Self-dual codes of length 12 over F₇ (exploration for Master 12, Supplement 41)

These scripts found the 64 classes of self-dual [12,6] codes over F₇, up to signed permutations, and the 8 twisted Hermitian Leech lattices among the 128 lattices Λ(D₁₂±, C). They use numpy, networkx and pynauty (`pip install pynauty` may need a virtual environment with a current setuptools). The certificate is [`scripts/twisted_structures.py`](../../../scripts/twisted_structures.py): standard library only, in CI. It re-derives every automorphism group by backtracking and checks completeness with the mass formula.

| Script | Does |
|---|---|
| `codes.py` | Random self-dual codes (uniform: random isotropic vectors one at a time); the word set used for equivalence |
| `nc.py` | A coloured graph for each code (pairs of coordinate nodes ±, word nodes, edge-colour nodes); canonical certificate and automorphism group via nauty |
| `run12.py` | Uniform sampling: about 5500 codes gave 62 classes and left mass 1159/580608 |
| `sym12.py` | Codes invariant under chosen signed permutations of orders 2–12; found the last two classes (\|Aut\| = 82944 and 504) and closed the mass |
| `roots.py` | The root test of Proposition 41.2: norm-7 and root-type norm-14 vectors of D₁₂± reduced mod 7, against each code |
| `codes64.json` | The 64 classes (generator rows, \|Aut\|, weight distribution) |
| `twist9_centralizer.py` | Supplement 49.2: the centralizer of a twist of no. 9, built as the automorphism group of the Paley code (order 480, derived subgroup 2 × A₅, quotient by ±1 with the element orders of 2 × S₅). Standard library; run from the repository root; log `twist9_centralizer.out` |

```bash
python3 run12.py 1 300 && python3 sym12.py 5 8 && python3 roots.py
```
