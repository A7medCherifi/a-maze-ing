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


class Maze:
    def __init__(self, width, height, entry, exit):
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.visited = set()

        self.grid = [[Cell(r, c) for c in range(width)] for r in range(height)]

    def reset(self):
        self.visited.clear()
        for row in self.grid:
            for cell in row:
                cell.walls = {
                    'north': True,
                    'east': True,
                    'south': True,
                    'west': True
                }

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

    def check_for_cross_corner(self, y, x):
        cell1 = self.grid[y][x]
        cell2 = self.grid[y][x + 1]
        cell3 = self.grid[y + 1][x]

        S1 = cell1.walls['south']
        E1 = cell1.walls['east']
        S2 = cell2.walls['south']
        E3 = cell3.walls['east']

        match (S1, E1, S2, E3):
            case (True, True, True, True):
                return "╬"
            case (True, True, False, False):
                return "╝"
            case (False, True, True, False):
                return "╚"
            case (True, False, False, True):
                return "╗"
            case (False, False, True, True):
                return "╔"
            case (True, True, False, True):
                return "╣"
            case (False, True, False, True):
                return "║"
            case (False, True, True, True):
                return "╠"
            case (True, False, True, True):
                return "╦"
            case (True, False, True, False):
                return "═"
            case (True, True, True, False):
                return "╩"
            case _ if S1 or S2:
                return "═"
            case _ if E1 or E3:
                return "║"
        return ""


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

            if options:
                next_y, next_x = random.choice(options)
                stack.append((y, x))
                self.apply_the_move(y, x, next_y, next_x)
                y = next_y
                x = next_x
                self.visited.add((y, x))
                total_visit += 1

            elif stack:
                y, x = stack.pop()
            else:
                break


    def draw(self, stdscr):

        maze_info = f"Maze: {self.width}x{self.height}"
        maze_ex = f"Entry: {self.entry} | Exit: {self.exit}"

        generate_new = "(G): Generate a new Maze"
        show_path = "(S): Show/Hide path form entry to exit"
        maze_color = "(C): Rotate maze colors"
        quit_maze = "(Q): Quit"

        max_y, max_x = stdscr.getmaxyx()

        maze_h = self.height * 2 + 6
        maze_w = self.width * 5

        start_y = int((max_y / 2) - (maze_h / 2))
        start_x = int((max_x / 2) - (maze_w / 2))

        info_block = int(start_y + (self.height * 2) + 1)

        title_a = int(start_x + (maze_w / 2) - (len(maze_ex) / 2))
        title_b = int(start_x + (maze_w / 2) - (len(maze_info) / 2))

        stdscr.addstr(start_y - 3, title_b, maze_info)
        stdscr.addstr(start_y - 2, title_a, maze_ex)

        stdscr.addstr(info_block + 1, start_x + 2, show_path)
        stdscr.addstr(info_block + 2, start_x + 2, generate_new)
        stdscr.addstr(info_block + 3, start_x + 2, maze_color)
        stdscr.addstr(info_block + 4, start_x + 2, quit_maze)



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
        stdscr.clear()

        # stdscr.addstr(1, 2, f"Maze: {width}x{height}")
        # stdscr.addstr(2, 2, f"Entry: ({entry_x}, {entry_y}) | Exit: ({exit_x}, {exit_y})")

        maze.draw(stdscr)
        stdscr.refresh()

        key = stdscr.getch()
        if key == ord('q') or key == ord('Q'):
            break
        if key == ord('g') or key == ord('G'):
            maze.reset()
            maze.generate()


def main():
    if len(sys.argv) < 3:
        print("Note: Using config.txt file")

    try:
        curses.wrapper(main_curses)
    except KeyboardInterrupt:
        print("\nExited.")

if __name__ == "__main__":
    main()














