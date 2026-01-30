import random
from typing import List, Tuple, Optional, Set


class Cell:
    """Data that each Cell has"""
    def __init__(self, row: int, col: int) -> None:
        """The data"""
        self.row = row
        self.col = col

        self.walls: dict[str, bool] = {
            'north': True,
            'east': True,
            'south': True,
            'west': True,
        }


class MazeGenerator:
    def __init__(self, height: int, width: int, seed: Optional[int],
                 entry: Tuple[int, int], exit: Tuple[int, int]) -> None:
        self.height = height
        self.width = width
        self.seed = seed
        self.grid: List[List[Cell]] = [
            [Cell(r, c) for c in range(width)] for r in range(height)
        ]
        self.entry = entry
        self.exit = exit
        self.visited: Set[Tuple[int, int]] = set()

    def get_cell(self, y: int, x: int) -> Cell:
        """Get cell at position (x=col, y=row)"""
        return self.grid[y][x]

    def check_next_position(self, y: int, x: int,
                            options: List[List[int]]) -> None:
        """Check all the possible position that you can go"""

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

    def apply_the_move(self, y: int, x: int,
                       next_y: int, next_x: int) -> None:

        cell1 = self.get_cell(y, x)  # Current Cell
        cell2 = self.get_cell(next_y, next_x)  # Neighbor Cell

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

    def generate(self) -> None:
        """Algorithm that generate the maze"""
        if self.seed is not None:
            random.seed(self.seed)

        # Stack to save the next moves (Stores Tuples)
        stack: List[Tuple[int, int]] = []
        total_visit = 0
        total_cells = 0

        row = random.randrange(len(self.grid))
        col = random.randrange(len(self.grid[row]))

        # Count how many cells on maze
        for r in self.grid:
            for cell in r:
                total_cells += 1

        y = row
        x = col
        self.visited.add((y, x))  # Add the first position to visited
        total_visit += 1

        while total_visit < total_cells:
            # Save all the options that can go to (Stores Lists)
            options: List[List[int]] = []
            self.check_next_position(y, x, options)

            if options:
                next_y, next_x = random.choice(options)
                stack.append((y, x))
                self.apply_the_move(y, x, next_y, next_x)
                y = next_y
                x = next_x
                self.visited.add((y, x))
                total_visit += 1
            elif stack:  # If options are empty and stack not
                y, x = stack.pop()
            else:
                break

    def bfs_algo(self) -> Optional[List[Tuple[int, int]]]:
        entry_x, entry_y = self.entry
        exit_x, exit_y = self.exit

        start = (entry_y, entry_x)
        finish_line = (exit_y, exit_x)
        queue: List[List[Tuple[int, int]]] = [[start]]

        visited: Set[Tuple[int, int]] = set()
        visited.add(start)

        while queue:
            path = queue.pop(0)
            y, x = path[-1]
            if (y, x) == finish_line:
                return path
            current_cell = self.grid[y][x]
            neighbors: List[Tuple[str, int, int]] = [
                ('south', 1, 0),
                ('north', -1, 0),
                ('east', 0, 1),
                ('west', 0, -1)
            ]
            # random.shuffle(neighbors)
            for direction, dy, dx in neighbors:
                if current_cell.walls[direction] is False:
                    new_y = y + dy
                    new_x = x + dx

                    if (new_y, new_x) not in visited:
                        visited.add((new_y, new_x))
                        new_path = path + [(new_y, new_x)]
                        queue.append(new_path)
        return None