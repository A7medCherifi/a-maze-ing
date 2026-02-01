from src.maze import Maze
from typing import List, Tuple


def get_path_direction(y: int, x: int, next_y: int, next_x: int) -> str:
    """Get the direction that path goes into"""
    if y - 1 == next_y:
        return "N"
    if y + 1 == next_y:
        return "S"
    if x - 1 == next_x:
        return "W"
    if x + 1 == next_x:
        return "E"
    return ""


def encode_maze_hex(maze: Maze, path: List[Tuple[int, int]]) -> str:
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
            line += format(value, 'X')  # Get the hexadecimal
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
