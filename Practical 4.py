import math

def check_winner(board):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    return 'Draw' if ' ' not in board else None

def minimax(board, depth, is_max, alpha, beta):
    res = check_winner(board)
    if res == 'X': return 10 - depth
    if res == 'O': return depth - 10
    if res == 'Draw': return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = max(best, minimax(board, depth + 1, False, alpha, beta))
                board[i] = ' '
                alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = min(best, minimax(board, depth + 1, True, alpha, beta))
                board[i] = ' '
                beta = min(beta, best)
                if beta <= alpha: break
        return best

def best_move(board):
    best_val = -math.inf
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            val = minimax(board, 0, False, -math.inf, math.inf)
            board[i] = ' '
            if val > best_val:
                best_val = val
                move = i
    return move

board = ['X', 'O', 'X', ' ', 'O', ' ', ' ', ' ', ' ']
print("Optimal move index for X:", best_move(board))
