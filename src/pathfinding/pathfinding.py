from src.maze.build_maze import Maze

def solve_bfs(maze: Maze):
        entry_x, entry_y = maze.entry
        exit_x, exit_y = maze.exit

        start = (entry_y, entry_x)
        finish_line = (exit_y, exit_x)
        queue = [[start]]
        visited = set()
        visited.add(start)
        while queue:
            path = queue.pop(0)
            y, x = path[-1]
            if (y, x) == finish_line:
                return path
            current_cell = maze.grid[y][x]
            neighbors = [('south', 1, 0),
                          ('north', -1, 0),
                          ('east', 0, 1),
                          ('west', 0, -1)
                           ]
            #random.shuffle(neighbors)
            for direction, dy, dx in neighbors:
                if current_cell.walls[direction] is False:
                    new_y = y + dy
                    new_x =  x + dx
                    if 0 <= new_y < maze.height and 0 <= new_x < maze.width:
                        if (new_y, new_x) not in visited:
                            visited.add((new_y, new_x))
                            new_path = path + [(new_y, new_x)]
                            queue.append(new_path)

