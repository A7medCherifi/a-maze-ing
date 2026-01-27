import curses
import time


class Visualizer:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        curses.init_pair(1, curses.COLOR_BLUE, curses.COLOR_BLACK)  #
        curses.init_pair(2, curses.COLOR_MAGENTA, curses.COLOR_BLACK)

    def animate_path(self, path, maze_start_y, maze_start_x):
        if not path:
            return
        for i, (row, col) in enumerate(path):
            sy = maze_start_y + 1 + (row * 2)
            sx = maze_start_x + 1 + (col * 5) + 2

            try:
                self.stdscr.addstr(sy, sx, "A", curses.color_pair(2) | curses.A_BOLD)
                self.stdscr.refresh()
                time.sleep(0.05)


                if i < len(path) - 1:
                    self.stdscr.addstr(sy, sx, "●", curses.color_pair(1))
            except:
                pass