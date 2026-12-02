"""
api/app.py
==========
FastAPI service exposing the Pentagonal Zero Enrichment pipeline as an HTTP API.

Start the server:
    cd research/pentagonal_zero_enrichment
    uvicorn api.app:app --host 0.0.0.0 --port 8001 --reload

Endpoint:
    GET /pentagonal_enrichment?n=1000&radius=1&threshold=0.05&simulations=10000&seed=42

Returns JSON with all enrichment statistics. Results are cached in-memory
(keyed by request parameters) so repeated identical requests are fast.

The API runs on port 8001 to avoid conflicting with the existing
iterative-signal-decay backend on port 8000.
"""

from __future__ import annotations

import logging
import sys
import time
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------
# Path setup — allow uvicorn to resolve src.* imports regardless of cwd
# ---------------------------------------------------------------------------
_API_DIR = Path(__file__).parent          # api/
_PROJECT_DIR = _API_DIR.parent            # pentagonal_zero_enrichment/
_SRC_DIR = _PROJECT_DIR / "src"
sys.path.insert(0, str(_SRC_DIR))

from pentagonal import generalized_pentagonal_numbers   # noqa: E402
from zeros import fetch_riemann_zeros                   # noqa: E402
from model import classify_anomalies, model_summary     # noqa: E402
from statistics import compute_enrichment               # noqa: E402

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api")

# ---------------------------------------------------------------------------
# FastAPI application
# ---------------------------------------------------------------------------

app = FastAPI(
    title="Pentagonal Zero Enrichment API",
    version="1.0.0",
    description=(
        "Statistical analysis of Riemann zero anomaly proximity to "
        "generalized pentagonal numbers."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Response models
# ---------------------------------------------------------------------------


class EnrichmentResponse(BaseModel):
    """Response body for the /pentagonal_enrichment endpoint."""

    # Request echo
    n: int = Field(..., description="Number of Riemann zeros analysed")
    radius: int = Field(..., description="Proximity radius used")
    threshold: float = Field(..., description="Anomaly classification threshold")
    n_simulations: int = Field(..., description="Monte Carlo trial count")
    seed: int = Field(..., description="Monte Carlo random seed")

    # Counts
    total_zeros: int = Field(..., description="Number of zeros fetched")
    anomaly_count: int = Field(..., description="Number of anomaly zeros detected")
    pentagonal_count: int = Field(..., description="Pentagonals in [1, N]")
    baseline_density: float = Field(..., description="Fraction of indices near a pentagonal")
    proximity_size: int = Field(..., description="Count of integer indices within radius of a pentagonal")

    # Core enrichment
    pentagonal_hits: int = Field(..., description="Anomaly zeros within radius of a pentagonal")
    expected_hits: float = Field(..., description="Expected hits under null hypothesis")
    enrichment_ratio: float = Field(..., description="Observed / expected hits")

    # P-values
    p_value_binomial: float = Field(..., description="Two-sided binomial p-value")
    p_value_hypergeom: float = Field(..., description="One-sided hypergeometric p-value")
    p_value_monte_carlo: float = Field(..., description="Empirical Monte Carlo p-value")
    p_value_bonferroni: float = Field(..., description="Bonferroni-adjusted p-value (3 tests)")

    # CIs
    ci_binomial: List[float] = Field(..., description="95% Wilson CI on observed proportion (binomial)")
    ci_monte_carlo: List[float] = Field(..., description="95% Wilson CI on empirical p-value")

    # MC diagnostics
    mc_null_mean: float = Field(..., description="Monte Carlo null distribution mean hits")
    mc_null_std: float = Field(..., description="Monte Carlo null distribution std dev")

    # Significance
    significant_005: bool = Field(..., description="Any p-value < 0.05")
    significant_bonferroni: bool = Field(..., description="Bonferroni p < 0.05")

    # Subsets
    hit_indices: List[int] = Field(..., description="Anomaly zero indices that hit a pentagonal")
    anomaly_indices: List[int] = Field(..., description="All anomaly zero indices")

    # Timing
    elapsed_ms: float = Field(..., description="Total server-side processing time (ms)")


class HealthResponse(BaseModel):
    status: str
    version: str


# ---------------------------------------------------------------------------
# In-memory cache (simple dict; keyed by (n, radius, threshold, sims, seed))
# ---------------------------------------------------------------------------

_result_cache: Dict[tuple, EnrichmentResponse] = {}

# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get("/health", response_model=HealthResponse, tags=["Meta"])
def health() -> HealthResponse:
    """Service liveness check."""
    return HealthResponse(status="ok", version="1.0.0")


@app.get(
    "/pentagonal_enrichment",
    response_model=EnrichmentResponse,
    tags=["Enrichment"],
    summary="Run pentagonal enrichment analysis",
)
def pentagonal_enrichment(
    n: int = Query(
        default=1000,
        ge=1,
        le=10_000,
        description="Number of Riemann zeros to analyse",
    ),
    radius: int = Query(
        default=1,
        ge=0,
        le=20,
        description="Proximity radius: a zero index is a 'hit' if within ±radius of a pentagonal",
    ),
    threshold: float = Query(
        default=0.05,
        gt=0.0,
        lt=1.0,
        description="Relative-error threshold for anomaly classification",
    ),
    simulations: int = Query(
        default=10_000,
        ge=100,
        le=100_000,
        description="Number of Monte Carlo simulations",
    ),
    seed: int = Query(
        default=42,
        ge=0,
        description="Random seed for Monte Carlo (for reproducibility)",
    ),
) -> EnrichmentResponse:
    """Run the full pentagonal zero enrichment pipeline and return statistics.

    **Null hypothesis:** Anomaly zero indices are uniformly distributed.

    **Returns:**
    - Observed and expected proximity hits
    - Enrichment ratio (observed / expected)
    - Binomial, hypergeometric, and Monte Carlo p-values
    - Bonferroni-corrected p-value
    - 95% confidence intervals
    """
    cache_key = (n, radius, round(threshold, 6), simulations, seed)
    if cache_key in _result_cache:
        logger.info("Cache hit for key %s", cache_key)
        return _result_cache[cache_key]

    t_start = time.perf_counter()
    logger.info("Request: n=%d, radius=%d, threshold=%.4f, sims=%d, seed=%d",
                n, radius, threshold, simulations, seed)

    try:
        # Fetch zeros
        zeros = fetch_riemann_zeros(n)

        # Classify anomalies
        anomaly_indices, predictor_results = classify_anomalies(zeros, threshold=threshold)

        # Generate pentagonals
        pentagonals = generalized_pentagonal_numbers(len(zeros))

        # Compute enrichment
        enrichment = compute_enrichment(
            anomaly_indices=anomaly_indices,
            pentagonal_list=pentagonals,
            total_n=len(zeros),
            radius=radius,
            n_simulations=simulations,
            seed=seed,
        )
    except Exception as exc:
        logger.exception("Pipeline error")
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    elapsed_ms = (time.perf_counter() - t_start) * 1000.0

    response = EnrichmentResponse(
        n=n,
        radius=radius,
        threshold=threshold,
        n_simulations=simulations,
        seed=seed,
        total_zeros=enrichment.total_zeros,
        anomaly_count=enrichment.total_anomalies,
        pentagonal_count=enrichment.pentagonal_count,
        baseline_density=enrichment.baseline_density,
        proximity_size=enrichment.proximity_size,
        pentagonal_hits=enrichment.observed_hits,
        expected_hits=enrichment.expected_hits,
        enrichment_ratio=enrichment.enrichment_ratio,
        p_value_binomial=enrichment.p_value_binomial,
        p_value_hypergeom=enrichment.p_value_hypergeom,
        p_value_monte_carlo=enrichment.p_value_monte_carlo,
        p_value_bonferroni=enrichment.p_value_bonferroni,
        ci_binomial=list(enrichment.ci_binomial),
        ci_monte_carlo=list(enrichment.ci_monte_carlo),
        mc_null_mean=enrichment.mc_null_mean,
        mc_null_std=enrichment.mc_null_std,
        significant_005=enrichment.significant_005,
        significant_bonferroni=enrichment.significant_bonferroni,
        hit_indices=enrichment.hit_indices,
        anomaly_indices=enrichment.anomaly_indices,
        elapsed_ms=round(elapsed_ms, 2),
    )

    _result_cache[cache_key] = response
    logger.info(
        "Response: anomalies=%d, hits=%d, enrichment=%.4f, p_binom=%.4f, elapsed=%.1fms",
        response.anomaly_count,
        response.pentagonal_hits,
        response.enrichment_ratio,
        response.p_value_binomial,
        elapsed_ms,
    )
    return response


@app.get("/cache/clear", tags=["Meta"])
def clear_cache() -> dict:
    """Clear the in-memory result cache (useful for testing)."""
    n = len(_result_cache)
    _result_cache.clear()
    return {"cleared": n}


# ---------------------------------------------------------------------------
# Startup / shutdown events
# ---------------------------------------------------------------------------


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Pentagonal Enrichment API starting on port 8001")


@app.on_event("shutdown")
async def shutdown_event() -> None:
    logger.info("Pentagonal Enrichment API shutting down")


# ---------------------------------------------------------------------------
# Entry point for direct execution
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info",
    )
