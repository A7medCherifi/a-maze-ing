import random
from typing import List, Tuple, Optional, Set, Any


class Cell:
    """Data that each Cell has"""
    def __init__(self, row: int, col: int) -> None:
        """The data"""
        self.row = row
        self.col = col

        # CHANGED to Any: Allows holding 'color' (int) and 'inside' (str)
        self.walls: dict[str, Any] = {
            'north': True,
            'east': True,
            'south': True,
            'west': True,
            'is_42': False
        }
        self.fixed: dict[str, bool] = {
            'north': False,
            'east': False,
            'south': False,
            'west': False,
        }


class MazeGenerator:
    """The Maze generator class that generate the maze"""
    def __init__(self, height: int, width: int, seed: Optional[int],
                 entry: Tuple[int, int], exit: Tuple[int, int]) -> None:
        """The data that maze should have valid"""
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
        """Applying the moves of the algorithm"""

        cell1 = self.get_cell(y, x)  # Current Cell
        cell2 = self.get_cell(next_y, next_x)  # Neighbor Cell

        # Remove the wall of cell and the neighbor
        if (y - 1) == next_y:  # Means the next position is in top of current
            cell1.walls['north'] = False
            cell2.walls['south'] = False

        if (y + 1) == next_y:  # Mean the next position is in bottom of current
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
        random.seed(self.seed)

        # Stack to save the next moves (Stores Tuples)
        stack: List[Tuple[int, int]] = []
        total_visit = 0
        total_cells = 0

        row = random.randrange(len(self.grid))
        col = random.randrange(len(self.grid[row]))

        # Count how many cells on maze except 42 cells
        for r in self.grid:
            for cell in r:
                if not cell.walls['is_42']:
                    total_cells += 1

        # Check if the chosen cell in 42 square
        while self.grid[row][col].walls['is_42']:
            row = random.randrange(self.height)
            col = random.randrange(self.width)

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

    def remove_random_wall(self, row: int, col: int,
                           options: List[str]) -> None:
        """This function is for the imperfect maze that open random walls"""
        cell = self.grid[row][col]
        wall = random.choice(options)

        if wall == 'north' and row > 0:
            cell2 = self.grid[row - 1][col]
            cell2.walls['south'] = False
            cell.walls['north'] = False

        elif wall == 'south' and row < self.height - 1:
            cell2 = self.grid[row + 1][col]
            cell2.walls['north'] = False
            cell.walls['south'] = False

        elif wall == 'east' and col < self.width - 1:
            cell2 = self.grid[row][col + 1]
            cell2.walls['west'] = False
            cell.walls['east'] = False

        elif wall == 'west' and col > 0:
            cell2 = self.grid[row][col - 1]
            cell2.walls['east'] = False
            cell.walls['west'] = False

    def check_walls(self, row: int, col: int) -> Tuple[bool, List[str]]:
        """Check the walls options"""
        cell = self.grid[row][col]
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

    def imperfect_maze(self) -> None:
        """The function that create imperfect maze"""
        self.generate()
        maze_h = self.height
        maze_w = self.width
        visited_cell = 0
        count = 0

        total_cells = maze_h * maze_w
        cells = int(total_cells * 0.4)
        total_cells *= 10
        while visited_cell < cells and count < total_cells:
            row = random.randrange(len(self.grid))
            col = random.randrange(len(self.grid[row]))

            is_valid, options = self.check_walls(row, col)
            if is_valid:
                self.remove_random_wall(row, col, options)
                visited_cell += 1
            count += 1

    def bfs_algo(self) -> Optional[List[Tuple[int, int]]]:
        """The algorithm of path finding"""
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

    def get_structure(self) -> List[List[Cell]]:
        """
        Returns the maze grid structure.
        """
        return self.grid

    # FIXED: Removed extra space
    def get_solution(self) -> Optional[List[Tuple[int, int]]]:
        """
        Returns the solution path from entry to exit using BFS algorithm.
        """
        return self.bfs_algo()
