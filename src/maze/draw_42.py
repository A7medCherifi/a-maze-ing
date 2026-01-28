def draw_42_on_maze(height, width, grid):
    """Draw the 42 on maze"""
    maze_h = height
    maze_w = width


    try:
        if maze_w <= 7 or maze_h <= 7: # the min size to draw 
            raise Exception("size of maze is too small for the 42 draw !")
    except Exception as e:
        print(f"Error: {e}")
        return

    height_42 = 5
    width_42 = 7

    # Some checks for the size of 42
    if maze_w <= 11 and maze_w % 2 == 1:
        width_42 = 5
    # if maze_w % 2 == 0:
    #     width_42 = 4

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

    # Pattern if the size of 42 5x4
    # if width_42 == 4:
    #     pattern_42 = [
    #         [1, 0, 1, 1],  # Row 0
    #         [1, 0, 0, 1],  # Row 1
    #         [1, 1, 1, 1],  # Row 2
    #         [0, 1, 1, 0],  # Row 3
    #         [0, 1, 1, 1],  # Row 4
    #     ]

    # Pattern if the size of 42 5x5
    if width_42 == 5:
        pattern_42 = [
            [1, 0, 0, 1, 1],  # Row 0
            [1, 0, 0, 0, 1],  # Row 1
            [1, 1, 0, 1, 1],  # Row 2
            [0, 1, 0, 1, 0],  # Row 3
            [0, 1, 0, 1, 1],  # Row 4
        ]

    # Close all walls of 42 bazed on the Patterns
    for r in range(height_42):
        for c in range(width_42):
            if pattern_42[r][c] == 1:
                cell = grid[start_y + r][start_x + c]
                cell.walls = {
                    'north': True,
                    'east': True,
                    'south': True,
                    'west': True,
                    'inside': "▉▉▉",
                    'is_42': True,
                    'color': 7
                }

    # Close the north walls (Top walls)
    if start_y > 0:
        for r in range(height_42):
            for c in range(width_42):
                if pattern_42[r][c] == 1: # if the cell == 1 means its inside 42
                    cell_top = grid[start_y - 1 + r][start_x + c]
                    cell_top.walls['south'] = True

    # Close the south walls (Bottom walls)
    if start_y + height_42 < maze_h:
        for r in range(height_42):
            for c in range(width_42):
                if pattern_42[r][c] == 1: # if the cell == 1 means its inside 42
                    cell_bottom = grid[start_y + height_42 - 1][start_x + c]
                    cell_bottom.walls['south'] = True

    # # Close the west walls (Left walls)
    if start_x > 0:
        for r in range(height_42):
            for c in range(width_42):
                if pattern_42[r][c] == 1: # if the cell == 1 means its inside 42
                    cell_left = grid[start_y + r][start_x + c - 1]
                    cell_left.walls['east'] = True
