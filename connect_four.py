
# Creates the board for the players
def initialize_board(length, height):
    board = [["-"] * length for i in range(height)]
    return board

# Prints the board ae aesthetically
def print_board(board):
    for row_id in range(len(board)):
        for column_id in range(len(board[row_id])):
            print(board[row_id][column_id], end=" ")
        print()

# Places a token for the player
def insert_chip(token, column, board):
    # Reversed so I can loop up the board. Doing it this way makes more sense in my brain.
    rev_board = board[::-1]
    for row in range(len(rev_board)):
        if rev_board[row][column] != "-":
            continue
        else:
            rev_board[row][column] = token
            board = rev_board[::-1]
            break

# Checks to see if the game has ended after a move
def check_if_winner(board, col, row, played_token):
    # -1 = Tie
    # False = not ended yet
    # True = Win

    # Check for Tie
    tie = True
    for row in board:
        if "-" not in row:
            continue
        else:
            tie = False
            break
    if tie:
        return -1

    # Check for win
    # First, checking rows
    for row in board:
        streak = 0
        for item in row:
            if item == played_token:
                streak += 1

                if streak == 4:
                    return True

            else:
                streak = 0

    # Now, check for columns
    column_streaks = [0] * len(board[0])
    for row_id in range(len(board)):
        for column_id in range(len(board[row_id])):
            if board[row_id][column_id] == played_token:
                column_streaks[column_id] += 1

                if 4 in column_streaks:
                    return True

            else:
                column_streaks[column_id] = 0

    return False

# Runs the game
def main():
    height = int(input("What would you like the height of the board to be? "))
    length = int(input("What would you like the length of the board to be? "))

    board = initialize_board(length, height)
    print_board(board)

    print("Player 1: x")
    print("Player 2: o")

    # Loops the turns until someone wins.
    while True:
        # Player 1's Turn
        p1_column = int(input("Player 1: Which column would you like to choose? "))
        insert_chip("x", p1_column, board)
        print_board(board)

        # Checks outcome and ends game if needed for player 1.
        outcome = check_if_winner(board, 0, 0, "x")
        if outcome == -1:
            print("Draw. Nobody wins.")
            break
        elif outcome == 0:
            pass
        elif outcome == 1:
            print("Player 1 won the game!")
            break

        # Player 2's Turn
        p1_column = int(input("Player 2: Which column would you like to choose? "))
        insert_chip("o", p1_column, board)
        print_board(board)

        # Checks outcome and ends game if needed for player 2.
        outcome = check_if_winner(board, 0, 0, "o")
        if outcome == -1:
            print("Draw. Nobody wins.")
            break
        elif outcome == 0:
            pass
        elif outcome == 1:
            print("Player 2 won the game!")
            break


if __name__ == "__main__":
    main()