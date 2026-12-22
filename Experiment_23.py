"""Tic-Tac-Toe agent using minimax (X maximizes)."""
WIN = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))
def winner(b):
    for a,c,d in WIN:
        if b[a] != " " and b[a] == b[c] == b[d]: return b[a]
    return None
def minimax(b, turn):
    w = winner(b)
    if w: return (1 if w == "X" else -1), None
    if " " not in b: return 0, None
    best = (-2 if turn == "X" else 2, None)
    for i, cell in enumerate(b):
        if cell == " ":
            b[i] = turn; score, _ = minimax(b, "O" if turn == "X" else "X"); b[i] = " "
            if (turn == "X" and score > best[0]) or (turn == "O" and score < best[0]): best = (score, i)
    return best
if __name__ == "__main__":
    board = [" "] * 9
    while not winner(board) and " " in board:
        print("\n".join(" | ".join(board[i:i+3]) for i in (0,3,6)))
        # X chooses an optimal move; the human plays O.
        score, move = minimax(board, "X"); board[move] = "X"
        if not winner(board) and " " in board:
            try:
                pos = int(input("Your move as O (1-9): ")) - 1
                if 0 <= pos < 9 and board[pos] == " ": board[pos] = "O"
            except ValueError: break
    print("Winner:", winner(board) or "Draw")
