# ============================================
# 8-PUZZLE USING DEPTH FIRST SEARCH (DFS)
# ============================================

# 0 represents the blank space


def print_puzzle(state):
    print("+---+---+---+")

    for i in range(0, 9, 3):
        print(
            "| " + str(state[i] if state[i] != 0 else " ") +
            " | " + str(state[i + 1] if state[i + 1] != 0 else " ") +
            " | " + str(state[i + 2] if state[i + 2] != 0 else " ") + " |"
        )
        print("+---+---+---+")


# ============================================
# Generate possible next states
# ============================================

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


# ============================================
# DFS Function
# ============================================

def dfs(start, goal):

    stack = [(start, [start])]
    visited = set()

    while stack:

        current, path = stack.pop()

        if current in visited:
            continue

        visited.add(current)

        # Goal test
        if current == goal:
            return path

        # Generate next states
        for neighbor in get_neighbors(current):

            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return None


# ============================================
# MAIN PROGRAM
# ============================================

print("======================================")
print("       8-PUZZLE USING DFS")
print("======================================")


# ============================================
# Initial State
# This state is 5 moves away from the goal
# ============================================

start = (
    1, 2, 3,
    5, 6, 0,
    4, 7, 8
)


# ============================================
# Goal State
# ============================================

goal = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)


# ============================================
# Display Initial State
# ============================================

print("\nInitial State:")
print_puzzle(start)


# ============================================
# Display Goal State
# ============================================

print("\nGoal State:")
print_puzzle(goal)


# ============================================
# Perform DFS
# ============================================

solution = dfs(start, goal)


# ============================================
# Display Result
# ============================================

if solution:

    print("\nSolution found!")

    print("Number of moves:", len(solution) - 1)

    print("\nSolution Path:")

    for i, state in enumerate(solution):

        print("\nStep", i)
        print_puzzle(state)

else:

    print("\nNo solution found.")
