import curses
import time
from typing import List, Tuple, Any


class Visualizer:

    def __init__(self, stdscr: Any) -> None:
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
        if not path:
            return

        for i, (row, col) in enumerate(path):
            if (col, row) == entry:
                continue
            sy = maze_start_y + 1 + (row * 2)
            sx = maze_start_x + 2 + (col * 4)

            try:
                self.stdscr.addch(sy, sx, " ",
                                  curses.color_pair(9) | curses.A_REVERSE)
                if visual:
                    self.stdscr.refresh()
                    time.sleep(0.003)

                if i < len(path) - 1:
                    self.stdscr.addstr(sy, sx, "●", curses.color_pair(8))
            except curses.error:
                pass
