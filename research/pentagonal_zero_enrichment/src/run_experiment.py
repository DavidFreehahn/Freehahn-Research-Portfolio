"""
run_experiment.py
=================
CLI pipeline for the Pentagonal Zero Enrichment experiment.

Orchestrates the full analysis pipeline:
    1. Fetch the first N Riemann zeros
    2. Classify anomalies using the Freehahn coefficient model
    3. Generate generalized pentagonal numbers up to the zero count
    4. Compute statistical enrichment
    5. Save a full JSON results bundle to results/

Usage:
    python -m src.run_experiment --zeros 1000 --radius 1 --threshold 0.05

Options:
    --zeros        N   Number of Riemann zeros to fetch (default: 1000)
    --radius       R   Proximity radius for pentagonal test (default: 1)
    --threshold    T   Anomaly relative-error threshold (default: 0.05)
    --simulations  S   Monte Carlo simulation count (default: 10000)
    --seed         S   Random seed (default: 42)
    --output       F   Override output file path

Output file: results/experiment_n{N}_r{R}_t{T}_{timestamp}.json
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# ---------------------------------------------------------------------------
# Path setup — allow running as   python src/run_experiment.py   or
#                                  python -m src.run_experiment
# ---------------------------------------------------------------------------
_HERE = Path(__file__).parent           # src/
_PROJECT = _HERE.parent                 # pentagonal_zero_enrichment/
sys.path.insert(0, str(_HERE))

from pentagonal import generalized_pentagonal_numbers, proximity_map  # noqa: E402
from zeros import fetch_riemann_zeros                                   # noqa: E402
from model import classify_anomalies, model_summary                     # noqa: E402
from statistics import (                                                 # noqa: E402
    compute_enrichment,
    print_enrichment_summary,
    EnrichmentResult,
)

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger("run_experiment")

# ---------------------------------------------------------------------------
# Environment capture
# ---------------------------------------------------------------------------


def _capture_environment() -> dict:
    """Capture Python + key library versions for reproducibility."""
    env: dict = {
        "python_version": sys.version,
        "platform": platform.platform(),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    for lib in ("numpy", "scipy", "requests", "fastapi", "uvicorn"):
        try:
            mod = __import__(lib)
            env[f"{lib}_version"] = getattr(mod, "__version__", "unknown")
        except ImportError:
            env[f"{lib}_version"] = "not_installed"
    return env


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------


def run_pipeline(
    n_zeros: int,
    radius: int,
    threshold: float,
    n_simulations: int,
    seed: int,
) -> dict:
    """Execute the full enrichment pipeline and return a results dict.

    Args:
        n_zeros:       Number of Riemann zeros to fetch.
        radius:        Proximity radius for pentagonal test.
        threshold:     Anomaly relative-error threshold.
        n_simulations: Monte Carlo trial count.
        seed:          Random seed for Monte Carlo.

    Returns:
        Dict suitable for JSON serialization, containing:
            config, environment, model_summary, enrichment, anomaly_indices,
            pentagonals, timing.
    """
    t_start = time.perf_counter()
    logger.info("Pipeline start: n=%d, radius=%d, threshold=%.3f", n_zeros, radius, threshold)

    # Step 1: Fetch zeros
    logger.info("Step 1/4 — Fetching %d Riemann zeros...", n_zeros)
    t0 = time.perf_counter()
    zeros = fetch_riemann_zeros(n_zeros)
    t_fetch = time.perf_counter() - t0
    logger.info("  Fetched %d zeros in %.2fs", len(zeros), t_fetch)

    # Step 2: Classify anomalies
    logger.info("Step 2/4 — Classifying anomalies (threshold=%.3f)...", threshold)
    t0 = time.perf_counter()
    anomaly_indices, predictor_results = classify_anomalies(zeros, threshold=threshold)
    t_classify = time.perf_counter() - t0
    logger.info(
        "  Found %d anomalies out of %d zeros in %.2fs",
        len(anomaly_indices), len(zeros), t_classify,
    )

    # Step 3: Generate pentagonal numbers
    max_index = len(zeros)
    logger.info("Step 3/4 — Generating pentagonals up to %d...", max_index)
    t0 = time.perf_counter()
    pentagonals = generalized_pentagonal_numbers(max_index)
    t_pent = time.perf_counter() - t0
    logger.info("  Generated %d pentagonals in %.2fs", len(pentagonals), t_pent)

    # Step 4: Compute enrichment
    logger.info("Step 4/4 — Computing enrichment (simulations=%d, seed=%d)...", n_simulations, seed)
    t0 = time.perf_counter()
    enrichment = compute_enrichment(
        anomaly_indices=anomaly_indices,
        pentagonal_list=pentagonals,
        total_n=len(zeros),
        radius=radius,
        n_simulations=n_simulations,
        seed=seed,
    )
    t_enrich = time.perf_counter() - t0
    logger.info("  Enrichment computed in %.2fs", t_enrich)

    t_total = time.perf_counter() - t_start

    # Print summary
    print()
    print_enrichment_summary(enrichment)

    # Build results dict
    m_summary = model_summary(predictor_results)
    # Convert float keys to strings for JSON serialization
    m_summary["coefficient_counts"] = {
        str(k): v for k, v in m_summary.get("coefficient_counts", {}).items()
    }

    results = {
        "config": {
            "n_zeros": n_zeros,
            "radius": radius,
            "threshold": threshold,
            "n_simulations": n_simulations,
            "seed": seed,
        },
        "environment": _capture_environment(),
        "model_summary": m_summary,
        "enrichment": {
            "total_zeros": enrichment.total_zeros,
            "total_anomalies": enrichment.total_anomalies,
            "pentagonal_count": enrichment.pentagonal_count,
            "baseline_density": enrichment.baseline_density,
            "proximity_size": enrichment.proximity_size,
            "observed_hits": enrichment.observed_hits,
            "expected_hits": enrichment.expected_hits,
            "enrichment_ratio": enrichment.enrichment_ratio,
            "p_value_binomial": enrichment.p_value_binomial,
            "ci_binomial": list(enrichment.ci_binomial),
            "p_value_hypergeom": enrichment.p_value_hypergeom,
            "ci_hypergeom": list(enrichment.ci_hypergeom),
            "p_value_monte_carlo": enrichment.p_value_monte_carlo,
            "ci_monte_carlo": list(enrichment.ci_monte_carlo),
            "mc_null_mean": enrichment.mc_null_mean,
            "mc_null_std": enrichment.mc_null_std,
            "n_simulations": enrichment.n_simulations,
            "mc_seed": enrichment.mc_seed,
            "p_value_bonferroni": enrichment.p_value_bonferroni,
            "significant_005": enrichment.significant_005,
            "significant_bonferroni": enrichment.significant_bonferroni,
            "hit_indices": enrichment.hit_indices,
        },
        "anomaly_indices": anomaly_indices,
        "pentagonals": pentagonals,
        "timing": {
            "fetch_zeros_s": round(t_fetch, 4),
            "classify_anomalies_s": round(t_classify, 4),
            "generate_pentagonals_s": round(t_pent, 4),
            "compute_enrichment_s": round(t_enrich, 4),
            "total_s": round(t_total, 4),
        },
    }
    return results


def save_results(results: dict, output_path: Optional[Path] = None) -> Path:
    """Serialize results dict to JSON and write to results/ directory.

    Args:
        results:     Pipeline output dict.
        output_path: Override path (optional).

    Returns:
        Path of the written file.
    """
    results_dir = _PROJECT / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    if output_path is None:
        cfg = results["config"]
        ts = datetime.now().strftime("%Y%m%dT%H%M%S")
        fname = (
            f"experiment_n{cfg['n_zeros']}_r{cfg['radius']}"
            f"_t{str(cfg['threshold']).replace('.', 'p')}_{ts}.json"
        )
        output_path = results_dir / fname

    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)

    logger.info("Results saved to: %s", output_path)
    print(f"\nResults saved to: {output_path}")
    return output_path


# ---------------------------------------------------------------------------
# Optional type hint (avoid import error when Optional not imported)
# ---------------------------------------------------------------------------
from typing import Optional  # noqa: E402  (moved here to avoid circular issues)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="run_experiment",
        description="Pentagonal Zero Enrichment Experiment",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python -m src.run_experiment --zeros 1000
    python -m src.run_experiment --zeros 500 --radius 2 --threshold 0.03
    python -m src.run_experiment --zeros 100 --simulations 50000 --seed 123
        """,
    )
    parser.add_argument(
        "--zeros",
        type=int,
        default=1000,
        metavar="N",
        help="Number of Riemann zeros to fetch (default: 1000)",
    )
    parser.add_argument(
        "--radius",
        type=int,
        default=1,
        metavar="R",
        help="Proximity radius for pentagonal test (default: 1)",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.05,
        metavar="T",
        help="Anomaly relative-error threshold (default: 0.05)",
    )
    parser.add_argument(
        "--simulations",
        type=int,
        default=10_000,
        metavar="S",
        help="Monte Carlo simulation count (default: 10000)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        metavar="SEED",
        help="Random seed for Monte Carlo (default: 42)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        metavar="FILE",
        help="Override output file path (default: auto-generated in results/)",
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        default="INFO",
        help="Logging verbosity (default: INFO)",
    )
    return parser


def main(argv: Optional[list] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    logging.getLogger().setLevel(args.log_level)

    results = run_pipeline(
        n_zeros=args.zeros,
        radius=args.radius,
        threshold=args.threshold,
        n_simulations=args.simulations,
        seed=args.seed,
    )

    output_path = Path(args.output) if args.output else None
    save_results(results, output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
