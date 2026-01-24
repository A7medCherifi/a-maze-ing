import random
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
        self.visited = set()

        self.grid = [[Cell(r, c) for c in range(width)] for r in range(height)]

    def get_cell(self, y, x):
        """Get cell at position (x=col, y=row)"""
        return self.grid[y][x]


    def check_next_position(self, y, x, options):
        if x - 1 >= 0:
            if (y, x - 1) not in self.visited:
                options.append([y, x - 1])

        if x + 1 < self.width:
            if (y, x + 1) not in self.visited:
                options.append([y, x + 1])

        if y - 1 >= 0:
            if (y - 1, x) not in self.visited:
                options.append([y - 1, x])

        if y + 1 < self.height:
            if (y + 1, x) not in self.visited:
                options.append([y + 1, x])

    def apply_the_move(self, y, x, next_y, next_x):
        cell1 = self.get_cell(y, x)
        cell2 = self.get_cell(next_y, next_x)
        if (y - 1) == next_y:
            cell1.walls['north'] = False
            cell2.walls['south'] = False

        if (y + 1) == next_y:
            cell1.walls['south'] = False
            cell2.walls['north'] = False

        if (x - 1) == next_x:
            cell1.walls['west'] = False
            cell2.walls['east'] = False

        if (x + 1) == next_x:
            cell1.walls['east'] = False
            cell2.walls['west'] = False

    def check_for_cross_corner(self, y, x) -> str:
        cell1 = self.grid[y][x]
        cell2 = self.grid[y][x + 1]
        cell3 = self.grid[y + 1][x]

        line = ""
        if cell1.walls['south'] and cell1.walls['east']:
            if cell2.walls['south'] and cell3.walls['east']:
                line += "╬"
                return line
            if not cell2.walls['south'] and not cell3.walls['east']:
                line += "╝"
                return line
            if not cell2.walls['south'] and cell3.walls['east']:
                line += "╣"
                return line
        if not cell1.walls['south'] and cell1.walls['east']:
            if cell3.walls['east'] and not cell2.walls['south']:
                line += "║"
                return line
            if cell3.walls['east'] and cell2.walls['south']:
                line += "╠"
                return line
        if not cell1.walls['south'] and not cell1.walls['east']:
            if cell3.walls['east'] and cell2.walls['south']:
                line += "╔"
                return line
        if cell1.walls['south'] and not cell1.walls['east']:
            if cell2.walls['south'] and not cell3.walls['east']:
                line += "═"
                return line
        if not cell1.walls['south'] and cell1.walls['east']:
            if not cell3.walls['east'] and cell2.walls['south']:
                line += "╚"
                return line
        if not cell1.walls['east'] and cell1.walls['south']:
            if cell3.walls['east'] and not cell2.walls['south']:
                line += "╗"
                return line
            if cell3.walls['east'] and cell2.walls['south']:
                line += "╦"
                return line
        if cell1.walls['east'] and cell1.walls['south']:
            if cell2.walls['south'] and not cell3.walls['east']:
                line += "╩"
                return line
        if cell2.walls['south'] or cell1.walls['south']:
            line += "═"
            return line
        if cell1.walls['east'] or cell3.walls['east']:
            line += "║"
            return line
        return line


    def generate(self):
        stack = []
        total_visit = 0
        total_cells = self.height * self.width
        row = random.randrange(len(self.grid))
        col = random.randrange(len(self.grid[row]))

        y = row
        x = col
        self.visited.add((y, x))
        total_visit += 1

        while total_visit < total_cells:
            options = []
            self.check_next_position(y, x, options)

            if len(options) > 0:
                next_y, next_x = random.choice(options)
                stack.append((y, x))
                self.apply_the_move(y, x, next_y, next_x)
                y = next_y
                x = next_x
                self.visited.add((y, x))
                total_visit += 1

            else:
                if len(stack) == 0:
                    break
                y, x = stack.pop()


    def draw(self, stdscr):
        start_y = 3
        start_x = 2

        stdscr.addstr(0, 2, f"Maze: {self.width}x{self.height}")
        stdscr.addstr(1, 2, f"Entry: {self.entry} | Exit: {self.exit}")

        stdscr.clear()
        line = "╔"
        for c in range(self.width):
            cell = self.grid[0][c]
            line += "════"
            if c < self.width - 1:
                if cell.walls['east']:
                    line += "╦"
                else:
                    line += "═"
        line += "╗"
        stdscr.addstr(start_y, start_x, line)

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

            if r < self.height - 1:
                cell = self.grid[r][0]
                if cell.walls['south']:
                    line = "╠"
                else:
                    line = "║"
                for c in range(self.width):
                    cell = self.grid[r][c]
                    if cell.walls['south']:
                        line += "════"
                    else:
                        line += "    "
                    if c < self.width - 1:
                        test = self.check_for_cross_corner(r, c)
                        line += test
                if cell.walls['south']:
                    line += "╣"
                else:
                    line += "║"
                stdscr.addstr(y + 1, start_x, line)

        y = start_y + 1 + (self.height * 2) - 1
        line = "╚"
        for c in range(self.width):
            cell = self.grid[self.height - 1][c]
            line += "════"
            if c < self.width - 1:
                if cell.walls['east']:
                    line += "╩"
                else:
                    line += "═"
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
    maze.generate()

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














