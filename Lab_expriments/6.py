def solve_sudoku(board):
    # Find the first empty cell
    empty = find_empty_cell(board)

    # If no empty cell is found, the board is solved
    if not empty:
        return True

    row, col = empty

    # Try filling the cell with digits from 1 to 9.
    for num in range(1, 10):
        if is_valid_move(board, row, col, num):
            # Place the number in the cell
            board[row][col] = num
            # Recursively try to solve the rest of the puzzle
            if solve_sudoku(board):
                return True
            # If not solvable, backtrack
            board[row][col] = 0

    # Return False if no valid number can be placed
    return False


def find_empty_cell(board):
    # Find the first empty cell (denoted by 0)
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return (row, col)
    return None


def is_valid_move(board, row, col, num):
    # Check if the number is valid in the row, column, and 3x3 box
    if num in board[row]:
        return False
    if num in [board[i][col] for i in range(9)]:
        return False

    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True


def display_board(board):
    for row in board:
        print("".join(str(cell) for cell in row))


# Example Sudoku board (0 represents an empty cell)
sudoku_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Solve the Sudoku puzzle
if solve_sudoku(sudoku_board):
    display_board(sudoku_board)
else:
    print("No solution exists.")
