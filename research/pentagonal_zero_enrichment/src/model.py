"""
model.py
========
Freehahn Coefficient Model for Riemann Zero Anomaly Detection.

THEORETICAL BACKGROUND
-----------------------
The Freehahn model proposes that nontrivial Riemann zeros t_n can be
approximated by a half-integer multiplier structure:

    t_n ≈ c_k * m_k

where c_k belongs to a specific set of coefficients derived from a base
sequence shifted by a rational constant, and m_k is a half-integer
(element of {1/2, 1, 3/2, 2, ...} = {j/2 : j in Z^+}).

The standard coefficient set is:
    base       = [3, 5, 7, 9, 11, 13, 15, 17, 19]
    shift      = 3/5
    coefficients_standard = [b + 3/5 for b in base]
                           = [3.6, 5.6, 7.6, 9.6, 11.6, 13.6, 15.6, 17.6, 19.6]

The anomaly coefficient is:
    coefficient_anomaly = 11 + 9/10 = 11.9

A zero t_n is classified as an "anomaly" if the closest-fit coefficient
is coefficient_anomaly (11.9) and the best-fit residual error exceeds a
caller-supplied threshold — indicating that the standard coefficients
fail to adequately describe the zero.

ASSUMPTIONS
-----------
1. The half-integer multiplier grid is dense enough to approximate any
   real number to within a finite error.
2. The "anomaly" label is a statistical marker, not a proof of deviation
   from the Riemann Hypothesis.
3. Classification depends on the error threshold; results are threshold-
   sensitive and should be interpreted with appropriate caution.
4. The model is exploratory / heuristic. Peer-reviewed validation has
   not been performed.

NULL HYPOTHESIS (for downstream enrichment test):
    "Anomaly zero indices are uniformly distributed among {1, ..., N}."

Usage:
    from src.model import predictor, classify_anomalies, COEFFICIENTS_STANDARD

    zeros = [14.1347, 21.0220, 25.0109]
    for i, t in enumerate(zeros):
        result = predictor(i + 1, t)
        print(result)
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Coefficient definitions
# ---------------------------------------------------------------------------

_BASE: List[int] = [3, 5, 7, 9, 11, 13, 15, 17, 19]
_SHIFT: float = 3 / 5           # 0.6
_ANOMALY_SHIFT: float = 9 / 10  # 0.9

COEFFICIENTS_STANDARD: List[float] = [b + _SHIFT for b in _BASE]
"""Standard Freehahn coefficients: [3.6, 5.6, 7.6, ..., 19.6]"""

COEFFICIENT_ANOMALY: float = 11 + _ANOMALY_SHIFT  # 11.9
"""Anomaly coefficient: 11.9  (11 + 9/10)"""

# Half-integer search range: test m in {0.5, 1.0, 1.5, ..., MAX_M}
_MAX_MULTIPLIER: float = 500.0
_HALF_INTEGER_STEP: float = 0.5


# ---------------------------------------------------------------------------
# Data container
# ---------------------------------------------------------------------------


@dataclass
class PredictorResult:
    """Full diagnostic output for one Riemann zero.

    Attributes:
        zero_index:         1-based index of the zero (t_1 = 14.1347...).
        t_value:            Imaginary part of the zero.
        best_coefficient:   The coefficient c_k that minimises |t - c*m|.
        best_multiplier:    The half-integer m that minimises |t - c*m|.
        best_error:         Absolute residual |t - best_coefficient * best_multiplier|.
        relative_error:     best_error / t_value.
        is_anomaly_coeff:   True if best_coefficient == COEFFICIENT_ANOMALY (11.9).
        all_fits:           Top-3 (coefficient, multiplier, error) triples, sorted
                            by ascending error.
    """

    zero_index: int
    t_value: float
    best_coefficient: float
    best_multiplier: float
    best_error: float
    relative_error: float
    is_anomaly_coeff: bool
    all_fits: List[Tuple[float, float, float]] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Core predictor
# ---------------------------------------------------------------------------


def _best_half_integer(t: float, c: float) -> Tuple[float, float]:
    """Find the half-integer m in {0.5, 1.0, 1.5, ...} minimising |t - c*m|.

    Uses closed-form rounding rather than brute-force search:
        m* = round_to_nearest_half_integer(t / c)

    Args:
        t: Imaginary part of the Riemann zero.
        c: Coefficient to test.

    Returns:
        (best_m, absolute_error) where best_m is a positive half-integer.
    """
    if c <= 0:
        raise ValueError(f"Coefficient must be positive, got {c}")
    ratio = t / c
    # Round to nearest half-integer: multiply by 2, round, divide by 2
    best_m = round(ratio * 2) / 2.0
    # Clamp to positive
    if best_m < 0.5:
        best_m = 0.5
    error = abs(t - c * best_m)
    return best_m, error


def predictor(zero_index: int, t_value: float) -> PredictorResult:
    """Fit a Riemann zero to the Freehahn coefficient model.

    Tests all standard coefficients plus the anomaly coefficient.  For each
    coefficient, finds the optimal half-integer multiplier via closed-form
    rounding.  Returns the best-fit result plus top-3 alternatives.

    Args:
        zero_index: 1-based index of the zero (used for labeling only).
        t_value:    Imaginary part of the Riemann zero (must be > 0).

    Returns:
        PredictorResult with best-fit coefficient, multiplier, error, and
        anomaly classification flag.

    Raises:
        ValueError: If t_value <= 0 or zero_index < 1.

    Examples:
        >>> r = predictor(1, 14.134725)
        >>> r.best_error < 1.0
        True
    """
    if t_value <= 0:
        raise ValueError(f"t_value must be positive, got {t_value}")
    if zero_index < 1:
        raise ValueError(f"zero_index must be >= 1, got {zero_index}")

    all_coefficients = COEFFICIENTS_STANDARD + [COEFFICIENT_ANOMALY]
    fits: List[Tuple[float, float, float]] = []  # (coeff, multiplier, error)

    for c in all_coefficients:
        m, err = _best_half_integer(t_value, c)
        fits.append((c, m, err))

    # Sort by ascending error
    fits.sort(key=lambda x: x[2])

    best_coeff, best_m, best_err = fits[0]
    rel_err = best_err / t_value

    return PredictorResult(
        zero_index=zero_index,
        t_value=t_value,
        best_coefficient=best_coeff,
        best_multiplier=best_m,
        best_error=best_err,
        relative_error=rel_err,
        is_anomaly_coeff=math.isclose(best_coeff, COEFFICIENT_ANOMALY, rel_tol=1e-9),
        all_fits=fits[:3],
    )


# ---------------------------------------------------------------------------
# Batch classifier
# ---------------------------------------------------------------------------


def classify_anomalies(
    zeros: List[float],
    threshold: float = 0.05,
) -> Tuple[List[int], List[PredictorResult]]:
    """Classify Riemann zeros as anomalous using the Freehahn coefficient model.

    A zero t_n (1-indexed) is labelled ANOMALY when BOTH:
        1. Its best-fit coefficient is COEFFICIENT_ANOMALY (11.9).
        2. Its relative error exceeds `threshold`.

    Condition (2) filters out zeros that happen to be well-described by 11.9
    purely by coincidence, focusing attention on genuine structural departures.

    Args:
        zeros:     Ordered list of imaginary parts of Riemann zeros.
                   zeros[0] corresponds to t_1 = 14.1347...
        threshold: Relative-error threshold above which a zero is anomalous.
                   Default 0.05 (5 %).

    Returns:
        (anomaly_indices, all_results) where:
            anomaly_indices - 1-based indices of anomaly zeros.
            all_results     - PredictorResult for every zero (1..N).

    Raises:
        ValueError: If threshold <= 0.

    Examples:
        >>> from src.zeros import fetch_riemann_zeros
        >>> zeros = fetch_riemann_zeros(100)
        >>> idxs, _ = classify_anomalies(zeros, threshold=0.05)
        >>> len(idxs) >= 0
        True
    """
    if threshold <= 0:
        raise ValueError(f"threshold must be > 0, got {threshold}")

    all_results: List[PredictorResult] = []
    anomaly_indices: List[int] = []

    for i, t in enumerate(zeros):
        result = predictor(i + 1, t)
        all_results.append(result)
        if result.is_anomaly_coeff and result.relative_error > threshold:
            anomaly_indices.append(i + 1)

    return anomaly_indices, all_results


# ---------------------------------------------------------------------------
# Summary helpers
# ---------------------------------------------------------------------------


def model_summary(results: List[PredictorResult]) -> Dict:
    """Aggregate statistics across all predictor results.

    Args:
        results: List of PredictorResult objects.

    Returns:
        Dict with keys:
            total               - total zeros processed
            anomaly_count       - zeros with is_anomaly_coeff == True
            mean_relative_error - average relative error across all zeros
            max_relative_error  - worst-case relative error
            coefficient_counts  - dict mapping coefficient -> frequency
    """
    if not results:
        return {}

    total = len(results)
    anomaly_count = sum(1 for r in results if r.is_anomaly_coeff)
    mean_err = sum(r.relative_error for r in results) / total
    max_err = max(r.relative_error for r in results)

    coeff_counts: Dict[float, int] = {}
    for r in results:
        coeff_counts[r.best_coefficient] = coeff_counts.get(r.best_coefficient, 0) + 1

    return {
        "total": total,
        "anomaly_count": anomaly_count,
        "anomaly_fraction": anomaly_count / total,
        "mean_relative_error": mean_err,
        "max_relative_error": max_err,
        "coefficient_counts": coeff_counts,
    }


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import argparse
    import sys

    # Allow running from repo root: python -m src.model
    sys.path.insert(0, str(_module_parent := __file__))

    from zeros import fetch_riemann_zeros  # type: ignore[import]

    parser = argparse.ArgumentParser(description="Freehahn coefficient model demo")
    parser.add_argument("--n", type=int, default=50, help="Number of zeros")
    parser.add_argument(
        "--threshold", type=float, default=0.05, help="Anomaly threshold"
    )
    args = parser.parse_args()

    zeros = fetch_riemann_zeros(args.n)
    anomaly_indices, results = classify_anomalies(zeros, threshold=args.threshold)

    summary = model_summary(results)
    print(f"\nModel summary (n={args.n}, threshold={args.threshold}):")
    for k, v in summary.items():
        if k == "coefficient_counts":
            print(f"  {k}:")
            for coeff, cnt in sorted(v.items()):
                marker = " <-- ANOMALY" if math.isclose(coeff, COEFFICIENT_ANOMALY) else ""
                print(f"    {coeff:.1f}: {cnt}{marker}")
        else:
            print(f"  {k}: {v}")

    print(f"\nAnomaly zero indices (1-based): {anomaly_indices}")
