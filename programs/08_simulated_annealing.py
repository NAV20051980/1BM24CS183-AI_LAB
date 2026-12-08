
import random
import math

def calculate_cost(board):
    cost = 0

    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                cost += 1

    return cost


def display_board(board):
    print("\nFinal Chessboard:")

    for row in range(1, 9):
        for col in range(8):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def simulated_annealing():
    board = [random.randint(1, 8) for i in range(8)]

    temperature = 10
    cooling_rate = 0.95

    print("Initial State:", board)
    print("Initial Cost:", calculate_cost(board))

    for step in range(10000):

        current_cost = calculate_cost(board)

        if current_cost == 0:
            print("\nGoal State Reached!")
            break

        neighbor = board[:]

        col = random.randint(0, 7)
        row = random.randint(1, 8)

        while row == neighbor[col]:
            row = random.randint(1, 8)

        neighbor[col] = row

        next_cost = calculate_cost(neighbor)
        delta = next_cost - current_cost

        if delta < 0:
            board = neighbor
        else:
            probability = math.exp(-delta / temperature)
            if random.random() < probability:
                board = neighbor

        print("\nIteration:", step + 1)
        print("Current Cost:", current_cost)
        print("Next Cost:", next_cost)
        print("Temperature:", round(temperature, 4))

        if delta > 0:
            print("Acceptance Probability:", round(probability, 4))

        temperature *= cooling_rate

        if temperature < 0.0001:
            print("\nTemperature too low!")
            break

    print("\nFinal State:", board)
    print("Final Cost:", calculate_cost(board))

    if calculate_cost(board) == 0:
        display_board(board)


simulated_annealing()
