import random

# -------------------------------
# TIC-TAC-TOE
# Player 1 = X
# Computer = O
# -------------------------------

# Create 3x3 board
board = [" "] * 9


# Function to display the board
def display_board():
    print()
    print(" {} | {} | {} ".format(board[0], board[1], board[2]))
    print("---+---+---")
    print(" {} | {} | {} ".format(board[3], board[4], board[5]))
    print("---+---+---")
    print(" {} | {} | {} ".format(board[6], board[7], board[8]))
    print()


# Function to check whether a player has won
def check_winner(symbol):

    winning_positions = [
        [0, 1, 2],  # Row 1
        [3, 4, 5],  # Row 2
        [6, 7, 8],  # Row 3
        [0, 3, 6],  # Column 1
        [1, 4, 7],  # Column 2
        [2, 5, 8],  # Column 3
        [0, 4, 8],  # Diagonal
        [2, 4, 6]   # Diagonal
    ]

    for position in winning_positions:
        if (board[position[0]] == symbol and
            board[position[1]] == symbol and
            board[position[2]] == symbol):

            return True

    return False


# Function for computer's move
# Computer randomly selects an empty position
def computer_move():

    empty_positions = []

    for i in range(9):
        if board[i] == " ":
            empty_positions.append(i)

    if len(empty_positions) > 0:
        position = random.choice(empty_positions)
        board[position] = "O"

        print("Computer is making a move...")


# -------------------------------
# START OF THE GAME
# -------------------------------

print("================================")
print("          TIC-TAC-TOE")
print("================================")

print("You are X")
print("Computer is O")

print("\nCell numbers:")
print(" 1 | 2 | 3 ")
print("---+---+---")
print(" 4 | 5 | 6 ")
print("---+---+---")
print(" 7 | 8 | 9 ")

print("\nGame Started!")

# Main game loop
while True:

    # Display current board
    display_board()

    # ---------------------------
    # PLAYER MOVE
    # ---------------------------

    while True:

        try:
            position = int(input("Enter a position (1-9): "))

            # Check whether position is valid
            if position < 1 or position > 9:
                print("Invalid position! Enter a number between 1 and 9.")

            # Check whether position is already occupied
            elif board[position - 1] != " ":
                print("Position is already occupied!")
                print("Choose another position.")

            else:
                # Place X
                board[position - 1] = "X"
                break

        except ValueError:
            print("Please enter a valid number.")

    # ---------------------------
    # CHECK PLAYER WIN
    # ---------------------------

    if check_winner("X"):

        display_board()
        print("================================")
        print("           YOU WON!")
        print("================================")
        break

    # ---------------------------
    # CHECK DRAW
    # ---------------------------

    if " " not in board:

        display_board()
        print("================================")
        print("          GAME DRAW!")
        print("================================")
        break

    # ---------------------------
    # COMPUTER MOVE
    # ---------------------------

    computer_move()

    # Display board after computer move
    display_board()

    # ---------------------------
    # CHECK COMPUTER WIN
    # ---------------------------

    if check_winner("O"):

        print("================================")
        print("        COMPUTER WON!")
        print("================================")
        break

    # ---------------------------
    # CHECK DRAW
    # ---------------------------

    if " " not in board:

        print("================================")
        print("          GAME DRAW!")
        print("================================")
        break
