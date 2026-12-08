# ============================================
# 8-PUZZLE USING ITERATIVE DEEPENING SEARCH
# (IDS)
# ============================================

# 0 represents the blank space

def print_puzzle(state):
    print("+---+---+---+")
    for i in range(0, 9, 3):
        print(
            "| " + str(state[i] if state[i] != 0 else " ") +
            " | " + str(state[i+1] if state[i+1] != 0 else " ") +
            " | " + str(state[i+2] if state[i+2] != 0 else " ") + " |"
        )
        print("+---+---+---+")


# Generate possible next states
def get_neighbors(state):

    neighbors = []

    blank_position = state.index(0)

    row = blank_position // 3
    col = blank_position % 3

    # Up
    if row > 0:
        new_state = list(state)
        new_state[blank_position], new_state[blank_position - 3] = \
            new_state[blank_position - 3], new_state[blank_position]

        neighbors.append(tuple(new_state))

    # Down
    if row < 2:
        new_state = list(state)
        new_state[blank_position], new_state[blank_position + 3] = \
            new_state[blank_position + 3], new_state[blank_position]

        neighbors.append(tuple(new_state))

    # Left
    if col > 0:
        new_state = list(state)
        new_state[blank_position], new_state[blank_position - 1] = \
            new_state[blank_position - 1], new_state[blank_position]

        neighbors.append(tuple(new_state))

    # Right
    if col < 2:
        new_state = list(state)
        new_state[blank_position], new_state[blank_position + 1] = \
            new_state[blank_position + 1], new_state[blank_position]

        neighbors.append(tuple(new_state))

    return neighbors


# Depth Limited Search
def depth_limited_search(state, goal, depth, path):

    # Goal test
    if state == goal:
        return path

    # Depth limit reached
    if depth == 0:
        return None

    # Explore neighbors
    for neighbor in get_neighbors(state):

        # Avoid cycles in current path
        if neighbor not in path:

            result = depth_limited_search(
                neighbor,
                goal,
                depth - 1,
                path + [neighbor]
            )

            if result is not None:
                return result

    return None


# Iterative Deepening Search
def ids(start, goal, max_depth=30):

    for depth in range(max_depth + 1):

        print("Searching at depth:", depth)

        result = depth_limited_search(
            start,
            goal,
            depth,
            [start]
        )

        if result is not None:
            return result

    return None


# ============================================
# MAIN PROGRAM
# ============================================

print("======================================")
print("   8-PUZZLE USING ITERATIVE DEEPENING")
print("======================================")

# Initial state
start = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)

# Goal state
goal = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)

print("\nInitial State:")
print_puzzle(start)

print("\nGoal State:")
print_puzzle(goal)

# Perform IDS
solution = ids(start, goal)

# Display result
if solution:

    print("\nSolution found!")
    print("Number of moves:", len(solution) - 1)

    print("\nSolution Path:")

    for i, state in enumerate(solution):

        print("\nStep", i)
        print_puzzle(state)

else:
    print("\nNo solution found.")
