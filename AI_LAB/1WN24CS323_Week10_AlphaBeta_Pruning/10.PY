import math
GAME_TREE = {
    "Root": {"A1": "Node_B", "A2": "Node_C", "A3": "Node_D"},
    "Node_B": {"B1": 3, "B2": 12, "B3": 8},
    "Node_C": {"C1": 2, "C2": 4, "C3": 6},
    "Node_D": {"D1": 14, "D2": 5, "D3": 2},
}

def terminal_test(state):
    return isinstance(state, int)

def utility(state):
    return state

def actions(state):
    if terminal_test(state):
        return []
    return list(GAME_TREE[state].keys())

def result(state, action):
    return GAME_TREE[state][action]

def alpha_beta_search(state):
    best_action = None
    best_val = -math.inf
    alpha = -math.inf
    beta = math.inf

    print(f"Starting ALPHA-BETA-SEARCH at {state} (alpha={alpha}, beta={beta})\n")

    for a in actions(state):
        val = min_value(result(state, a), alpha, beta)
        print(f"--> Action '{a}' evaluated to utility: {val}\n")
        if val > best_val:
            best_val = val
            best_action = a
        alpha = max(alpha, best_val)

    return best_action, best_val

def max_value(state, alpha, beta):
    if terminal_test(state):
        return utility(state)
    
    v = -math.inf
    for a in actions(state):
        v = max(v, min_value(result(state, a), alpha, beta))
        if v >= beta:
            print(f"  [MAX PRUNE at {state}] v={v} >= beta={beta} -> pruning remaining branches")
            return v
        alpha = max(alpha, v)
    return v

def min_value(state, alpha, beta):
    if terminal_test(state):
        return utility(state)
    
    v = math.inf
    for a in actions(state):
        child = result(state, a)
        v = min(v, max_value(child, alpha, beta))
        print(f"  [MIN {state}] checked action '{a}' (val={child}) -> current v={v}, alpha={alpha}, beta={beta}")
        if v <= alpha:
            print(f"  [MIN PRUNE at {state}] v={v} <= alpha={alpha} -> pruning remaining actions!")
            return v
        beta = min(beta, v)
    return v
if __name__ == "__main__":
    optimal_action, optimal_value = alpha_beta_search("Root")
    print("==========================================")
    print(f"Optimal Action : {optimal_action}")
    print(f"Optimal Utility: {optimal_value}")
    print("==========================================")