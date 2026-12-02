"""
statistics.py
=============
Statistical enrichment analysis for Riemann zero anomaly proximity to
generalized pentagonal numbers.

NULL HYPOTHESIS
---------------
    H0: Anomaly zero indices are uniformly distributed among {1, ..., N}.

Under H0, the probability that any single anomaly index falls within ±radius
of a pentagonal number equals the baseline density:

    p0 = |{pentagons in [1,N]}| / N   (fraction of integers near a pentagon)

(More precisely, the fraction of indices in {1,...,N} that are within ±radius
of some pentagonal number.)

THREE INDEPENDENT TESTS
-----------------------
All three are computed and reported.  Multiplicity correction (Bonferroni)
is applied to give an adjusted family-wise error rate.

1. Binomial test (scipy.stats.binomtest)
   - Models observed hits as Binomial(n_anomalies, p0).
   - Appropriate when anomaly count >> 0 and each zero independently hit/miss.

2. Hypergeometric test (scipy.stats.hypergeom)
   - Models drawing anomaly_count items from a population of N where K are
     "successes" (pentagonal-proximate).  More exact for small samples.

3. Monte Carlo simulation (empirical p-value, 10,000 trials)
   - Randomly draw anomaly_count indices from {1,...,N} with replacement.
   - Count proximity hits per draw.
   - Empirical p-value = fraction of draws with hits >= observed.
   - Includes 95% CI on the empirical p-value via Wilson score interval.

CONFIDENCE INTERVALS
--------------------
Proportion CIs use the Wilson score interval (Brown et al., 2001).

Usage:
    from src.statistics import compute_enrichment

    result = compute_enrichment(
        anomaly_indices=[3, 12, 22, 45, 100],
        pentagonal_list=[1, 2, 5, 7, 12, 15, 22, 26, 35, 40],
        total_n=100,
        radius=1,
        n_simulations=10_000,
        seed=42,
    )
    print(result)
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import List, Optional, Tuple

# ---------------------------------------------------------------------------
# Optional scipy imports — graceful degradation to manual implementations
# ---------------------------------------------------------------------------
try:
    from scipy import stats as _scipy_stats
    _SCIPY_AVAILABLE = True
except ImportError:
    _scipy_stats = None  # type: ignore[assignment]
    _SCIPY_AVAILABLE = False


# ---------------------------------------------------------------------------
# Data container
# ---------------------------------------------------------------------------


@dataclass
class EnrichmentResult:
    """Full statistical output for the pentagonal enrichment test.

    Attributes:
        total_zeros:            N — total zeros tested.
        total_anomalies:        Number of anomaly zeros.
        pentagonal_count:       Number of pentagonal numbers in [1, N].
        baseline_density:       p0 = proximity_size / N.
        proximity_size:         |{i in 1..N : near a pentagonal}|.
        observed_hits:          Anomalies within ±radius of a pentagonal.
        expected_hits:          N_anomalies * p0 (expected under H0).
        enrichment_ratio:       observed_hits / expected_hits (or inf if exp=0).

        p_value_binomial:       Two-sided binomial p-value.
        ci_binomial:            95 % CI on the observed proportion (Wilson).

        p_value_hypergeom:      One-sided (upper tail) hypergeometric p-value.
        ci_hypergeom:           95 % CI on the observed proportion.

        p_value_monte_carlo:    Empirical p-value from Monte Carlo simulation.
        ci_monte_carlo:         95 % CI on the empirical p-value (Wilson).
        n_simulations:          Number of Monte Carlo trials.
        mc_seed:                Random seed used (for reproducibility).
        mc_null_mean:           Mean proximity hits under MC null distribution.
        mc_null_std:            Std dev of proximity hits under MC null.

        p_value_bonferroni:     min(1, 3 * min(p_binomial, p_hypergeom, p_mc))
        significant_005:        True if any test p < 0.05.
        significant_bonferroni: True if Bonferroni-adjusted p < 0.05.

        anomaly_indices:        The anomaly indices that were tested.
        hit_indices:            Subset of anomaly_indices within radius.
    """

    # Counts
    total_zeros: int
    total_anomalies: int
    pentagonal_count: int
    baseline_density: float
    proximity_size: int
    observed_hits: int
    expected_hits: float
    enrichment_ratio: float

    # Binomial
    p_value_binomial: float
    ci_binomial: Tuple[float, float]

    # Hypergeometric
    p_value_hypergeom: float
    ci_hypergeom: Tuple[float, float]

    # Monte Carlo
    p_value_monte_carlo: float
    ci_monte_carlo: Tuple[float, float]
    n_simulations: int
    mc_seed: int
    mc_null_mean: float
    mc_null_std: float

    # Multiple-testing correction
    p_value_bonferroni: float
    significant_005: bool
    significant_bonferroni: bool

    # Indices
    anomaly_indices: List[int]
    hit_indices: List[int]


# ---------------------------------------------------------------------------
# Helper: Wilson score confidence interval for a proportion
# ---------------------------------------------------------------------------


def _wilson_ci(k: int, n: int, alpha: float = 0.05) -> Tuple[float, float]:
    """Wilson score interval for proportion k/n at confidence level 1-alpha.

    Args:
        k:     Number of successes.
        n:     Number of trials.
        alpha: Significance level (default 0.05 for 95% CI).

    Returns:
        (lower, upper) bounds of the confidence interval.
    """
    if n == 0:
        return (0.0, 1.0)

    # z for two-sided alpha/2
    z = 1.959964  # z_{0.975} for 95% CI

    p_hat = k / n
    denominator = 1 + z**2 / n
    centre = (p_hat + z**2 / (2 * n)) / denominator
    margin = (z * math.sqrt(p_hat * (1 - p_hat) / n + z**2 / (4 * n**2))) / denominator
    lo = max(0.0, centre - margin)
    hi = min(1.0, centre + margin)
    return (lo, hi)


# ---------------------------------------------------------------------------
# Helper: proximity set construction
# ---------------------------------------------------------------------------


def _build_proximity_set(total_n: int, pentagonals: List[int], radius: int) -> set:
    """Return the set of integers in [1, total_n] within radius of a pentagonal.

    Args:
        total_n:     Upper bound on the index space.
        pentagonals: Sorted list of pentagonal numbers.
        radius:      Proximity radius.

    Returns:
        Set of integers i in {1,...,total_n} with |i - p| <= radius for some p.
    """
    prox: set = set()
    for p in pentagonals:
        lo = max(1, p - radius)
        hi = min(total_n, p + radius)
        for i in range(lo, hi + 1):
            prox.add(i)
    return prox


# ---------------------------------------------------------------------------
# Binomial test (manual fallback)
# ---------------------------------------------------------------------------


def _binomial_pvalue_manual(k: int, n: int, p: float) -> float:
    """Two-sided exact binomial p-value via normal approximation (fallback).

    Used only if scipy is not available.
    """
    if n == 0:
        return 1.0
    mean_ = n * p
    std_ = math.sqrt(n * p * (1 - p)) if p < 1 else 0.0
    if std_ == 0:
        return 1.0 if k == mean_ else 0.0
    z = abs(k - mean_) / std_
    # Two-sided normal approximation
    p_one_sided = 0.5 * math.erfc(z / math.sqrt(2))
    return min(1.0, 2 * p_one_sided)


def _binomial_test(k: int, n: int, p: float) -> float:
    """Two-sided binomial exact test p-value."""
    if _SCIPY_AVAILABLE:
        result = _scipy_stats.binomtest(k, n, p, alternative="two-sided")
        return float(result.pvalue)
    return _binomial_pvalue_manual(k, n, p)


# ---------------------------------------------------------------------------
# Hypergeometric test
# ---------------------------------------------------------------------------


def _hypergeom_pvalue(k: int, M: int, n: int, N: int) -> float:
    """One-sided (upper tail) hypergeometric p-value.

    Args:
        k: Observed successes in sample.
        M: Total population size.
        n: Number of successes in population.
        N: Sample size.

    Returns:
        P(X >= k) under Hypergeometric(M, n, N).
    """
    if _SCIPY_AVAILABLE:
        # P(X >= k) = 1 - P(X <= k-1) = sf(k-1)
        return float(_scipy_stats.hypergeom.sf(k - 1, M, n, N))

    # Manual: sum PMF for j = k..min(n, N)
    # PMF(j) = C(n,j)*C(M-n, N-j) / C(M, N)
    # Use log-space to avoid overflow
    def log_comb(a: int, b: int) -> float:
        if b < 0 or b > a:
            return -math.inf
        return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)

    log_denom = log_comb(M, N)
    p_val = 0.0
    for j in range(k, min(n, N) + 1):
        log_num = log_comb(n, j) + log_comb(M - n, N - j)
        p_val += math.exp(log_num - log_denom)
    return min(1.0, p_val)


# ---------------------------------------------------------------------------
# Monte Carlo simulation
# ---------------------------------------------------------------------------


def _monte_carlo(
    n_anomalies: int,
    total_n: int,
    proximity_set: set,
    n_simulations: int,
    seed: int,
) -> Tuple[List[int], float, float]:
    """Run Monte Carlo enrichment simulation.

    Randomly draws n_anomalies indices from {1,...,total_n} (with replacement)
    n_simulations times and counts hits in proximity_set each trial.

    Args:
        n_anomalies:   Number of anomaly indices to draw per trial.
        total_n:       Size of index population.
        proximity_set: Set of indices near a pentagonal number.
        n_simulations: Number of Monte Carlo trials.
        seed:          Random seed.

    Returns:
        (hit_counts, mean_hits, std_hits) across all trials.
    """
    rng = random.Random(seed)
    population = list(range(1, total_n + 1))
    hit_counts: List[int] = []

    for _ in range(n_simulations):
        sample = rng.choices(population, k=n_anomalies)
        hits = sum(1 for idx in sample if idx in proximity_set)
        hit_counts.append(hits)

    mean_hits = sum(hit_counts) / len(hit_counts)
    variance = sum((h - mean_hits) ** 2 for h in hit_counts) / len(hit_counts)
    std_hits = math.sqrt(variance)
    return hit_counts, mean_hits, std_hits


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def compute_enrichment(
    anomaly_indices: List[int],
    pentagonal_list: List[int],
    total_n: int,
    radius: int = 1,
    n_simulations: int = 10_000,
    seed: int = 42,
) -> EnrichmentResult:
    """Compute full statistical enrichment analysis.

    Tests whether anomaly zero indices are more frequently near generalized
    pentagonal numbers than expected under a uniform null distribution.

    Args:
        anomaly_indices: 1-based indices of anomaly zeros (from classify_anomalies).
        pentagonal_list: Sorted list of pentagonal numbers (from
                         generalized_pentagonal_numbers).
        total_n:         Total number of zeros tested (denominator for density).
        radius:          Proximity radius (default 1 = within ±1 of a pentagonal).
        n_simulations:   Number of Monte Carlo trials (default 10,000).
        seed:            Random seed for Monte Carlo (default 42).

    Returns:
        EnrichmentResult with all statistical measures and metadata.

    Raises:
        ValueError: If total_n < 1 or radius < 0 or n_simulations < 1.

    Notes:
        - Bonferroni correction for 3 tests: adjusted threshold = 0.05/3.
        - Monte Carlo uses sampling with replacement (conservative for small N).
        - If anomaly_indices is empty, all p-values return 1.0.
    """
    if total_n < 1:
        raise ValueError(f"total_n must be >= 1, got {total_n}")
    if radius < 0:
        raise ValueError(f"radius must be >= 0, got {radius}")
    if n_simulations < 1:
        raise ValueError(f"n_simulations must be >= 1, got {n_simulations}")

    # Build proximity set: all integers in [1, total_n] within radius of a pentagon
    pentagons_in_range = [p for p in pentagonal_list if p <= total_n]
    proximity_set = _build_proximity_set(total_n, pentagons_in_range, radius)

    proximity_size = len(proximity_set)
    pentagonal_count = len(pentagons_in_range)
    baseline_density = proximity_size / total_n if total_n > 0 else 0.0

    n_anomalies = len(anomaly_indices)
    expected_hits = n_anomalies * baseline_density

    # Count observed hits
    hit_indices = [idx for idx in anomaly_indices if idx in proximity_set]
    observed_hits = len(hit_indices)

    # Enrichment ratio
    if expected_hits > 0:
        enrichment_ratio = observed_hits / expected_hits
    else:
        enrichment_ratio = float("inf") if observed_hits > 0 else 1.0

    # --- Handle degenerate case: no anomalies ---
    if n_anomalies == 0:
        ci = (0.0, 1.0)
        return EnrichmentResult(
            total_zeros=total_n,
            total_anomalies=0,
            pentagonal_count=pentagonal_count,
            baseline_density=baseline_density,
            proximity_size=proximity_size,
            observed_hits=0,
            expected_hits=0.0,
            enrichment_ratio=1.0,
            p_value_binomial=1.0,
            ci_binomial=ci,
            p_value_hypergeom=1.0,
            ci_hypergeom=ci,
            p_value_monte_carlo=1.0,
            ci_monte_carlo=ci,
            n_simulations=n_simulations,
            mc_seed=seed,
            mc_null_mean=0.0,
            mc_null_std=0.0,
            p_value_bonferroni=1.0,
            significant_005=False,
            significant_bonferroni=False,
            anomaly_indices=anomaly_indices,
            hit_indices=[],
        )

    # --- Binomial test ---
    p_binom = _binomial_test(observed_hits, n_anomalies, baseline_density)
    ci_binom = _wilson_ci(observed_hits, n_anomalies)

    # --- Hypergeometric test ---
    # M = total_n (population size)
    # n (pop successes) = proximity_size
    # N (sample size) = n_anomalies
    # k (sample successes) = observed_hits
    p_hyper = _hypergeom_pvalue(
        k=observed_hits,
        M=total_n,
        n=proximity_size,
        N=n_anomalies,
    )
    ci_hyper = _wilson_ci(observed_hits, n_anomalies)

    # --- Monte Carlo ---
    hit_counts, mc_mean, mc_std = _monte_carlo(
        n_anomalies=n_anomalies,
        total_n=total_n,
        proximity_set=proximity_set,
        n_simulations=n_simulations,
        seed=seed,
    )
    # Empirical p-value: fraction of simulations with hits >= observed
    mc_extreme = sum(1 for h in hit_counts if h >= observed_hits)
    p_mc = mc_extreme / n_simulations
    # CI on the empirical p-value itself
    ci_mc = _wilson_ci(mc_extreme, n_simulations)

    # --- Multiple testing correction ---
    # Bonferroni: multiply minimum p by 3 (number of tests)
    p_bonferroni = min(1.0, 3 * min(p_binom, p_hyper, p_mc))

    significant_005 = any(p < 0.05 for p in [p_binom, p_hyper, p_mc])
    significant_bonferroni = p_bonferroni < 0.05

    return EnrichmentResult(
        total_zeros=total_n,
        total_anomalies=n_anomalies,
        pentagonal_count=pentagonal_count,
        baseline_density=baseline_density,
        proximity_size=proximity_size,
        observed_hits=observed_hits,
        expected_hits=expected_hits,
        enrichment_ratio=enrichment_ratio,
        p_value_binomial=p_binom,
        ci_binomial=ci_binom,
        p_value_hypergeom=p_hyper,
        ci_hypergeom=ci_hyper,
        p_value_monte_carlo=p_mc,
        ci_monte_carlo=ci_mc,
        n_simulations=n_simulations,
        mc_seed=seed,
        mc_null_mean=mc_mean,
        mc_null_std=mc_std,
        p_value_bonferroni=p_bonferroni,
        significant_005=significant_005,
        significant_bonferroni=significant_bonferroni,
        anomaly_indices=list(anomaly_indices),
        hit_indices=hit_indices,
    )


def print_enrichment_summary(result: EnrichmentResult) -> None:
    """Print a formatted enrichment analysis summary to stdout.

    Args:
        result: EnrichmentResult from compute_enrichment.
    """
    sep = "=" * 60
    print(sep)
    print("  PENTAGONAL ENRICHMENT TEST — RESULTS")
    print(sep)
    print(f"  Zeros tested:              {result.total_zeros}")
    print(f"  Anomalies detected:        {result.total_anomalies}")
    print(f"  Pentagonal numbers in [1,N]: {result.pentagonal_count}")
    print(f"  Proximity size (radius={result.proximity_size}): {result.proximity_size}")
    print(f"  Baseline density:          {result.baseline_density:.6f}")
    print()
    print(f"  Pentagonal proximity hits: {result.observed_hits}")
    print(f"  Expected under null:       {result.expected_hits:.4f}")
    print(f"  Enrichment ratio:          {result.enrichment_ratio:.4f}")
    print()
    print("  Statistical tests:")
    print(f"    Binomial p-value:        {result.p_value_binomial:.6f}")
    print(f"    Binomial 95% CI:         [{result.ci_binomial[0]:.4f}, {result.ci_binomial[1]:.4f}]")
    print(f"    Hypergeometric p-value:  {result.p_value_hypergeom:.6f}")
    print(f"    Monte Carlo p-value:     {result.p_value_monte_carlo:.6f}  (n={result.n_simulations}, seed={result.mc_seed})")
    print(f"    MC null mean hits:       {result.mc_null_mean:.4f} ± {result.mc_null_std:.4f}")
    print(f"    MC 95% CI:               [{result.ci_monte_carlo[0]:.4f}, {result.ci_monte_carlo[1]:.4f}]")
    print()
    print(f"  Bonferroni-adjusted p:     {result.p_value_bonferroni:.6f}")
    print(f"  Significant (p<0.05):      {result.significant_005}")
    print(f"  Significant (Bonferroni):  {result.significant_bonferroni}")
    print(sep)
