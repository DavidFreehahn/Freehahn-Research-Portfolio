# Brocard–Pell: independent cross-check

`crosscheck_sympy.py` recomputes the numbers of Master 12, Supplement 43 with SymPy (1.14.0), using none of the
routines of `scripts/brocard_audit.py`: square-free parts from `core`, periods from `continued_fraction_periodic`,
Pell units from `diop_DN`, valuations from `multiplicity`, Legendre symbols from `jacobi_symbol`. It compares them
with the values printed in the record and exits 0 iff all agree. CI runs it after the certificate.

```bash
pip install sympy==1.14.0
python3 research/brocard/crosscheck_sympy.py      # about 1.5 minutes
```

It checks finite ranges. The general statements are proved in Supplement 43; its ledger (43.14) says which is which.

## Supplements 46 and 48: independent recomputation (Review 48.6)

`audit_46_48.py` recomputes the numbers of Theorem 46.3 and Computation 48.2 using none of the routines of
`scripts/brocard_j.py` or `scripts/brocard_ledger.py`:

- the class sums of 46.3 come from the even divisors of p ± 1, with mpmath logarithms;
- the parity scan of every n ≤ 10^7 is done in fixed-point integers, with an explicit rounding bound;
- the sign (K_n/p) comes from the unit part n!/p^ν mod p, with no K_n and no digit formula.

It exits 0 iff all checks agree with the record. CI runs the quick form.

```bash
pip install mpmath numpy
python3 research/brocard/audit_46_48.py           # the CI run, under a minute
python3 research/brocard/audit_46_48.py --full    # every n to 10^7, the sign scan to 3*10^4 (about 4 minutes)
```

The log of the full run is `audit_46_48_full.out`.

## Open 17.6 and Brocard: one divisor-counting model (Logged 49.1)

`square_distance_model.py` asks when lcm(1..n), or n!, has a divisor close enough to its square root. For lcm(1..n),
that is the question of Open 17.6 (is the distance to the next square a square?); for n! it is Brocard. It computes the
actual hits for Open 17.6 up to n = 4000 and compares them with a Gaussian model of the divisors. Standard library, a few
seconds; log `square_distance_model.out`. It is a heuristic, not a proof.

## Review 49.6: two exact checks

`review_49_6_checks.py` enumerates the ring maps Z[sqrt(n!)] -> Z/5040Z (n >= 7) and the square roots of 1 modulo 5040
(Proposition 49.7), and generates W(F4) from its simple reflections to count its linear characters and classes against
(Z/5040Z)^x (Remark 49.8). Standard library, under a minute; log `review_49_6_checks.out`.
