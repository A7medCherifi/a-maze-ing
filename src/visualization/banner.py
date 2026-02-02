import curses
import time
from typing import Any


def banner(stdscr: Any) -> None:
    """The function that create the interface on first window"""
    banner_str = """
   ⠐⠗              ⠄⠀⣆                 ⠠⡧  ⠄          ⢺⠂        ⢀
           ⠄                    ⠄
                           ACHERIFI X ABOURACH
 █████╗       ███╗   ███╗ █████╗ ███████╗███████╗    ██╗███╗   ██╗ ██████╗
██╔══██╗      ████╗ ████║██╔══██╗╚══███╔╝██╔════╝    ██║████╗  ██║██╔════╝
███████║█████╗██╔████╔██║███████║  ███╔╝ █████╗█████╗██║██╔██╗ ██║██║  ███╗
██╔══██║╚════╝██║╚██╔╝██║██╔══██║ ███╔╝  ██╔══╝╚════╝██║██║╚██╗██║██║   ██║
██║  ██║      ██║ ╚═╝ ██║██║  ██║███████╗███████╗    ██║██║ ╚████║╚██████╔╝
╚═╝  ╚═╝      ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝    ╚═╝╚═╝  ╚═══╝ ╚═════╝
     ⠁       ⠐⠺⠂⠀                   ⠐⠗⠀⠀⠀⠀⠁
         ⠠              ⠀⠠⡧                                  ⠐⠺⠂⠄  ⠄
    """

    loading = "Loading "

    max_y, max_x = stdscr.getmaxyx()
    # Get the size of Maze
    banner_h = 11
    banner_w = 75

    # Get where the maze should start drawing
    start_y = int((max_y / 2) - (banner_h / 2)) - 6
    start_x = int((max_x / 2) - (banner_w / 2))

    loading_y = start_y + banner_h + 2
    loading_x = start_x + (banner_w // 2) - 20

    stdscr.clear()

    line = banner_str.split('\n')
    curses.start_color()
    curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)
    for i, txt in enumerate(line):
        stdscr.addstr(start_y + i, start_x, txt, curses.color_pair(1))
        time.sleep(0.2)
        stdscr.refresh()
    for j in range(1, 15):
        loading += "██"
        stdscr.addstr(loading_y, loading_x, loading, curses.color_pair(1))
        time.sleep(0.3)
        stdscr.refresh()
    time.sleep(1.1)
