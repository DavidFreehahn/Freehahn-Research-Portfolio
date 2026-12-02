"""
pentagonal.py
=============
Generalized pentagonal number generator and proximity utilities.

Generalized pentagonal numbers are defined by Euler's pentagonal number theorem:
    omega(k) = k(3k - 1) / 2   for k in {..., -2, -1, 1, 2, ...}

The sequence begins: 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, ...

These numbers appear in Euler's partition function recurrence and are
mathematically significant across combinatorics and number theory.

This module provides:
    - generalized_pentagonal_numbers: enumerate all omega(k) up to a limit
    - proximity_map: test integer proximity to pentagonal numbers

Usage:
    from src.pentagonal import generalized_pentagonal_numbers, proximity_map

    pentagons = generalized_pentagonal_numbers(1000)
    mask, distances = proximity_map(range(1000), pentagons, radius=1)
"""

from __future__ import annotations

import math
from typing import List, Tuple


# ---------------------------------------------------------------------------
# Core generator
# ---------------------------------------------------------------------------


def generalized_pentagonal_numbers(limit_n: int) -> List[int]:
    """Return sorted list of generalized pentagonal numbers <= limit_n.

    Iterates k = 1, -1, 2, -2, 3, -3, ... and computes:
        omega(k) = k * (3k - 1) // 2

    Stops when omega(k) > limit_n for both positive and negative k at
    a given |k| magnitude.

    Args:
        limit_n: Upper bound (inclusive). Must be a positive integer.

    Returns:
        Sorted list of unique generalized pentagonal numbers in [1, limit_n].

    Raises:
        ValueError: If limit_n < 1.

    Examples:
        >>> generalized_pentagonal_numbers(30)
        [1, 2, 5, 7, 12, 15, 22, 26]
        >>> generalized_pentagonal_numbers(1)
        [1]
    """
    if limit_n < 1:
        raise ValueError(f"limit_n must be >= 1, got {limit_n}")

    results: set[int] = set()
    k = 1

    while True:
        # Positive k
        pos_val = k * (3 * k - 1) // 2
        # Negative k: omega(-k) = k*(3k+1)//2
        neg_val = k * (3 * k + 1) // 2

        if pos_val > limit_n and neg_val > limit_n:
            # Both arms exceed the limit; generation complete
            break

        if pos_val <= limit_n:
            results.add(pos_val)
        if neg_val <= limit_n:
            results.add(neg_val)

        k += 1

    return sorted(results)


# ---------------------------------------------------------------------------
# Proximity map
# ---------------------------------------------------------------------------


def proximity_map(
    indices: List[int],
    pentagonals: List[int],
    radius: int = 1,
) -> Tuple[List[bool], List[int]]:
    """Determine proximity of each index to the nearest pentagonal number.

    For each value in `indices`, computes the minimum absolute distance to
    any value in `pentagonals` and tests whether that distance <= `radius`.

    Args:
        indices:    List of integer indices to test.
        pentagonals: Sorted list of pentagonal numbers (from
                     generalized_pentagonal_numbers).
        radius:     Maximum allowed distance to count as "near" a pentagonal
                    number. Default 1 (touching or adjacent).

    Returns:
        A tuple (mask, distances) where:
            mask      - List[bool], True if index is within radius of a
                        pentagonal number.
            distances - List[int], minimum absolute distance from each index
                        to the nearest pentagonal number. Returns math.inf
                        (cast to int as sys.maxsize) if pentagonals is empty.

    Raises:
        ValueError: If radius < 0.

    Examples:
        >>> pentagons = generalized_pentagonal_numbers(30)
        >>> mask, dists = proximity_map([1, 3, 5, 10], pentagons, radius=1)
        >>> mask
        [True, False, True, False]
        >>> dists
        [0, 1, 0, 2]
    """
    if radius < 0:
        raise ValueError(f"radius must be >= 0, got {radius}")

    if not pentagonals:
        # No pentagonals; all distances infinite, no hits
        return [False] * len(indices), [2**31] * len(indices)

    pset = sorted(pentagonals)
    mask: List[bool] = []
    distances: List[int] = []

    for idx in indices:
        dist = _nearest_distance(idx, pset)
        mask.append(dist <= radius)
        distances.append(dist)

    return mask, distances


def _nearest_distance(value: int, sorted_list: List[int]) -> int:
    """Binary-search the nearest element in a sorted list and return distance.

    Args:
        value:       The query integer.
        sorted_list: A sorted list of integers.

    Returns:
        Minimum absolute distance to any element in sorted_list.
    """
    lo, hi = 0, len(sorted_list) - 1

    # Binary search for insertion point
    while lo < hi:
        mid = (lo + hi) // 2
        if sorted_list[mid] < value:
            lo = mid + 1
        else:
            hi = mid

    # lo is now the insertion index; check lo and lo-1
    candidates = [sorted_list[lo]]
    if lo > 0:
        candidates.append(sorted_list[lo - 1])

    return min(abs(value - c) for c in candidates)


# ---------------------------------------------------------------------------
# Unit tests (run with: python -m pytest src/pentagonal.py -v)
# ---------------------------------------------------------------------------


def _run_tests() -> None:
    """Internal smoke-test runner; call from __main__ or pytest."""
    # --- generalized_pentagonal_numbers ---

    # First 8 generalized pentagonal numbers
    expected_30 = [1, 2, 5, 7, 12, 15, 22, 26]
    result = generalized_pentagonal_numbers(30)
    assert result == expected_30, f"Expected {expected_30}, got {result}"

    # Edge: limit exactly on a pentagonal value
    assert 22 in generalized_pentagonal_numbers(22)
    assert 22 not in generalized_pentagonal_numbers(21)

    # Edge: limit = 1 (smallest pentagonal is omega(1)=1)
    assert generalized_pentagonal_numbers(1) == [1]

    # Edge: limit = 2 (omega(-1) = 2)
    assert generalized_pentagonal_numbers(2) == [1, 2]

    # Verify formula for larger values
    pents = generalized_pentagonal_numbers(500)
    for val in pents:
        # val must be representable as k(3k-1)//2 or k(3k+1)//2 for some k>=1
        found = False
        for k in range(1, 200):
            if k * (3 * k - 1) // 2 == val or k * (3 * k + 1) // 2 == val:
                found = True
                break
        assert found, f"{val} is not a valid generalized pentagonal number"

    # ValueError on bad input
    try:
        generalized_pentagonal_numbers(0)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass

    # --- proximity_map ---

    pentagons = generalized_pentagonal_numbers(30)
    # [1, 2, 5, 7, 12, 15, 22, 26]

    # Exact hits (distance 0)
    mask, dists = proximity_map([1, 5, 12, 26], pentagons, radius=0)
    assert mask == [True, True, True, True], f"Exact hits failed: {mask}"
    assert dists == [0, 0, 0, 0], f"Exact distances failed: {dists}"

    # Radius 1
    mask, dists = proximity_map([1, 3, 5, 10], pentagons, radius=1)
    # 1 -> dist 0 (hit), 3 -> nearest is 2 or 5 -> dist 1 (hit),
    # 5 -> dist 0 (hit), 10 -> nearest 7 or 12 -> dist 2 (miss)
    assert mask == [True, True, True, False], f"Radius-1 mask failed: {mask}"
    assert dists[0] == 0
    assert dists[1] == 1
    assert dists[2] == 0
    assert dists[3] == 2

    # Empty pentagonals
    mask, dists = proximity_map([1, 2, 3], [], radius=1)
    assert mask == [False, False, False]

    # Radius ValueError
    try:
        proximity_map([1], pentagons, radius=-1)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass

    print("All tests passed.")


if __name__ == "__main__":
    _run_tests()

    # Quick demonstration
    pents = generalized_pentagonal_numbers(100)
    print(f"Generalized pentagonals up to 100: {pents}")
    indices = list(range(1, 101))
    mask, dists = proximity_map(indices, pents, radius=1)
    hits = [i for i, m in zip(indices, mask) if m]
    print(f"Indices within radius=1 of a pentagonal: {hits}")
    density = sum(mask) / len(mask)
    print(f"Density: {density:.3f}")
