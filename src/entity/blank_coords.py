"""Blank cell coordinate discovery (1-index, row-major)."""

from __future__ import annotations

from entity.constants import BLANK_CELL, GRID_SIZE


def find_blank_coords(grid: list[list[int]]) -> list[tuple[int, int]]:
    """Return (row, col) pairs for blank cells in row-major scan order (1-index)."""
    coords: list[tuple[int, int]] = []
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if grid[row][col] == BLANK_CELL:
                coords.append((row + 1, col + 1))
    return coords
