from typing import Set, Optional, Tuple, cast
import curses


class Cell:

    """Data that each Cell has"""
    def __init__(self, row: int, col: int) -> None:
        """Save the data of cell"""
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
        self.fixed = {
            'north': False,
            'east': False,
            'south': False,
            'west': False,
        }


class Maze:

    """Class that create the Maze using Cells"""
    def __init__(self, width: int, height: int, seed: Optional[int],
                 etr: Tuple[int, int], ex: Tuple[int, int]) -> None:
        """Save the data of maze"""
        self.width = width
        self.height = height
        self.seed = seed
        self.entry = etr
        self.exit = ex
        self.visited: Set[Tuple[int, int]] = set()

        # The 2D array that has all the cells
        self.grid = [[Cell(r, c) for c in range(width)] for r in range(height)]

        # Mark border walls as fixed
        self._mark_border_walls()

    def reset(self) -> None:

        """Reset the maze and close all walls again"""
        self.visited.clear()  # Clear Visited positions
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
                cell.fixed = {
                    'north': False,
                    'east': False,
                    'south': False,
                    'west': False,
                }
        # Mark border walls as fixed
        self._mark_border_walls()

    def get_cell(self, y: int, x: int) -> Cell:

        """Get cell at position (y=row, x=col)"""
        return self.grid[y][x]

    def _mark_border_walls(self) -> None:
        """Mark all external border walls as fixed (cannot be removed)."""
        # Top border
        for c in range(self.width):
            self.grid[0][c].fixed['north'] = True

        # Bottom border
        for c in range(self.width):
            self.grid[self.height - 1][c].fixed['south'] = True

        # Left border
        for r in range(self.height):
            self.grid[r][0].fixed['west'] = True

        # Right border
        for r in range(self.height):
            self.grid[r][self.width - 1].fixed['east'] = True

    def draw(self, stdscr: curses.window, color: int, message_42: str) -> None:

        """Display the info of the maze"""
        start_y, start_x = self._add_info_of_maze(stdscr, message_42)

        curses.start_color()

        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_BLUE, curses.COLOR_BLACK)
        curses.init_pair(5, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
        curses.init_pair(6, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(7, curses.COLOR_WHITE, curses.COLOR_BLACK)

        # Draw the first top line of the maze
        line = self._draw_first_top_line()
        stdscr.addstr(start_y, start_x, line, curses.color_pair(color))

        # Loop in Row and draw the maze
        for r in range(self.height):
            y = start_y + 1 + (r * 2)

            # Draw the east walls for the whole maze
            parts = self._draw_east_walls(r, color)
            content_x = start_x
            for txt, clr in parts:
                stdscr.addstr(y, content_x, txt, curses.color_pair(clr))
                content_x += len(txt)

            # Draw the south walls for whole maze
            if r < self.height - 1:
                parts = self._draw_south_walls(r, color)
                content_x = start_x
                for txt, clr in parts:
                    stdscr.addstr(y + 1, content_x, txt,
                                  curses.color_pair(clr))
                    content_x += len(txt)

        # Draw the last bottom line of the maze
        y = start_y + 1 + (self.height * 2) - 1
        line = self._draw_last_bottom_line()
        stdscr.addstr(y, start_x, line, curses.color_pair(color))
        stdscr.addstr(y, start_x + len(line), "▒", curses.color_pair(7))

        # Draw the last bottom line of the maze
        y = start_y + 2 + (self.height * 2) - 1
        line = self._draw_the_shadow_bottom()
        stdscr.addstr(y, start_x + 1, line, curses.color_pair(7))

    def _draw_the_shadow_bottom(self) -> str:
        """Just drawing the shadow in bottom of maze"""
        line = ""
        for c in range(self.width):
            line += "▒▒▒▒"
        line += "▒"
        return line

    def _check_for_corners(self, y: int, x: int) -> str:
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
            case (False, False, False, False):
                return " "
            case _ if s1 or s2:
                return "═"
            case _ if e1 or e3:
                return "║"
        return ""

    def _add_info_of_maze(self, stdscr: curses.window,
                          message_42: str) -> tuple:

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

        stdscr.addstr(info_block + 2, start_x + 2, show_path)
        stdscr.addstr(info_block + 3, start_x + 2, generate_new)
        stdscr.addstr(info_block + 4, start_x + 2, maze_color)
        stdscr.addstr(info_block + 5, start_x + 2, quit_maze)

        return start_y, start_x

    def _draw_first_top_line(self) -> str:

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

    def _draw_east_walls(self, r: int, color: int) -> list:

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
                spc = str(cell.walls['inside'])
                content = spc
            parts.append((content, cast(int, cell.walls['color'])))
            if cell.walls['east']:
                parts.append(("║", color))
            else:
                parts.append((" ", cast(int, cell.walls['color'])))
        parts.append(("▒", 7))
        return parts

    def _draw_south_walls(self, r: int, color: int) -> list:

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
                parts.append((cast(str, cell.walls['inside']),
                              cast(int, cell.walls['color'])))
            if c < self.width - 1:
                corner = self._check_for_corners(r, c)
                parts.append((corner, color))

        if cell.walls['south']:
            parts.append(("╣", color))
        else:
            parts.append(("║", color))
        parts.append(("▒", 7))
        return parts

    def _draw_last_bottom_line(self) -> str:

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
