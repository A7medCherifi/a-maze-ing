import curses
import random
import sys

from typing import List, Tuple, Any, Dict
from src.maze import (Maze, draw_42_on_maze,
                      generate_maze, encode_maze_hex, imperfect_maze)
from src.config import Parsing
from src.pathfinding import solve_bfs
from src.visualization import Visualizer, banner


def generate_and_get_path(stdscr: Any, maze: Maze, perfect: bool,
                          color: int, output_file: str,
                          animation: bool) -> list:
    """Generate the maze and get the path and also get the maze.txt"""
    generate_maze(stdscr, maze, color, animation)
    if not perfect:
        imperfect_maze(maze)

    path = solve_bfs(maze)
    txt = encode_maze_hex(maze, path)
    with open(output_file, 'w') as f:
        f.write(txt)
    return path


def main(stdscr: Any, config_file: str) -> None:

    """Main function that calls everything to display the maze perfectly"""
    curses.curs_set(0)
    curses.start_color()
    stdscr.keypad(True)

    parser = Parsing(config_file)
    conf: Dict[str, Any] = parser.parse()
    banner(stdscr)

    entry, ext = conf['ENTRY'], conf['EXIT']
    perfect = conf['PERFECT']
    output_file = conf['OUTPUT_FILE']
    maze = Maze(conf['WIDTH'], conf['HEIGHT'], conf['SEED'], entry, ext)
    message_42 = draw_42_on_maze(maze, ext, entry)
    path: List[Tuple[int, int]] = generate_and_get_path(stdscr, maze,
                                                        perfect, 7,
                                                        output_file, True)
    viz = Visualizer(stdscr)

    color = 7
    show_path = False

    while True:
        stdscr.clear()
        maze.draw(stdscr, color, message_42)
        max_y, max_x = stdscr.getmaxyx()
        maze_h = int(maze.height * 2 + 6)
        maze_w = int(maze.width * 4)
        start_y = int((max_y / 2) - (maze_h / 2))
        start_x = int((max_x / 2) - (maze_w / 2))

        if show_path and path:
            viz.animate_path(path, start_y, start_x, maze.entry, False)

        stdscr.refresh()

        key = stdscr.getch()
        if key in [ord('q'), ord('Q')]:
            break

        elif key in [ord('g'), ord('G')]:
            maze.reset()
            message_42 = draw_42_on_maze(maze, ext, entry)
            path = generate_and_get_path(stdscr, maze, perfect, color,
                                         output_file, False)

        elif key in [ord('c'), ord('C')]:
            color = random.randint(1, 8)

        elif key in [ord('s'), ord('S')]:
            show_path = not show_path
            if show_path and path:
                viz.animate_path(path, start_y, start_x, maze.entry, True)

            elif not path:
                stdscr.addstr(start_y - 4, start_x, "NO PATH FOUND!",
                              curses.color_pair(1) | curses.A_BOLD)
                stdscr.getch()
                show_path = False


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise Exception("invalid input, "
                            "please dummy add the config file only!")

        config_file = sys.argv[1]
        curses.wrapper(main, config_file)

    except KeyboardInterrupt:
        print("Exited, see you again Bye!\n")
    except curses.error:
        print("Error: The screen is too small !")
    except Exception as e:
        print(f"Error: {e}")
