"""
Pathfinding Module.

This module provides algorithms and utilities for finding paths through mazes.
Its primary purpose is to find the shortest valid path from the maze entry point
to the exit point, which is required for both validation (ensuring connectivity)
and output (providing the solution path in the output file).

The module consists of:
- bfs: Implements Breadth-First Search (BFS) algorithm to find the shortest path
  between two points in the maze. BFS is optimal for unweighted graphs and
  guarantees the shortest path. The algorithm respects maze walls and only
  traverses through open passages
- path_formatter: Converts a path (list of coordinates) into a human-readable
  direction string using cardinal directions (N, E, S, W). This formatted string
  is written to the output file as the solution path

Together, these components ensure that every generated maze has a valid solution
and that this solution can be represented in the required output format.
"""

from src.pathfinding.path_bfs import solve_bfs

__all__ = [
    "solve_bfs",
]
