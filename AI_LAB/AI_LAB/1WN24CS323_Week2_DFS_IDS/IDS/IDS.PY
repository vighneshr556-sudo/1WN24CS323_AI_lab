def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    # Up
    if row > 0:
        new_state = list(state)
        new_state[zero], new_state[zero - 3] = \
            new_state[zero - 3], new_state[zero]
        neighbors.append(tuple(new_state))

    # Down
    if row < 2:
        new_state = list(state)
        new_state[zero], new_state[zero + 3] = \
            new_state[zero + 3], new_state[zero]
        neighbors.append(tuple(new_state))

    # Left
    if col > 0:
        new_state = list(state)
        new_state[zero], new_state[zero - 1] = \
            new_state[zero - 1], new_state[zero]
        neighbors.append(tuple(new_state))

    # Right
    if col < 2:
        new_state = list(state)
        new_state[zero], new_state[zero + 1] = \
            new_state[zero + 1], new_state[zero]
        neighbors.append(tuple(new_state))

    return neighbors


# Depth Limited Search
def depth_limited_search(state, goal, depth, path, visited):

    if state == goal:
        return path

    if depth == 0:
        return None

    for neighbor in get_neighbors(state):

        if neighbor not in visited:

            result = depth_limited_search(
                neighbor,
                goal,
                depth - 1,
                path + [neighbor],
                visited | {neighbor}
            )

            if result is not None:
                return result
    return None


# Iterative Deepening Search
def ids(start, goal, max_depth):

    for depth in range(max_depth + 1):
        result = depth_limited_search(
            start,
            goal,
            depth,
            [start],
            {start}
        )

        if result is not None:
            return result

    return None


# -------- Main Program --------

print("8-Puzzle using Iterative Deepening Search (IDS)")
print("Enter 0 for the blank space.")

input_state = list(map(int, input("Enter 9 numbers: ").split()))

if len(input_state) != 9 or set(input_state) != set(range(9)):
    print("Invalid input!")
    exit()

start = tuple(input_state)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

print("\nInitial State:")
print_puzzle(start)

print("Goal State:")
print_puzzle(goal)

# Maximum depth
max_depth = 30

solution = ids(start, goal, max_depth)

if solution:
    print("\nSolution found!")
    print("Number of moves:", len(solution) - 1)

    for i, state in enumerate(solution):
        print("Step", i)
        print_puzzle(state)
else:
    print("\nNo solution found within the depth limit.")