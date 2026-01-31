import curses
import time


class Visualizer:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        curses.init_pair(8, curses.COLOR_BLUE, curses.COLOR_BLACK)  #
        curses.init_pair(9, curses.COLOR_MAGENTA, curses.COLOR_BLACK)

    def animate_path(self, path: list, maze_start_y: int,
                     maze_start_x: int, entry: tuple, visual: bool):
        if not path:
            return

        for i, (row, col) in enumerate(path):
            if (col, row) == entry:  # Skip entry cell
                continue
            sy = maze_start_y + 1 + (row * 2)
            sx = maze_start_x + 2 + (col * 4)

            try:
                self.stdscr.addstr(sy, sx, "●",
                                   curses.color_pair(9) | curses.A_BOLD)
                if visual:
                    self.stdscr.refresh()
                    time.sleep(0.009)

                if i < len(path) - 1:
                    self.stdscr.addstr(sy, sx, "●", curses.color_pair(9))
            except curses.error:
                pass
