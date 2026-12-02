# Makefile — Pentagonal Zero Enrichment
# Usage: make <target>
#
# Targets:
#   make install            Install Python dependencies
#   make pentagonal-test    Run the self-tests in src/pentagonal.py
#   make test               Run all pytest tests
#   make run                Execute the full pipeline (n=1000)
#   make run-quick          Execute a fast pipeline (n=100)
#   make api                Start the FastAPI server on port 8001
#   make notebook           Launch Jupyter notebook
#   make clean              Remove cached zeros and results artifacts

PYTHON      ?= python3
PIP         ?= pip3
PORT        ?= 8001
N_ZEROS     ?= 1000
RADIUS      ?= 1
THRESHOLD   ?= 0.05
SIMULATIONS ?= 10000
SEED        ?= 42

.PHONY: install pentagonal-test test run run-quick api notebook clean help

# ── Installation ──────────────────────────────────────────────────────────
install:
	$(PIP) install -r requirements.txt

# ── Tests ─────────────────────────────────────────────────────────────────

## Run pentagonal.py built-in unit tests (Step 1 of spec)
pentagonal-test:
	@echo "Running pentagonal number unit tests..."
	$(PYTHON) src/pentagonal.py
	@echo "Done."

## Run all pytest tests
test:
	@echo "Running pytest..."
	$(PYTHON) -m pytest src/ -v --tb=short

# ── Pipeline ──────────────────────────────────────────────────────────────

## Run the full experiment pipeline
run:
	$(PYTHON) -m src.run_experiment \
	    --zeros $(N_ZEROS) \
	    --radius $(RADIUS) \
	    --threshold $(THRESHOLD) \
	    --simulations $(SIMULATIONS) \
	    --seed $(SEED)

## Run a quick experiment (100 zeros, for development)
run-quick:
	$(PYTHON) -m src.run_experiment \
	    --zeros 100 \
	    --radius $(RADIUS) \
	    --threshold $(THRESHOLD) \
	    --simulations 1000 \
	    --seed $(SEED)

# ── API ───────────────────────────────────────────────────────────────────

## Start the FastAPI server
api:
	@echo "Starting API on http://localhost:$(PORT)"
	@echo "Docs at:  http://localhost:$(PORT)/docs"
	uvicorn api.app:app \
	    --host 0.0.0.0 \
	    --port $(PORT) \
	    --reload \
	    --log-level info

# ── Notebook ──────────────────────────────────────────────────────────────

## Launch Jupyter notebook
notebook:
	jupyter notebook notebooks/pentagonal_zero_analysis.ipynb

# ── Cleanup ───────────────────────────────────────────────────────────────

## Remove cached data and generated results
clean:
	rm -f data/zeros_first_*.json
	rm -f results/experiment_*.json
	rm -f results/notebook_summary.json
	rm -f results/*.png
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	@echo "Cleaned."

# ── Help ─────────────────────────────────────────────────────────────────

help:
	@echo ""
	@echo "Pentagonal Zero Enrichment — Makefile targets"
	@echo "────────────────────────────────────────────"
	@echo "  make install          Install Python dependencies"
	@echo "  make pentagonal-test  Run unit tests for pentagonal.py"
	@echo "  make test             Run all pytest tests"
	@echo "  make run              Full pipeline (N=$(N_ZEROS) zeros)"
	@echo "  make run-quick        Quick pipeline (N=100 zeros)"
	@echo "  make api              Start FastAPI server (port $(PORT))"
	@echo "  make notebook         Open Jupyter notebook"
	@echo "  make clean            Remove cached/generated files"
	@echo ""
	@echo "Override parameters: make run N_ZEROS=500 RADIUS=2 THRESHOLD=0.03"
	@echo ""
