"""
Maze Generation and Structure Module.

This is the core module of the project, handling all aspects of maze creation,
structure, and validation. It contains the data structures that represent the
maze grid and implements the algorithms that generate random, valid mazes.

The module consists of:
- grid: Defines the maze data structure as a 2D grid of cells, where each cell
  can have walls on its four sides (North, East, South, West). Provides methods
  to manipulate cells, add/remove walls, and query the maze structure
- generator: Implements maze generation algorithms (like Recursive Backtracker)
  that create random mazes with guaranteed connectivity and proper wall structure.
  Supports seeded random generation for reproducibility
- pattern: Creates the special "42" pattern requirement by identifying suitable
  cells in the maze and closing all their walls to form a visible pattern
- validator: Ensures generated mazes meet all project requirements including
  connectivity, no isolated cells, no large open areas (3x3), wall consistency
  between neighboring cells, and perfect maze property when required

This module is designed to be self-contained and reusable in other projects
that need maze generation functionality.
"""

from src.maze.maze import Maze, Cell
from src.maze.generator import generate_maze
from src.maze.draw_42 import draw_42_on_maze, Pattern42
from src.maze.encode_maze import encode_maze_hex
from src.maze.imperfect_maze import imperfect_maze

__all__ = [
    "Maze",
    "Cell",
    "generate_maze",
    "draw_42_on_maze",
    "Pattern42",
    "encode_maze_hex",
    "imperfect_maze"
]
