def alphabeta(node, alpha, beta, maxi):
    if isinstance(node, int):
        return node

    if maxi:
        value = float('-inf')
        for child in node:
            value = max(value, alphabeta(child, alpha, beta, False))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
    else:
        value = float('inf')
        for child in node:
            value = min(value, alphabeta(child, alpha, beta, True))
            beta = min(beta, value)
            if alpha >= beta:
                break

    return value

tree = [[[10, 9], [14, 18]], [[5, 4], [50, 3]]]

print("Optimal value:", alphabeta(tree, float('-inf'), float('inf'), True))
