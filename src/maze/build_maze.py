from src.maze import draw_42_on_maze
from src.pathfinding import solve_bfs
from src.maze import Maze
from src.maze import generate_maze
import random
import curses
import sys


def get_path_direction(y, x, next_y, next_x) -> str:

    if y - 1 == next_y:
        return "N"
    if y + 1 == next_y:
        return "S"
    if x - 1 == next_x:
        return "W"
    if x + 1 == next_x:
        return "E"
    return ""


def encode_maze(maze, path) -> str:
    """Convert the maze into hexadecimal"""

    line = ""
    path_direction = ""
    for r in range(maze.height):
        for c in range(maze.width):
            cell = maze.grid[r][c]
            value = 0
            if cell.walls['north']:
                value += 1
            if cell.walls['east']:
                value += 2
            if cell.walls['south']:
                value += 4
            if cell.walls['west']:
                value += 8
            line += format(value, 'X')
        line += "\n"

    for i in range(len(path) - 1):
        y, x = path[i]
        next_y, next_x = path[i + 1]
        path_direction += get_path_direction(y, x, next_y, next_x)

    line += "\n"
    etr_x, etr_y = maze.entry
    line += f"{etr_x},{etr_y}\n"

    ext_x, ext_y = maze.exit
    line += f"{ext_x},{ext_y}\n"

    line += path_direction

    return line


def read_config(config_file: str) -> dict:
    config = {}
    try:
        with open(config_file, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' in line:
                    key, value = line.split('=', 1)
                    config[key.strip()] = value.strip()
        return config
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)


def main_curses(stdscr: curses.window, config_file) -> None:
    """The main function that control the Maze"""
    curses.curs_set(0)
    stdscr.keypad(True)

    config = read_config(config_file)

    width = int(config['WIDTH'])
    height = int(config['HEIGHT'])
    entry_x, entry_y = map(int, config['ENTRY'].split(','))
    exit_x, exit_y = map(int, config['EXIT'].split(','))

    maze = Maze(width, height, (entry_x, entry_y), (exit_x, exit_y))

    ext = (exit_x, exit_y)
    entry = (entry_x, entry_y)
    message_42 = draw_42_on_maze(height, width, maze.grid, ext, entry)

    generate_maze(maze)
    path = solve_bfs(maze)
    txt = encode_maze(maze, path)
    with open('maze.txt', 'w') as f:
        f.write(txt)
    color = 7

    while True:
        stdscr.clear()
        maze.draw(stdscr, color, message_42)
        stdscr.refresh()

        key = stdscr.getch()
        if key == ord('q') or key == ord('Q'):
            break
        if key == ord('g') or key == ord('G'):
            maze.reset()
            message_42 = draw_42_on_maze(height, width, maze.grid, ext, entry)
            generate_maze(maze)
            path = solve_bfs(maze)
            txt = encode_maze(maze, path)
            with open('maze.txt', 'w') as f:
                f.write(txt)
        if key == ord('c') or key == ord('C'):
            color = random.randrange(1, 8)
            maze.draw(stdscr, color, message_42)


from src.maze import Pattern42
import curses
import sys
import traceback

def main():
    """Run the maze generator."""
    config_file = sys.argv[1]
    try:
        print(f"Loading config from: {config_file}")
        print("Starting maze generator...")

        # Pass config_file to main_curses
        curses.wrapper(main_curses, config_file)

    except Pattern42 as e:
        print(f"Pattern42 Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nExited by user.")
        sys.exit(0)
    except FileNotFoundError as e:
        print(f"File not found: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nError occurred: {e}")
        print("\nFull traceback:")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
