import curses
import random
import sys
from src.maze import (Maze, draw_42_on_maze,
                      generate_maze, encode_maze_hex, imperfect_maze)
from src.config import Parsing
from src.pathfinding import solve_bfs
from src.visualization import Visualizer


def main(stdscr: curses.window, config_file: str):

    """Main function that calls everything to display the maze perfectly"""

    curses.curs_set(0)
    curses.start_color()
    stdscr.keypad(True)

    parser = Parsing(config_file)
    conf = parser.parse()

    entry, ext = conf['ENTRY'], conf['EXIT']
    maze = Maze(conf['WIDTH'], conf['HEIGHT'], entry, ext)

    message_42 = draw_42_on_maze(maze, ext, entry)
    generate_maze(maze)
    if not conf['PERFECT']:
        imperfect_maze(maze)

    path = solve_bfs(maze)
    txt = encode_maze_hex(maze, path)
    with open('maze.txt', 'w') as f:
        f.write(txt)
    viz = Visualizer(stdscr)
    current_color = 7

    while True:
        stdscr.clear()
        maze.draw(stdscr, current_color, message_42)

        max_y, max_x = stdscr.getmaxyx()
        maze_h = maze.height * 2 + 6
        maze_w = maze.width * 4
        start_y = int((max_y / 2) - (maze_h / 2))
        start_x = int((max_x / 2) - (maze_w / 2))

        stdscr.refresh()

        key = stdscr.getch()
        if key in [ord('q'), ord('Q')]:
            break
        elif key in [ord('g'), ord('G')]:
            maze.reset()
            message_42 = draw_42_on_maze(maze, ext, entry)
            generate_maze(maze)
            if not conf['PERFECT']:
                imperfect_maze(maze)
            path = solve_bfs(maze)
            txt = encode_maze_hex(maze, path)
            with open('maze.txt', 'w') as f:
                f.write(txt)
        elif key in [ord('c'), ord('C')]:
            current_color = random.randint(1, 8)

        elif key in [ord('s'), ord('S')]:
            path = solve_bfs(maze)

            if path:
                viz.animate_path(path, start_y, start_x, maze.entry)
                stdscr.getch()
            else:
                stdscr.addstr(start_y - 4, start_x, "NO PATH FOUND!",
                              curses.color_pair(1) | curses.A_BOLD)
                stdscr.getch()


if __name__ == "__main__":
    try:
        if not len(sys.argv) == 2:
            raise Exception("invalid input, "
                            "please dummy add the config file only!")

        config_file = sys.argv[1]
        if ".txt" not in config_file:
            raise Exception("mokhlwid ntaya!")

        curses.wrapper(main, config_file)

    except Exception as e:
        print(f"Error: {e}")
