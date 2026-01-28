from config import BOARD_COLS, BOARD_ROWS

def is_collision(figure, x, y, game_board):
    """Checks if the figure collides with walls or other blocks."""
    for row, line in enumerate(figure):
        for col, cell in enumerate(line):
            if cell != 0:
                board_x, board_y = col + x, row + y
                if board_x < 0 or board_x >= BOARD_COLS or board_y >= BOARD_ROWS:
                    return True
                if game_board[board_y][board_x] != 0:
                    return True
    return False

def clear_rows(game_board):
    """Clears filled rows and returns their count."""
    full_rows = [row for row in range(BOARD_ROWS) if all(game_board[row][col] != 0 for col in range(BOARD_COLS))]
    count = len(full_rows)
    
    for row in full_rows:
        for r in range(row, 0, -1):
            game_board[r] = list(game_board[r - 1]) 
            
        game_board[0] = [0] * BOARD_COLS
    return count

def calculate_points(lines_cleared, level):
    """Calculates points based on level."""
    points_table = {}
    if level == 1:
        points_table = {1: 40, 2: 100, 3: 300, 4: 500}
    elif level == 2:
        points_table = {1: 90, 2: 150, 3: 400, 4: 600}
    elif level == 3:
        points_table = {1: 150, 2: 200, 3: 500, 4: 800}
    elif level >= 4:
        points_table = {1: 250, 2: 360, 3: 700, 4: 1000}
    return points_table.get(lines_cleared, 0)