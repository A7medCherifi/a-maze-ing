import curses
import sys


class Cell:
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3

    def __init__(self, row, col):
        self.row = row
        self.col = col

        self.walls = {
            'north': True,
            'east': True,
            'south': True,
            'west': True
        }
        # self.visited = False


class Maze:
    def __init__(self, width, height, entry, exit):
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit

        self.grid = [[Cell(r, c) for c in range(width)] for r in range(height)]

    def get_cell(self, x, y):
        """Get cell at position (x=col, y=row)"""
        return self.grid[y][x]

    def draw(self, stdscr):


        start_y = 3
        start_x = 2

        stdscr.addstr(0, 2, f"Maze: {self.width}x{self.height}")
        stdscr.addstr(1, 2, f"Entry: {self.entry} | Exit: {self.exit}")

        curses.start_color()
        curses.use_default_colors()

        curses.init_pair(1, curses.COLOR_RED, -1)
        curses.init_pair(2, curses.COLOR_GREEN, -1)
        stdscr.clear()

        # Draw top border
        line = "╔"
        for c in range(self.width):
            line += "════"
            if c < self.width - 1:
                line += "╦"
        line += "╗"
        stdscr.addstr(start_y, start_x, line)

        # Draw each row
        for r in range(self.height):
            y = start_y + 1 + (r * 2)
            line = "║"
            for c in range(self.width):
                cell = self.grid[r][c]
                if (c, r) == self.entry:
                    content = " E  "
                elif (c, r) == self.exit:
                    content = "  X "
                else:
                    content = "    "
                line += content
                if cell.walls['east']:
                    line += "║"
                else:
                    line += " "

            stdscr.addstr(y, start_x, line)

            # Draw horizontal border below this row
            if r < self.height - 1:
                line = "╠"
                for c in range(self.width):
                    cell = self.grid[r][c]
                    if cell.walls['south']:
                        line += "════"
                    else:
                        line += "    "

                    if c < self.width - 1:
                        line += "╬"
                line += "╣"
                stdscr.addstr(y + 1, start_x, line)

        y = start_y + 1 + (self.height * 2) - 1
        line = "╚"
        for c in range(self.width):
            line += "════"
            if c < self.width - 1:
                line += "╩"
        line += "╝"
        stdscr.addstr(y, start_x, line)
        stdscr.refresh()


def read_config(config_file):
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


def main_curses(stdscr):
    curses.curs_set(0)
    stdscr.keypad(True)

    config = read_config('config.txt')

    width = int(config['WIDTH'])
    height = int(config['HEIGHT'])
    entry_x, entry_y = map(int, config['ENTRY'].split(','))
    exit_x, exit_y = map(int, config['EXIT'].split(','))

    maze = Maze(width, height, (entry_x, entry_y), (exit_x, exit_y))

    while True:
        maze.draw(stdscr)
        key = stdscr.getch()
        if key == ord('q') or key == ord('Q'):
            break


def main():
    if len(sys.argv) < 3:
        print("Note: Using config.txt file")

    try:
        curses.wrapper(main_curses)
    except KeyboardInterrupt:
        print("\nExited.")

if __name__ == "__main__":
    main()














