def alpha_beta_search(state):
    print("\nStarting Alpha-Beta Search")
    value, action = max_value(state, float('-inf'), float('inf'), 0)
    return action, value


def max_value(state, alpha, beta, level):
    if isinstance(state, int):
        return state, None

    indent = "    " * level
    print(f"{indent}MAX Node: {state}")

    v = float('-inf')
    best_action = None

    for i, child in enumerate(state):
        print(f"{indent}  Iteration {i + 1}: Checking {child}")

        child_value, _ = min_value(child, alpha, beta, level + 1)

        if child_value > v:
            v = child_value
            best_action = i

        print(f"{indent}  MAX Value = {v}")

        if v >= beta:
            print(f"{indent}  PRUNING: Beta cutoff")
            return v, best_action

        alpha = max(alpha, v)
        print(f"{indent}  Alpha = {alpha}, Beta = {beta}")

    return v, best_action


def min_value(state, alpha, beta, level):
    if isinstance(state, int):
        return state, None

    indent = "    " * level
    print(f"{indent}MIN Node: {state}")

    v = float('inf')

    for i, child in enumerate(state):
        print(f"{indent}  Iteration {i + 1}: Checking {child}")

        child_value, _ = max_value(child, alpha, beta, level + 1)

        v = min(v, child_value)

        print(f"{indent}  MIN Value = {v}")

        if v <= alpha:
            print(f"{indent}  PRUNING: Alpha cutoff")
            return v, None

        beta = min(beta, v)
        print(f"{indent}  Alpha = {alpha}, Beta = {beta}")

    return v, None


# Example game tree
tree = [
    [3, 5, 6],
    [9, 1, 2],
    [0, -1, 4]
]

# Execute algorithm
action, value = alpha_beta_search(tree)

print("\n========== FINAL RESULT ==========")
print("Best Action:", action)
print("Best Utility Value:", value)

