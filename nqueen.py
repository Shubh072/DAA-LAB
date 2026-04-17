# Function to print the board with Q1, Q2...
def printBoard(board, n):
    for i in range(n):
        for j in range(n):
            if board[i][j] != 0:
                print(f"Q{board[i][j]}", end=" ")
            else:
                print("X", end=" ")
        print()
    print()


# Check if safe to place queen
def isSafe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col] != 0:
            return False

    # Upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] != 0:
            return False
        i -= 1
        j -= 1

    # Upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] != 0:
            return False
        i -= 1
        j += 1

    return True


# Backtracking
def solveNQueens(board, row, n, queen_num):
    if row == n:
        printBoard(board, n)
        return True

    foundSolution = False
    for col in range(n):
        if isSafe(board, row, col, n):
            board[row][col] = queen_num
            foundSolution = solveNQueens(board, row + 1, n, queen_num + 1) or foundSolution
            board[row][col] = 0

    return foundSolution


# ---- User Input ----
n = int(input("Enter value of N: "))

board = [[0]*n for _ in range(n)]

if not solveNQueens(board, 0, n, 1):
    print("No solution exists")