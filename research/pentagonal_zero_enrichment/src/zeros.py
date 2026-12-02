"""
zeros.py
========
Riemann zeta nontrivial zero fetcher with caching and fallback.

The nontrivial zeros of the Riemann zeta function lie on the critical line
Re(s) = 1/2.  They are customarily written as rho = 1/2 + i*t_n where
t_n > 0 (taking only the upper half-plane).

Primary source: LMFDB public API
    https://www.lmfdb.org/api/riemann_zero/

Fallback: Embedded Odlyzko table of the first 100 known zeros, hardcoded
for guaranteed reproducibility even without network access.  For larger
requests, a locally cached JSON file is used if the API is unavailable.

Cache location: data/zeros_first_{n}.json  (relative to the module's
parent directory, i.e., research/pentagonal_zero_enrichment/).

Reference:
    A. M. Odlyzko, "The 10^20-th zero of the Riemann zeta function and
    175 million of its neighbors," preprint, 1992.
    https://www.dtc.umn.edu/~odlyzko/zeta_tables/

Usage:
    from src.zeros import fetch_riemann_zeros

    zeros = fetch_riemann_zeros(200)   # returns list of floats (t_n values)
    print(zeros[:5])
    # [14.134725, 21.022040, 25.010858, 30.424876, 32.935062]
"""

from __future__ import annotations

import json
import logging
import os
import time
from pathlib import Path
from typing import List, Optional

import requests

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

_MODULE_DIR = Path(__file__).parent       # src/
_PROJECT_DIR = _MODULE_DIR.parent         # pentagonal_zero_enrichment/
_DATA_DIR = _PROJECT_DIR / "data"
_DATA_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Odlyzko fallback table — first 100 zeros (imaginary parts t_n > 0)
#
# Values taken from Odlyzko's tabulated data.  Accurate to ~12 decimal places.
# Source: https://www.dtc.umn.edu/~odlyzko/zeta_tables/zeros1
# ---------------------------------------------------------------------------

ODLYZKO_FIRST_100: List[float] = [
    14.134725141734693790,
    21.022039638771554993,
    25.010857580145688763,
    30.424876125859513210,
    32.935061587739189691,
    37.586178158825671257,
    40.918719012147495187,
    43.327073280914999519,
    48.005150881167159727,
    49.773832477672302181,
    52.970321477714460644,
    56.446247697063394804,
    59.347044002602353079,
    60.831778524609809844,
    65.112544048081607830,
    67.079810529494173714,
    69.546401711173979252,
    72.067157674481907582,
    75.704690699083933168,
    77.144840068874805373,
    79.337375020249367922,
    82.910380854086030183,
    84.735492981329927936,
    87.425274613125229406,
    88.809111208594862490,
    92.491899270951186220,
    94.651344040519780292,
    95.870634228245317787,
    98.831194218193692996,
    101.317851005926274866,
    103.725538040478243809,
    105.446623052826020273,
    107.168611184544498386,
    111.029535543169737678,
    111.874659177322184916,
    114.320220915452077488,
    116.226680321519014781,
    118.790782866984434032,
    121.370125002420827731,
    122.946829294779587680,
    124.256818554745170468,
    127.516683880032820844,
    129.578704199942454707,
    131.087688531234734286,
    133.497737203438763024,
    134.756509753739464277,
    138.116042055109654404,
    139.736208952121733483,
    141.123707404986613733,
    143.111845808210095141,
    146.000982487796958436,
    147.422765343862449805,
    150.053520421293539057,
    150.925257612036869560,
    153.024693811102533238,
    156.112909294828481050,
    157.597591818086325456,
    158.849988171612533893,
    161.188964138252699955,
    163.030709687742022940,
    165.537069188725011000,
    167.184439886671619386,
    169.094515418692528690,
    169.911976479040037254,
    173.411536519775561848,
    174.754191523475042920,
    176.441434298029177218,
    178.377407776560752459,
    179.916484020477898931,
    182.207078484645522927,
    184.874467848459375758,
    185.598783234104090099,
    187.228922583743635028,
    189.416158656527644556,
    192.026656362468018967,
    193.079726603478564756,
    195.265396680154078100,
    196.876481841250985980,
    198.015309676470218430,
    201.264751788001823100,
    202.493594514698426610,
    204.189671803397678600,
    205.394697202519293000,
    207.906258888737480000,
    209.576509717744700000,
    211.690862176839300000,
    213.347919360259300000,
    214.547044783131700000,
    216.169538508823700000,
    219.067596349290900000,
    220.714918839485000000,
    221.430705555517600000,
    224.007000255654500000,
    224.983324670064700000,
    227.421444280578900000,
    229.337413306047200000,
    231.250188700627900000,
    231.987235253453700000,
    233.693404179614200000,
    236.524229665565700000,
]


# ---------------------------------------------------------------------------
# LMFDB fetch helpers
# ---------------------------------------------------------------------------

_LMFDB_BASE = "https://www.lmfdb.org/api/riemann_zero/"
_REQUEST_TIMEOUT = 15    # seconds
_PAGE_SIZE = 100         # zeros per LMFDB API page


def _fetch_from_lmfdb(n: int) -> Optional[List[float]]:
    """Fetch the first n zeros from the LMFDB API.

    The LMFDB riemann_zero endpoint supports pagination via `_offset` and
    `_limit`.  We collect pages until we have n zeros or exhaust the source.

    Args:
        n: Number of zeros to request.

    Returns:
        Sorted list of imaginary parts (t_n > 0), or None on any failure.
    """
    zeros: List[float] = []
    offset = 0

    while len(zeros) < n:
        batch = min(_PAGE_SIZE, n - len(zeros))
        params = {
            "_limit": batch,
            "_offset": offset,
            "_format": "json",
        }
        try:
            resp = requests.get(
                _LMFDB_BASE,
                params=params,
                timeout=_REQUEST_TIMEOUT,
            )
            resp.raise_for_status()
            payload = resp.json()
        except requests.RequestException as exc:
            logger.warning("LMFDB fetch failed at offset %d: %s", offset, exc)
            return None
        except ValueError as exc:
            logger.warning("LMFDB JSON parse error at offset %d: %s", offset, exc)
            return None

        # LMFDB wraps results in {"data": [...]} or {"results": [...]}
        data = payload.get("data") or payload.get("results") or []
        if not data:
            if isinstance(payload, list):
                data = payload
            else:
                logger.warning(
                    "Unexpected LMFDB response schema: %s", list(payload.keys())
                )
                return None

        fetched_batch: List[float] = []
        for entry in data:
            if isinstance(entry, dict):
                t = entry.get("im") or entry.get("t") or entry.get("zero")
            elif isinstance(entry, (int, float)):
                t = float(entry)
            else:
                continue
            if t is not None:
                try:
                    fetched_batch.append(float(t))
                except (TypeError, ValueError):
                    pass

        zeros.extend(fetched_batch)
        offset += batch

        if len(fetched_batch) < batch:
            # API returned fewer than requested — source exhausted
            break

    if not zeros:
        return None

    zeros.sort()
    return zeros[:n]


# ---------------------------------------------------------------------------
# Cache helpers
# ---------------------------------------------------------------------------


def _cache_path(n: int) -> Path:
    return _DATA_DIR / f"zeros_first_{n}.json"


def _load_cache(n: int) -> Optional[List[float]]:
    """Load zeros from local cache if it exists and is valid.

    Args:
        n: Expected minimum number of zeros in cache.

    Returns:
        List of n floats, or None if cache is missing or insufficient.
    """
    path = _cache_path(n)
    if not path.exists():
        return None
    try:
        with open(path, "r", encoding="utf-8") as fh:
            obj = json.load(fh)
        zeros = obj.get("zeros", [])
        if len(zeros) < n:
            logger.debug(
                "Cache for n=%d is short (%d entries); ignoring.", n, len(zeros)
            )
            return None
        logger.info("Loaded %d zeros from cache: %s", len(zeros), path)
        return [float(z) for z in zeros[:n]]
    except (json.JSONDecodeError, KeyError, ValueError) as exc:
        logger.warning("Cache read failed (%s): %s", path, exc)
        return None


def _save_cache(n: int, zeros: List[float], source: str) -> None:
    """Persist zeros to a JSON cache file.

    Args:
        n:      Number of zeros (used in filename).
        zeros:  List of imaginary parts to store.
        source: Human-readable label for fetch origin.
    """
    path = _cache_path(n)
    payload = {
        "n": n,
        "fetched": len(zeros),
        "source": source,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "zeros": zeros,
    }
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
        logger.info("Cached %d zeros to %s", len(zeros), path)
    except OSError as exc:
        logger.warning("Could not write cache %s: %s", path, exc)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def fetch_riemann_zeros(n: int) -> List[float]:
    """Return the first n nontrivial Riemann zeros (imaginary parts, t_n > 0).

    Fetch strategy (in order of preference):
        1. Local cache  (data/zeros_first_{n}.json) — fastest, fully offline
        2. LMFDB public API  (https://www.lmfdb.org/api/riemann_zero/)
        3. Odlyzko embedded fallback (first 100 zeros, always available)

    For n > 100 without API access, a RuntimeError is raised with
    instructions for providing a manual cache file.

    Args:
        n: Number of zeros to fetch. Must be >= 1.

    Returns:
        Sorted list of n floats representing imaginary parts of zeros.
        Indexing is 1-based in convention: result[0] = t_1 = 14.1347...

    Raises:
        ValueError:   If n < 1.
        RuntimeError: If all fetch strategies fail and n > len(fallback).

    Examples:
        >>> zeros = fetch_riemann_zeros(5)
        >>> [round(z, 4) for z in zeros]
        [14.1347, 21.022, 25.0109, 30.4249, 32.9351]
    """
    if n < 1:
        raise ValueError(f"n must be >= 1, got {n}")

    # 1. Try local cache
    cached = _load_cache(n)
    if cached is not None:
        return cached

    # 2. Try LMFDB API
    logger.info("Fetching %d zeros from LMFDB...", n)
    lmfdb_zeros = _fetch_from_lmfdb(n)
    if lmfdb_zeros is not None and len(lmfdb_zeros) >= n:
        result = lmfdb_zeros[:n]
        _save_cache(n, result, source="lmfdb")
        return result
    if lmfdb_zeros:
        logger.warning(
            "LMFDB returned only %d zeros (requested %d).", len(lmfdb_zeros), n
        )

    # 3. Odlyzko fallback
    logger.warning(
        "LMFDB unavailable or insufficient. Falling back to embedded Odlyzko table."
    )
    fallback = sorted(ODLYZKO_FIRST_100)

    if n <= len(fallback):
        result = fallback[:n]
        _save_cache(n, result, source="odlyzko_embedded")
        return result

    # Merge partial LMFDB result with Odlyzko if possible
    if lmfdb_zeros:
        merged = sorted(set(lmfdb_zeros) | set(fallback))[:n]
        if len(merged) >= n:
            _save_cache(n, merged, source="lmfdb+odlyzko")
            return merged

    raise RuntimeError(
        f"Could not obtain {n} Riemann zeros.\n"
        f"LMFDB is unavailable and the embedded Odlyzko table has only "
        f"{len(fallback)} entries.\n"
        f"Provide a cache file at:\n"
        f"  {_cache_path(n)}\n"
        f"with structure: {{\"zeros\": [t1, t2, ...]}}"
    )


def zero_index_range(zeros: List[float]) -> dict:
    """Return summary statistics for a list of zeros.

    Args:
        zeros: List of imaginary parts t_n.

    Returns:
        Dict with keys: count, min, max, mean, median.
    """
    import statistics as _stats

    return {
        "count": len(zeros),
        "min": min(zeros),
        "max": max(zeros),
        "mean": _stats.mean(zeros),
        "median": _stats.median(zeros),
    }


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import argparse

    logging.basicConfig(level=logging.INFO)
    parser = argparse.ArgumentParser(description="Fetch Riemann zeros")
    parser.add_argument(
        "--n", type=int, default=50, help="Number of zeros to fetch (default: 50)"
    )
    args = parser.parse_args()

    zeros = fetch_riemann_zeros(args.n)
    print(f"Fetched {len(zeros)} zeros.")
    print(f"First 5: {zeros[:5]}")
    print(f"Last  5: {zeros[-5:]}")
    print(zero_index_range(zeros))
