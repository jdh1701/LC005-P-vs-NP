#!/usr/bin/env python3
"""Exact triangular lower-bound witness for the q=3 finite instance.

The selected rows and columns form a unit upper-triangular observed pattern:
the diagonal is fixed to one and every entry strictly above it is fixed to
zero.  Every completion therefore contains an invertible 8 by 8 submatrix and
has rank at least eight over every field.
"""

from __future__ import annotations

import itertools

ANCHOR8 = (3, 51, 35, 43, 5, 53, 6, 7)


def bits3(x: int) -> tuple[int, int, int]:
    return tuple((x >> s) & 1 for s in range(3))


def hamming(x: int, y: int) -> int:
    return sum(a != b for a, b in zip(bits3(x), bits3(y)))


def a_of(i: int) -> int:
    return i // 8


def d_of(i: int) -> int:
    return i % 8


def verify_anchor() -> None:
    assert len(ANCHOR8) == len(set(ANCHOR8)) == 8
    for i, row in enumerate(ANCHOR8):
        for j in range(i, 8):
            col = ANCHOR8[j]
            assert hamming(d_of(row), a_of(col)) > 1
            assert (row == col) == (i == j)


def maximum_triangular_witness_length() -> int:
    states = tuple(
        8 * a + d
        for a, d in itertools.product(range(8), repeat=2)
        if hamming(d, a) > 1
    )
    forward = {
        s: frozenset(
            t for t in states if t != s and hamming(d_of(s), a_of(t)) > 1
        )
        for s in states
    }
    best = 0

    def search(length: int, candidates: frozenset[int]) -> None:
        nonlocal best
        best = max(best, length)
        if length + len(candidates) <= best:
            return
        for state in candidates:
            search(length + 1, (candidates - {state}) & forward[state])

    for state in states:
        search(1, forward[state])
    return best


if __name__ == "__main__":
    verify_anchor()
    maximum = maximum_triangular_witness_length()
    assert maximum == 8
    print({"anchor": ANCHOR8, "lower_bound": 8, "method_maximum": maximum})
