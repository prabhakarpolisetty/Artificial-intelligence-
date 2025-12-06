def solve_queens(n):
    board = [-1] * n
    result = []

    def is_valid(row, col):
        for i in range(row):
            if board[i] == col or abs(row - i) == abs(col - board[i]):
                return False
        return True

    def backtrack(row):
        if row == n:
            result.append(list(board))
            return
        for col in range(n):
            if is_valid(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1

    backtrack(0)
    return result

# Solve for 8 queens
solutions = solve_queens(8)

# Print number of solutions
print(f"Total solutions: {len(solutions)}\n")

# Print only first 5 solutions
for index, solution in enumerate(solutions[:5], start=1):
    print(f"Solution {index}:\n")
    for row in range(8):
        line = ""
        for col in range(8):
            if solution[row] == col:
                line += "Q "
            else:
                line += "- "
        print(line)
    print("\n" + "-" * 20 + "\n")



