from src.maze import Maze
import random


def check_next_position(maze: Maze, y: int, x: int, options: list) -> None:
    """Check all the possible position that you can go"""

    if x - 1 >= 0:
        block_42 = maze.grid[y][x - 1]
        if (y, x - 1) not in maze.visited and not block_42.walls[
            'is_42']:  # If this position still didn't visite it
            options.append([y, x - 1])  # Add it into the 'list options'

    if x + 1 < maze.width:
        block_42 = maze.grid[y][x + 1]
        if (y, x + 1) not in maze.visited and not block_42.walls[
            'is_42']:  # If this position still didn't visite it
            options.append([y, x + 1])  # Add it into the 'list options'

    if y - 1 >= 0:
        block_42 = maze.grid[y - 1][x]
        if (y - 1, x) not in maze.visited and not block_42.walls[
            'is_42']:  # If this position still didn't visite it
            options.append([y - 1, x])  # Add it into the 'list options'

    if y + 1 < maze.height:
        block_42 = maze.grid[y + 1][x]
        if (y + 1, x) not in maze.visited and not block_42.walls[
            'is_42']:  # If this position still didn't visite it
            options.append([y + 1, x])  # Add it into the 'list options'


def apply_the_move(maze: Maze, y: int, x: int, next_y: int, next_x: int) -> None:
    """Apply the moves of algorithm"""
    cell1 = maze.get_cell(y, x)  # Current Cell
    cell2 = maze.get_cell(next_y, next_x)  # Neighbor Cell

    # Remove the wall of cell and the neighbor
    if (y - 1) == next_y:  # Means the next position is in top of current
        cell1.walls['north'] = False
        cell2.walls['south'] = False

    if (y + 1) == next_y:  # Means the next position is in bottom of current
        cell1.walls['south'] = False
        cell2.walls['north'] = False

    if (x - 1) == next_x:  # Means the next position is in left of current
        cell1.walls['west'] = False
        cell2.walls['east'] = False

    if (x + 1) == next_x:  # Means the next position is in right of current
        cell1.walls['east'] = False
        cell2.walls['west'] = False


def generate_maze(maze: Maze) -> None:
    """Algorithm that generate the maze"""
    stack = []  # stack to save the next moves
    total_visit = 0
    total_cells = 0

    row = random.randrange(len(maze.grid))
    col = random.randrange(len(maze.grid[row]))

    # Count how many cells on maze except 42 cells
    for r in maze.grid:
        for cell in r:
            if not cell.walls['is_42']:
                total_cells += 1

    # if the random choose a cell that inside 42, choose again
    block_42 = maze.grid[row][col]
    while block_42.walls['is_42']:
        row = random.randrange(len(maze.grid))
        col = random.randrange(len(maze.grid[row]))
        block_42 = maze.grid[row][col]

    y = row
    x = col
    maze.visited.add((y, x))  # Add the first position to visited
    total_visit += 1

    while total_visit < total_cells:  # while still there is a Cell didnt visite
        options = []  # Save all the options that can go to
        check_next_position(maze, y, x, options)

        if options:
            next_y, next_x = random.choice(options)
            stack.append((y, x))
            apply_the_move(maze, y, x, next_y, next_x)
            y = next_y
            x = next_x
            maze.visited.add((y, x))
            total_visit += 1

        elif stack:  # If options are empty and stack not
            y, x = stack.pop()
        else:
            break