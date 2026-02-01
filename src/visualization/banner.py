import curses
import time
from typing import Any


def banner(stdscr: Any) -> None:

    banner_str = """
 █████╗ ███╗   ███╗ █████╗ ███████╗███████╗██╗███╗   ██╗ ██████╗
██╔══██╗████╗ ████║██╔══██╗╚══███╔╝██╔════╝██║████╗  ██║██╔════╝
███████║██╔████╔██║███████║  ███╔╝ █████╗  ██║██╔██╗ ██║██║  ███╗
██╔══██║██║╚██╔╝██║██╔══██║ ███╔╝  ██╔══╝  ██║██║╚██╗██║██║   ██║
██║  ██║██║ ╚═╝ ██║██║  ██║███████╗███████╗██║██║ ╚████║╚██████╔╝
╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝
    """
    max_y, max_x = stdscr.getmaxyx()
    # Get the size of Maze
    banner_h = 6
    banner_w = 62

    # Get where the maze should start drawing
    start_y = int((max_y / 2) - (banner_h / 2)) - 6
    start_y = int((max_y / 2) - (banner_h / 2)) - 6
    start_x = int((max_x / 2) - (banner_w / 2))

    stdscr.clear()

    line = banner_str.split('\n')
    curses.start_color()
    curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)
    for i, txt in enumerate(line):
        stdscr.addstr(start_y + i, start_x, txt, curses.color_pair(1))
        time.sleep(0.2)
        stdscr.refresh()
    time.sleep(2)
