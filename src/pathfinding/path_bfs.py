from src.maze import Maze
from typing import List, Tuple, Set


def solve_bfs(maze: Maze) -> List[Tuple[int, int]]:
    """
    The path finding algorithm BFS, and returns List of tuples
    that it means list of path and if we don't find the path
    we return empty list
    """

    entry_x, entry_y = maze.entry
    exit_x, exit_y = maze.exit

    start: Tuple[int, int] = (entry_y, entry_x)
    finish_line: Tuple[int, int] = (exit_y, exit_x)
    queue: List[List[Tuple[int, int]]] = [[start]]
    visited: Set[Tuple[int, int]] = set()
    visited.add(start)
    while queue:
        path: List[Tuple[int, int]] = queue[0]
        queue.pop(0)
        y, x = path[-1]
        if (y, x) == finish_line:
            return path
        current_cell = maze.grid[y][x]
        neighbors = [('south', 1, 0),
                     ('north', -1, 0),
                     ('east', 0, 1),
                     ('west', 0, -1)
                     ]
        for direction, dy, dx in neighbors:
            if current_cell.walls[direction] is False:
                new_y = y + dy
                new_x = x + dx
                if (new_y, new_x) not in visited:
                    visited.add((new_y, new_x))
                    new_path = path + [(new_y, new_x)]
                    queue.append(new_path)
    return []
