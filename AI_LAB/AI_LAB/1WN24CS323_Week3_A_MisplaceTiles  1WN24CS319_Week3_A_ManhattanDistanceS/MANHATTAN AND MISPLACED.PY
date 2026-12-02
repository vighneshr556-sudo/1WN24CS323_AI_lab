import heapq

start = (
    (2, 7, 3),
    (1, 6, 4),
    (8, 0, 5)
)

goal = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)


def print_state(state):
    return


def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j


def get_children(state):

    r, c = find_blank(state)

    moves = [
        (-1, 0), # Up
        (1, 0), # Down
        (0, -1), # Left
        (0, 1) # Right
    ]

    children = []

    for dr, dc in moves:

        nr = r + dr
        nc = c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:

            new_state = [list(row) for row in state]

            new_state[r][c], new_state[nr][nc] = \
                new_state[nr][nc], new_state[r][c]

            new_state = tuple(tuple(row) for row in new_state)

            children.append(new_state)

    return children


def misplaced_tiles(state):

    count = 0

    for i in range(3):
        for j in range(3):

            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1

    return count


def manhattan_distance(state):

    distance = 0

    for i in range(3):
        for j in range(3):

            tile = state[i][j]

            if tile == 0:
                continue

            # Find tile's position in goal
            for x in range(3):
                for y in range(3):

                    if goal[x][y] == tile:

                        distance += abs(i - x) + abs(j - y)

    return distance


def get_path(parent, current):

    path = []

    while current is not None:

        path.append(current)
        current = parent[current]

    path.reverse()

    return path


def a_star(start, goal, heuristic):

    OPEN = []

    g = {start: 0}

    parent = {start: None}

    f = g[start] + heuristic(start)

    heapq.heappush(OPEN, (f, start))

    CLOSED = set()

    while OPEN:

        current_f, current = heapq.heappop(OPEN)

        if current == goal:

            return get_path(parent, current)

        if current in CLOSED:
            continue

        CLOSED.add(current)

        for child in get_children(current):

            if child in CLOSED:
                continue

            new_g = g[current] + 1

            # If child is new or cheaper path found
            if child not in g or new_g < g[child]:

                g[child] = new_g
                parent[child] = current

                # f(n) = g(n) + h(n)
                new_f = new_g + heuristic(child)

                heapq.heappush(
                    OPEN,
                    (new_f, child)
                )

    return None

print("CASE 1: MISPLACED TILES")
print("------------------------")

path1 = a_star(
    start,
    goal,
    misplaced_tiles
)

print("Number of moves:", len(path1) - 1)
print()



print("\nCASE 2: MANHATTAN DISTANCE")
print("---------------------------")

path2 = a_star(
    start,
    goal,
    manhattan_distance
)

print("Number of moves:", len(path2) - 1)
print()