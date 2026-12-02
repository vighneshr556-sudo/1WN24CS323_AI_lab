import copy

def calculate_cost(state):
    cost = 0
    N = len(state)
    
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j]:
                cost += 1
            elif abs(state[i] - state[j]) == (j - i):
                cost += 1
                
    return cost

def hueristic(current_state):
    best_state = None
    min_cost = calculate_cost(current_state)
    
    best_i = float('inf')
    best_j = float('inf')
    N = len(current_state)
    
    for i in range(N):
        for j in range(i + 1, N):
            neighbor_state = list(current_state)
            neighbor_state[i], neighbor_state[j] = current_state[j], current_state[i]
            
            neighbor_cost = calculate_cost(neighbor_state)
            
            if neighbor_cost < min_cost:
                min_cost = neighbor_cost
                best_state = neighbor_state
                best_i = i
                best_j = j
            elif neighbor_cost == min_cost and best_state is not None:
                if i < best_i or (i == best_i and j < best_j):
                    best_state = neighbor_state
                    best_i = i
                    best_j = j
                    
    return best_state, min_cost

def hillclimbingt(initial_state):
    current_state = list(initial_state)
    current_cost = calculate_cost(current_state)
    
    step = 0
    print(f"Step {step}: State = {current_state}, Cost = {current_cost}")
    
    while True:
        neighbor_state, neighbor_cost = hueristic(current_state)
        
        if neighbor_state is None or neighbor_cost >= current_cost:
            break
            
        current_state = neighbor_state
        current_cost = neighbor_cost
        step += 1
        print(f"Step {step}: State = {current_state}, Cost = {current_cost}")
        
    return current_state, current_cost

initial_configuration = [0, 2, 3, 1]

print("--- Running Hill Climbing Optimization ---")
final_state, final_cost = hillclimbingt(initial_configuration)

print("\n--- Final Result ---")
if final_cost == 0:
    print(f"Success! Global Optimum found: {final_state}")
else:
    print(f"Terminated at Local Optimum: {final_state} with Cost: {final_cost}")