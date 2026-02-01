from src.maze import Maze
from typing import List
import random


def remove_random_wall(row: int, col: int, maze: Maze,
                       options: List[str]) -> None:
    """Remove the chosen wall"""
    cell = maze.grid[row][col]
    wall = random.choice(options)

    if wall == 'north' and row > 0:
        cell2 = maze.grid[row - 1][col]
        cell2.walls['south'] = False
        cell.walls['north'] = False

    elif wall == 'south' and row < maze.height - 1:
        cell2 = maze.grid[row + 1][col]
        cell2.walls['north'] = False
        cell.walls['south'] = False

    elif wall == 'east' and col < maze.width - 1:
        cell2 = maze.grid[row][col + 1]
        cell2.walls['west'] = False
        cell.walls['east'] = False

    elif wall == 'west' and col > 0:
        cell2 = maze.grid[row][col - 1]
        cell2.walls['east'] = False
        cell.walls['west'] = False


def check_walls(row: int, col: int, maze: Maze) -> tuple[bool, list[str]]:
    """check the options of walls that can be removed"""
    cell = maze.grid[row][col]
    options: List[str] = []

    if cell.walls['is_42']:
        return False, options

    if cell.walls['north'] and not cell.fixed['north']:
        options.append('north')
    if cell.walls['east'] and not cell.fixed['east']:
        options.append('east')
    if cell.walls['south'] and not cell.fixed['south']:
        options.append('south')
    if cell.walls['west'] and not cell.fixed['west']:
        options.append('west')

    if len(options) >= 3:
        return True, options
    return False, options


def imperfect_maze(maze: Maze) -> None:
    """Remove random walls of maze to make it imperfect maze"""
    maze_h = maze.height
    maze_w = maze.width
    visited_cell = 0
    count = 0

    total_cells = maze_h * maze_w
    cells = int(total_cells * 0.4)
    total_cells *= 10
    while visited_cell < cells and count < total_cells:
        row = random.randrange(len(maze.grid))
        col = random.randrange(len(maze.grid[row]))

        is_valid, options = check_walls(row, col, maze)
        if is_valid:
            remove_random_wall(row, col, maze, options)
            visited_cell += 1
        count += 1
