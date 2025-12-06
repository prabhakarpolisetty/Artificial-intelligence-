import math

# Display the board
def print_board(board):
    for i in range(3):
        print(board[i*3:(i+1)*3])

# Check for a winner
def is_winner(board, player):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    return any(all(board[i] == player for i in combo) for combo in win_combos)

# Check for draw
def is_draw(board):
    return all(cell != ' ' for cell in board)

# Alpha-Beta Pruning algorithm
def alpha_beta(board, depth, alpha, beta, is_maximizing):
    if is_winner(board, 'X'):
        return 1
    if is_winner(board, 'O'):
        return -1
    if is_draw(board):
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                eval = alpha_beta(board, depth + 1, alpha, beta, False)
                board[i] = ' '
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break  # Beta cut-off
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                eval = alpha_beta(board, depth + 1, alpha, beta, True)
                board[i] = ' '
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break  # Alpha cut-off
        return min_eval

# Find the best move for AI
def best_move(board):
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = alpha_beta(board, 0, -math.inf, math.inf, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

# Game loop
board = [' '] * 9
print("Initial board:")
print_board(board)

while True:
    ai = best_move(board)
    board[ai] = 'X'
    print("\nAI move:")
    print_board(board)

    if is_winner(board, 'X'):
        print("AI wins!")
        break
    if is_draw(board):
        print("It's a draw!")
        break

    human = int(input("Enter your move (0–8): "))
    if board[human] == ' ':
        board[human] = 'O'
    else:
        print("Invalid move. Try again.")
        continue

    if is_winner(board, 'O'):
        print("You win!")
        break
    if is_draw(board):
        print("It's a draw!")
        break