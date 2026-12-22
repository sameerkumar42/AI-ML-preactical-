"""Compare minimax and alpha-beta node counts on a fixed tree."""
TREE = [[3, 5, 6], [9, 1, 2], [0, -1, 4], [5, 2, 7]]
def minimax(node, maximizing, counts):
    counts[0] += 1
    if isinstance(node, int): return node
    values = [minimax(child, not maximizing, counts) for child in node]
    return max(values) if maximizing else min(values)
def alphabeta(node, maximizing, alpha, beta, counts):
    counts[0] += 1
    if isinstance(node, int): return node
    value = -float("inf") if maximizing else float("inf")
    for child in node:
        score = alphabeta(child, not maximizing, alpha, beta, counts)
        value = max(value, score) if maximizing else min(value, score)
        if maximizing: alpha = max(alpha, value)
        else: beta = min(beta, value)
        if alpha >= beta: break
    return value
if __name__ == "__main__":
    full = [0]; pruned = [0]
    print("Minimax:", minimax(TREE, True, full), "nodes:", full[0])
    print("Alpha-beta:", alphabeta(TREE, True, -float("inf"), float("inf"), pruned), "nodes:", pruned[0])
