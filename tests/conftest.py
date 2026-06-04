"""Shared pytest fixtures — MagicSquare_1004."""

from __future__ import annotations

import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent.parent / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from entity.constants import GRID_SIZE, MAGIC_CONSTANT, MAX_CELL_VALUE

import pytest


@pytest.fixture
def grid_g1() -> list[list[int]]:
    """G1: 4×4, 0이 2개, row-major → 1-index (2,2), (3,3)."""
    _ = (GRID_SIZE, MAGIC_CONSTANT, MAX_CELL_VALUE)
    return [
        [1, 2, 3, 4],
        [5, 0, 7, 8],
        [9, 10, 0, 12],
        [13, 14, 15, 16],
    ]
