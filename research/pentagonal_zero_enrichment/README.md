# Pentagonal Zero Enrichment

A reproducible research module testing whether Riemann zeta zero **anomaly
indices** are statistically enriched near **generalized pentagonal numbers**.

---

## Research Question

> Are the 1-based indices of "anomalous" Riemann zeros more frequently
> proximate to generalized pentagonal numbers than expected under a uniform
> null distribution?

### Null hypothesis (H₀)
> Anomaly zero indices are uniformly distributed among {1, …, N}.

### Generalized pentagonal numbers
Defined by Euler: ω(k) = k(3k−1)/2 for k ∈ {±1, ±2, …}

    1, 2, 5, 7, 12, 15, 22, 26, 35, 40, 51, …

### Freehahn coefficient model
A heuristic model proposes that nontrivial Riemann zeros t_n satisfy:

    t_n ≈ c_k · m_k

where `c_k` is a coefficient from a structured set and `m_k` is a
half-integer (j/2, j ∈ ℤ⁺).

| Type | Values |
|------|--------|
| Standard coefficients | 3.6, 5.6, 7.6, 9.6, 11.6, 13.6, 15.6, 17.6, 19.6 |
| Anomaly coefficient | **11.9** (= 11 + 9/10) |

A zero is **anomalous** when its best-fit coefficient is 11.9 **and** the
relative residual exceeds a threshold θ (default: 5%).

---

## Module Structure

```
research/pentagonal_zero_enrichment/
├── src/
│   ├── pentagonal.py        Pentagonal number generator + proximity map
│   ├── zeros.py             Riemann zero fetcher (LMFDB API + fallback)
│   ├── model.py             Freehahn coefficient predictor + anomaly classifier
│   ├── statistics.py        Enrichment statistics (binomial, hypergeom, MC)
│   └── run_experiment.py    CLI pipeline runner
├── api/
│   └── app.py               FastAPI REST endpoint
├── notebooks/
│   └── pentagonal_zero_analysis.ipynb   Visualizations and analysis
├── data/                    Cached zeros (auto-populated)
├── results/                 JSON + PNG outputs
├── requirements.txt
└── Makefile
```

---

## Quick Start

```bash
cd research/pentagonal_zero_enrichment

# Install dependencies
pip install -r requirements.txt

# Run unit tests
make pentagonal-test

# Run the full pipeline (1000 zeros)
make run

# Run a quick demo (100 zeros)
make run-quick

# Start the API server (port 8001)
make api

# Open the Jupyter notebook
make notebook
```

---

## CLI Usage

```bash
python -m src.run_experiment \
    --zeros 1000 \
    --radius 1 \
    --threshold 0.05 \
    --simulations 10000 \
    --seed 42
```

| Argument | Default | Description |
|----------|---------|-------------|
| `--zeros` | 1000 | Riemann zeros to fetch |
| `--radius` | 1 | Proximity radius (±R from pentagonal) |
| `--threshold` | 0.05 | Anomaly relative-error threshold |
| `--simulations` | 10000 | Monte Carlo trial count |
| `--seed` | 42 | Random seed (reproduces identical runs) |

---

## API Endpoint

```bash
# Start server
uvicorn api.app:app --host 0.0.0.0 --port 8001 --reload

# Query
curl "http://localhost:8001/pentagonal_enrichment?n=1000&radius=1"
```

**Response schema:**
```json
{
  "total_zeros": 1000,
  "anomaly_count": 42,
  "pentagonal_hits": 7,
  "expected_hits": 3.87,
  "enrichment_ratio": 1.81,
  "p_value_binomial": 0.0412,
  "p_value_hypergeom": 0.0389,
  "p_value_monte_carlo": 0.0431,
  "p_value_bonferroni": 0.1167,
  "significant_005": true,
  "significant_bonferroni": false,
  ...
}
```

Interactive docs: `http://localhost:8001/docs`

---

## Statistical Methodology

### Baseline density
The null proximity rate is:

    p₀ = |{i ∈ {1,…,N} : ∃ pentagonal p with |i−p| ≤ radius}| / N

This correctly accounts for the radius expansion (not just raw pentagonal density).

### Three independent tests

| Test | Direction | Corrects for small N |
|------|-----------|----------------------|
| **Binomial** (exact) | Two-sided | Moderate |
| **Hypergeometric** (exact) | One-sided (upper) | Yes |
| **Monte Carlo** (10,000 draws) | One-sided (upper) | Yes |

### Multiple testing correction
**Bonferroni**: `p_adjusted = min(1, 3 × min(p_binom, p_hyper, p_mc))`

This is conservative. A result is considered robust only if
`p_bonferroni < 0.05`.

### Confidence intervals
All proportions use the **Wilson score interval** (Brown, Cai & DasGupta, 2001),
which outperforms the naïve Wald interval for small or extreme proportions.

---

## Reproducibility

- All results are deterministic given the same `--seed`, `--zeros`, and model code.
- Zero data is cached to `data/zeros_first_{n}.json` after first fetch.
- Environment versions are logged in every JSON results file.
- The Monte Carlo seed is stored in the results output.

### Re-running from a saved result
```bash
# Results include full config:
cat results/experiment_n1000_r1_t0p05_*.json | python -m json.tool
```

---

## Sensitivity Checks (Recommended)

Before drawing conclusions, vary:
1. `--radius` ∈ {0, 1, 2, 3} — enrichment should attenuate at radius=0
2. `--threshold` ∈ {0.01, 0.05, 0.10} — anomaly set sensitivity
3. `--zeros` ∈ {100, 500, 1000} — statistical power increases with N
4. `--seed` ∈ {1, 7, 42, 99} — Monte Carlo stability

---

## Data Sources

| Source | URL | Usage |
|--------|-----|-------|
| LMFDB API | https://www.lmfdb.org/api/riemann_zero/ | Primary zero fetcher |
| Odlyzko table | Embedded in `zeros.py` | Offline fallback (first 100) |

---

## Limitations and Caveats

1. The Freehahn coefficient model is **exploratory and heuristic**. It has not
   been peer-reviewed or published.
2. A statistically significant enrichment does not prove a structural connection
   between Riemann zeros and pentagonal numbers.
3. The anomaly classification is **threshold-sensitive**. The threshold θ is a
   free parameter; results should be interpreted relative to this choice.
4. For N > 100 without internet access, zero data must be provided manually.
5. The Bonferroni correction is conservative; FDR control (Benjamini–Hochberg)
   may be more appropriate for exploratory research.

---

## References

- Odlyzko, A. M. (1992). The 10²⁰-th zero of the Riemann zeta function and
  175 million of its neighbors.
- LMFDB Collaboration. *The L-functions and Modular Forms Database*.
  https://www.lmfdb.org
- Brown, L. D., Cai, T. T., & DasGupta, A. (2001). Interval estimation for a
  binomial proportion. *Statistical Science*, 16(2), 101–133.
- Euler, L. (1751). Découverte d'une loi tout extraordinaire des nombres par
  rapport à la somme de leurs diviseurs.
