from src.maze import Maze


class Pattern42(Exception):
    def __init__(self, message):
        super().__init__(message)


def check_entry_exit(cell, ext, entry):
    exit_x, exit_y = ext
    entry_x, entry_y = entry

    y = cell.row
    x = cell.col

    if y == entry_y and x == entry_x:
        raise Pattern42("The entry is on the 42 pattern!")
    if y == exit_y and x == exit_x:
        raise Pattern42("The exit is on the 42 pattern!")


def draw_42_on_maze(maze: Maze, ext, entry) -> str:
    """Draw the 42 on maze"""
    maze_h = maze.height
    maze_w = maze.width

    if maze_w <= 7 or maze_h <= 7: # the min size to draw
        return "size of maze is too small for the 42 draw !"

    height_42 = 5
    width_42 = 7

    # Some checks for the size of 42
    if maze_w <= 11 and maze_w % 2 == 1:
        width_42 = 5

    # Where to start drawing 42
    start_y = int((maze_h / 2) - (height_42 / 2))
    start_x = int((maze_w / 2) - (width_42 / 2)) 

    # Pattern if the size of 42 5x7
    pattern_42 = [
        [1, 0, 0, 0, 1, 1, 1],  # Row 0
        [1, 0, 0, 0, 0, 0, 1],  # Row 1
        [1, 1, 1, 0, 1, 1, 1],  # Row 2
        [0, 0, 1, 0, 1, 0, 0],  # Row 3
        [0, 0, 1, 0, 1, 1, 1],  # Row 4
    ]

    # Pattern if the size of 42 5x5
    if width_42 == 5:
        pattern_42 = [
            [1, 0, 0, 1, 1],  # Row 0
            [1, 0, 0, 0, 1],  # Row 1
            [1, 1, 0, 1, 1],  # Row 2
            [0, 1, 0, 1, 0],  # Row 3
            [0, 1, 0, 1, 1],  # Row 4
        ]

    # Close all walls of 42 based on the Patterns
    for r in range(height_42):
        for c in range(width_42):
            if pattern_42[r][c] == 1:
                cell = maze.grid[start_y + r][start_x + c]
                check_entry_exit(cell, ext, entry)
                cell.walls = {
                    'north': True,
                    'east': True,
                    'south': True,
                    'west': True,
                    'inside': "███",
                    'is_42': True,
                    'color': 6
                }
                cell.fixed = {
                    'north': True,
                    'east': True,
                    'south': True,
                    'west': True,
                }

    # Close the north walls (Top walls)
    if start_y > 0:
        for r in range(height_42):
            for c in range(width_42):
                if pattern_42[r][c] == 1: # if the cell == 1 means its inside 42
                    cell_top = maze.grid[start_y - 1 + r][start_x + c]
                    cell_top.walls['south'] = True
                    cell_top.fixed['south'] = True

    # Close the south walls (Bottom walls)
    if start_y + height_42 < maze_h:
        for r in range(height_42):
            for c in range(width_42):
                if pattern_42[r][c] == 1: # if the cell == 1 means its inside 42
                    cell_bottom = maze.grid[start_y + height_42 - 1][start_x + c]
                    cell_bottom.walls['south'] = True
                    cell_bottom.fixed['south'] = True

    # # Close the west walls (Left walls)
    if start_x > 0:
        for r in range(height_42):
            for c in range(width_42):
                if pattern_42[r][c] == 1: # if the cell == 1 means its inside 42
                    cell_left = maze.grid[start_y + r][start_x + c - 1]
                    cell_left.walls['east'] = True
                    cell_left.fixed['east'] = True

    return ""
