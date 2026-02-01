"""
Visualization Module.

This module provides capabilities for displaying mazes visually, allowing users
to see the generated maze structure, walls,
entry/exit points, and solution paths.
It supports interactive features like regenerating mazes,
toggling path visibility,
and customizing display colors.

The module consists of:
- ascii_display: Renders the maze in the terminal using ASCII characters to
  represent walls, corridors, entry, exit, and the solution path. Handles the
  conversion from the maze's internal grid structure to visual representation
  using box-drawing characters or simple ASCII art.
  Implements user interaction
  handlers for keyboard input to trigger actions like regeneration
- color_manager: Manages ANSI color codes for terminal output,
  allowing different
  maze elements (walls, paths, entry, exit, "42" pattern) to be displayed in
  customizable colors. Provides methods to set and apply colors to text strings

Together, these components create an interactive terminal-based user interface
for exploring and visualizing the generated mazes, making the project more
engaging and useful for debugging and demonstration purposes.
"""

from src.visualization.visualizing import Visualizer
from src.visualization.banner import banner

__all__ = [
    "Visualizer",
    "banner"
]
