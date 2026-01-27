from draw_42 import draw_42_on_maze, Pattern42
import random
import curses
import sys
import time


class Cell:
    """Data that each Cell has"""
    def __init__(self, row: int, col: int) -> None:
        """The data"""
        self.row = row
        self.col = col

        self.walls = {
            'north': True,
            'east': True,
            'south': True,
            'west': True,
            'inside': "   ",
            'is_42': False,
            'color': 6
        }


class Maze:
    """Class that create the Maze using Cells"""
    def __init__(self, width: int, height: int, etr: tuple, ex: tuple) -> None:
        self.width = width
        self.height = height
        self.entry = etr
        self.exit = ex
        self.visited = set()

        # The 2D array that has all the cells
        self.grid = [[Cell(r, c) for c in range(width)] for r in range(height)]

    def reset(self):
        """Reset the maze and close all walls again"""
        self.visited.clear() # Clear Visited positions
        for row in self.grid:
            for cell in row:
                cell.walls = {
                    'north': True,
                    'east': True,
                    'south': True,
                    'west': True,
                    'inside': "   ",
                    'is_42': False,
                    'color': 6
                }

    def get_cell(self, y: int, x: int) -> Cell:
        """Get cell at position (x=col, y=row)"""
        return self.grid[y][x]


    def check_next_position(self, y: int, x: int, options: list) -> None:
        """Check all the possible position that you can go"""

        if x - 1 >= 0:
            block_42 = self.grid[y][x - 1]
            if (y, x - 1) not in self.visited and not block_42.walls['is_42']: # If this position still didn't visite it
                options.append([y, x - 1]) # Add it into the 'list options'

        if x + 1 < self.width:
            block_42 = self.grid[y][x + 1]
            if (y, x + 1) not in self.visited  and not block_42.walls['is_42']: # If this position still didn't visite it
                options.append([y, x + 1]) # Add it into the 'list options'

        if y - 1 >= 0:
            block_42 = self.grid[y - 1][x]
            if (y - 1, x) not in self.visited and not block_42.walls['is_42']: # If this position still didn't visite it
                options.append([y - 1, x]) # Add it into the 'list options'

        if y + 1 < self.height:
            block_42 = self.grid[y + 1][x]
            if (y + 1, x) not in self.visited and not block_42.walls['is_42']: # If this position still didn't visite it
                options.append([y + 1, x]) # Add it into the 'list options'


    def apply_the_move(self, y: int, x: int, next_y: int, next_x: int) -> None:
        """Apply the moves of algorithm"""
        cell1 = self.get_cell(y, x) # Current Cell
        cell2 = self.get_cell(next_y, next_x) # Neighbor Cell

        # Remove the wall of cell and the neighbor
        if (y - 1) == next_y: # Means the next position is in top of current
            cell1.walls['north'] = False
            cell2.walls['south'] = False

        if (y + 1) == next_y: # Means the next position is in bottom of current
            cell1.walls['south'] = False
            cell2.walls['north'] = False

        if (x - 1) == next_x: # Means the next position is in left of current
            cell1.walls['west'] = False
            cell2.walls['east'] = False

        if (x + 1) == next_x: # Means the next position is in right of current
            cell1.walls['east'] = False
            cell2.walls['west'] = False


    def check_for_corners(self, y: int, x: int) -> str:
        """All possible ways of corners"""
        cell1 = self.grid[y][x]
        cell2 = self.grid[y][x + 1]
        cell3 = self.grid[y + 1][x]

        s1 = cell1.walls['south']
        e1 = cell1.walls['east']
        s2 = cell2.walls['south']
        e3 = cell3.walls['east']

        match (s1, e1, s2, e3):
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
            case _ if s1 or s2:
                return "═"
            case _ if e1 or e3:
                return "║"
        return ""


    def generate(self) -> None:
        """Algorithm that generate the maze"""
        stack = [] # stack to save the next moves
        total_visit = 0
        total_cells = 0
       
        row = random.randrange(len(self.grid))
        col = random.randrange(len(self.grid[row]))

        # Count how many cells on maze except 42 cells
        for r in self.grid:
            for cell in r:
                if not cell.walls['is_42']:
                    total_cells += 1

        # if the random choose a cell that inside 42, choose again
        block_42 = self.grid[row][col]
        while block_42.walls['is_42']:
            row = random.randrange(len(self.grid))
            col = random.randrange(len(self.grid[row]))
            block_42 = self.grid[row][col]

        y = row
        x = col
        self.visited.add((y, x)) # Add the first position to visited
        total_visit += 1

        while total_visit < total_cells: # while still there is a Cell didnt visite
            options = [] # Save all the options that can go to
            self.check_next_position(y, x, options)

            if options:
                next_y, next_x = random.choice(options)
                stack.append((y, x))
                self.apply_the_move(y, x, next_y, next_x)
                y = next_y
                x = next_x
                self.visited.add((y, x))
                total_visit += 1

            elif stack: # If options are empty and stack not
                y, x = stack.pop()
            else:
                break


    def add_info_of_maze(self, stdscr: curses.window, message_42) -> tuple:

        """Display the info of the Maze"""
        curses.start_color()

        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)

        maze_info = f"Maze: {self.width}x{self.height}"
        maze_ex = f"Entry: {self.entry} | Exit: {self.exit}"

        generate_new = "(G): Generate a new Maze"
        show_path = "(S): Show/Hide path form entry to exit"
        maze_color = "(C): Rotate maze colors"
        quit_maze = "(Q): Quit"

        # Get the size of Terminal
        max_y, max_x = stdscr.getmaxyx()

        # Get the size of Maze
        maze_h = self.height * 2 + 6
        maze_w = self.width * 4

        # Get where the maze should start drawing
        start_y = int((max_y / 2) - (maze_h / 2))
        start_x = int((max_x / 2) - (maze_w / 2))

        # Get the block where the info should Display
        info_block = int(start_y + (self.height * 2) + 1)

        # Get where the lines of info should start
        title_a = int(start_x + (maze_w / 2) - (len(maze_ex) / 2))
        title_b = int(start_x + (maze_w / 2) - (len(maze_info) / 2))
        title_c = int(start_x + (maze_w / 2) - (len(message_42) / 2))

        # Print that shit
        stdscr.addstr(start_y - 3, title_b, maze_info)
        stdscr.addstr(start_y - 2, title_a, maze_ex)
        stdscr.addstr(start_y - 1, title_c, message_42, curses.color_pair(1))

        stdscr.addstr(info_block + 1, start_x + 2, show_path)
        stdscr.addstr(info_block + 2, start_x + 2, generate_new)
        stdscr.addstr(info_block + 3, start_x + 2, maze_color)
        stdscr.addstr(info_block + 4, start_x + 2, quit_maze)

        return start_y, start_x


    def draw_first_top_line(self) -> str:

        """Draw the first top line of maze"""
        line = "╔"
        for c in range(self.width):
            cell = self.grid[0][c]
            line += "═══"
            if c < self.width - 1:
                if cell.walls['east']:
                    line += "╦"
                else:
                    line += "═"
        line += "╗"
        return line


    def draw_east_walls(self, r: int, color: int) -> list:
        """Draw the east walls of maze"""
        parts = []
        parts.append(("║", color))
        for c in range(self.width):
            cell = self.grid[r][c]
            if (c, r) == self.entry:
                content = " E "
            elif (c, r) == self.exit:
                content = " X "
            else:
                spc = cell.walls['inside']
                content = spc
            parts.append((content, cell.walls['color']))
            if cell.walls['east']:
                parts.append(("║", color))
            else:
                parts.append((" ", cell.walls['color']))
        return parts


    def draw_south_walls(self, r: int, color: int) -> list:
        """Draw the south walls of maze"""
        parts = []
        cell = self.grid[r][0]

        if cell.walls['south']:
            line = "╠"
        else:
            line = "║"
        parts.append((line, color))

        for c in range(self.width):
            cell = self.grid[r][c]
            if cell.walls['south']:
                parts.append(("═══", color))
            else:
                parts.append((cell.walls['inside'], cell.walls['color']))
            if c < self.width - 1:
                corner = self.check_for_corners(r, c)
                parts.append((corner, color))

        if cell.walls['south']:
            parts.append(("╣", color))
        else:
            parts.append(("║", color))
        return parts


    def draw_last_bottom_line(self) -> str:
        """Draw the last south wall of maze"""
        line = "╚"
        for c in range(self.width):
            cell = self.grid[self.height - 1][c]
            line += "═══"
            if c < self.width - 1:
                if cell.walls['east']:
                    line += "╩"
                else:
                    line += "═"
        line += "╝"
        return line


    def draw(self, stdscr: curses.window, color: int, message_42) -> None:
        """Display the info of the maze"""
        start_y, start_x = self.add_info_of_maze(stdscr, message_42)

        curses.start_color()

        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_BLUE, curses.COLOR_BLACK)
        curses.init_pair(5, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
        curses.init_pair(6, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(7, curses.COLOR_WHITE, curses.COLOR_BLACK)

        # Draw the first top line of the maze
        line = self.draw_first_top_line()
        stdscr.addstr(start_y, start_x, line, curses.color_pair(color))

        # Loop in Row and draw the maze
        for r in range(self.height):
            y = start_y + 1 + (r * 2)

            # Draw the east walls for the whole maze
            parts = self.draw_east_walls(r, color)
            content_x = start_x
            for txt, clr in parts:
                stdscr.addstr(y, content_x, txt, curses.color_pair(clr))
                content_x += len(txt)

            # Draw the south walls for whole maze
            if r < self.height - 1:
                parts = self.draw_south_walls(r, color)
                content_x = start_x
                for txt, clr in parts:
                    stdscr.addstr(y + 1, content_x, txt, curses.color_pair(clr))
                    content_x += len(txt)

        # Draw the last bottom line of the maze
        y = start_y + 1 + (self.height * 2) - 1
        line = self.draw_last_bottom_line()
        stdscr.addstr(y, start_x, line, curses.color_pair(color))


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


def main_curses(stdscr: curses.window) -> None:
    """The main function that control the Maze"""
    curses.curs_set(0)
    stdscr.keypad(True)

    config = read_config('../../config.txt')

    width = int(config['WIDTH'])
    height = int(config['HEIGHT'])
    entry_x, entry_y = map(int, config['ENTRY'].split(','))
    exit_x, exit_y = map(int, config['EXIT'].split(','))

    maze = Maze(width, height, (entry_x, entry_y), (exit_x, exit_y))

    ext = (exit_x, exit_y)
    entry = (entry_x, entry_y)
    message_42 = draw_42_on_maze(height, width, maze.grid, ext, entry)

    maze.generate()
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
            maze.generate()
        if key == ord('c') or key == ord('C'):
            color = random.randrange(8)
            maze.draw(stdscr, color, message_42)


def main():
    try:
        curses.wrapper(main_curses)
    except Pattern42 as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nExited.")
    # except Exception:
    #     print("\nTerminal is too small for the size of Maze !")

if __name__ == "__main__":
    main()