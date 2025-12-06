import math

# Board is a list of 9 elements: 'X', 'O', or ' '
def print_board(board):
    for i in range(3):
        print(board[i*3:(i+1)*3])

def is_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    return any(all(board[i] == player for i in combo) for combo in win_conditions)

def is_draw(board):
    return all(cell != ' ' for cell in board)

def minimax(board, depth, is_maximizing):
    if is_winner(board, 'X'):
        return 1
    if is_winner(board, 'O'):
        return -1
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(board, depth + 1, False)
                board[i] = ' '
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(board, depth + 1, True)
                board[i] = ' '
                best_score = min(score, best_score)
        return best_score

def best_move(board):
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = minimax(board, 0, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

# Example usage
board = [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
print("Initial board:")
print_board(board)

# AI plays first as 'X'
while True:
    ai_move = best_move(board)
    board[ai_move] = 'X'
    print("\nAI move:")
    print_board(board)

    if is_winner(board, 'X'):
        print("AI wins!")
        break
    if is_draw(board):
        print("It's a draw!")
        break

    # Human move (for simplicity, random or fixed)
    human_move = int(input("Enter your move (0-8): "))
    if board[human_move] == ' ':
        board[human_move] = 'O'
    else:
        print("Invalid move. Try again.")
        continue

    if is_winner(board, 'O'):
        print("You win!")
        break
    if is_draw(board):
        print("It's a draw!")
        break
    