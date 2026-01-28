import curses
import sys
import time
import random
# Imports
from src.maze.draw_42 import draw_42_on_maze
from src.config import Parsing
from src.maze.build_maze import Maze
from src.pathfinding.pathfinding import solve_bfs
from src.visualization.visualizing import Visualizer


def main(stdscr):

    curses.curs_set(0)
    curses.start_color()
    stdscr.keypad(True)


    try:
        parser = Parsing('config.txt')
        conf = parser.parse()
    except Exception as e:
        sys.exit(f"Config Error: {e}")

    maze = Maze(conf['WIDTH'], conf['HEIGHT'], conf['ENTRY'], conf['EXIT'])
    maze.generate()
    viz = Visualizer(stdscr)

    while True:
        stdscr.clear()


        maze.draw(stdscr, 9)


        max_y, max_x = stdscr.getmaxyx()
        maze_h = maze.height * 2 + 6
        maze_w = maze.width * 5


        start_y = int((max_y / 2) - (maze_h / 2))
        start_x = int((max_x / 2) - (maze_w / 2))

        stdscr.refresh()


        key = stdscr.getch()

        if key in [ord('q'), ord('Q')]:
            break

        elif key in [ord('g'), ord('G')]:
            maze.reset()
            maze.generate()

        elif key in [ord('s'), ord('S')]:
            path = solve_bfs(maze)

            if path:
                viz.animate_path(path, start_y, start_x)
                stdscr.getch()
            else:

                stdscr.addstr(start_y - 4, start_x, "NO PATH FOUND!", curses.color_pair(1) | curses.A_BOLD)
                stdscr.getch()


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")