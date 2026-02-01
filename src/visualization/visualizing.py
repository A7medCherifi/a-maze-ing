import curses
import time
from typing import List, Tuple, Any

class Visualizer:
    """Handles the terminal-based visual representation of the maze.
    Attributes: stdscr (Any): The curses window object for rendering."""

    def __init__(self, stdscr: Any) -> None:
        """Initialize visualizer and set up color pairs for the path."""
        self.stdscr = stdscr
        curses.init_pair(8, curses.COLOR_BLUE, curses.COLOR_BLACK)
        curses.init_pair(9, curses.COLOR_MAGENTA, curses.COLOR_BLACK)

    def animate_path(
            self,
            path: List[Tuple[int, int]],
            maze_start_y: int,
            maze_start_x: int,
            entry: Tuple[int, int],
            visual: bool
    ) -> None:
        """Animates the solution path using point markers on the grid."""
        if not path:
            return

        for i, (row, col) in enumerate(path):
            if (col, row) == entry:
                continue
            sy = maze_start_y + 1 + (row * 2)
            sx = maze_start_x + 2 + (col * 4)

            try:
                # Draws the current head of the path in Magenta
                self.stdscr.addstr(sy, sx, "●",
                                   curses.color_pair(9) | curses.A_BOLD)
                if visual:
                    self.stdscr.refresh()
                    time.sleep(0.003)

                # Leaves the point behind in Blue
                if i < len(path) - 1:
                    self.stdscr.addstr(sy, sx, "●", curses.color_pair(8))
            except curses.error:
                pass