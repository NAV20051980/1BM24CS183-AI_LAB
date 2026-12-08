import random

def calculate_cost(board):
    cost = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                cost += 1

    return cost


def hill_climbing(n):
    board = [random.randint(0, n - 1) for i in range(n)]

    while True:
        current_cost = calculate_cost(board)

        if current_cost == 0:
            return board

        best_board = board[:]
        best_cost = current_cost

        for col in range(n):
            for row in range(n):
                new_board = board[:]
                new_board[col] = row

                new_cost = calculate_cost(new_board)

                if new_cost < best_cost:
                    best_cost = new_cost
                    best_board = new_board

        if best_cost >= current_cost:
            board = [random.randint(0, n - 1) for i in range(n)]
        else:
            board = best_board


n = int(input("Enter number of queens: "))

solution = hill_climbing(n)

print("\nSolution:")
for row in range(n):
    for col in range(n):
        if solution[col] == row:
            print("Q", end=" ")
        else:
            print(".", end=" ")
    print()

print("Number of attacking pairs:", calculate_cost(solution))
