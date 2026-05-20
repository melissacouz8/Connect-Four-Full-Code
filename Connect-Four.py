# Default parameters
WIDTH = 7
HEIGHT = 6

# Generated parameters
board = [[None for x in range(WIDTH)] for y in range(HEIGHT)]

running = True

# Function to print the board
def print_board():
    for y in range(HEIGHT):
        print(HEIGHT - y, end=" ")

        for x in range(WIDTH):
            if board[y][x]:
                print(board[y][x], end=" ")
            else:
                print(".", end=" ")
        print()

    print("  ", end="")
    for x in range(WIDTH):
        print(x + 1, end=" ")
    print("\n")


# Function to test if either player has won
def test():
    global running

    for y in range(HEIGHT):
        for x in range(WIDTH):

            char = board[y][x]

            if char is None:
                continue

            # Check vertical
            if y + 3 < HEIGHT:
                if all(board[y + i][x] == char for i in range(4)):
                    print_board()
                    print(char + " wins!")
                    running = False

            # Check horizontal
            if x + 3 < WIDTH:
                if all(board[y][x + i] == char for i in range(4)):
                    print_board()
                    print(char + " wins!")
                    running = False

            # Check diagonal down-right
            if x + 3 < WIDTH and y + 3 < HEIGHT:
                if all(board[y + i][x + i] == char for i in range(4)):
                    print_board()
                    print(char + " wins!")
                    running = False

            # Check diagonal up-right
            if x + 3 < WIDTH and y - 3 >= 0:
                if all(board[y - i][x + i] == char for i in range(4)):
                    print_board()
                    print(char + " wins!")
                    running = False


# Function to play the game
def make_move(char):
    global running

    if not running:
        return

    print_board()

    x = int(input(f"{char}'s turn (1-7): ")) - 1
    print()

    # Check if input is valid
    if x < 0 or x >= WIDTH:
        print("Invalid column!")
        return

    # place the piece in the lowest available position
    for y in range(HEIGHT - 1, -1, -1):
        if board[y][x] is None:
            board[y][x] = char
            test()
            return

    print("Column is full!")


# Main loop
while running:
    make_move("X")

    if running:
        make_move("O")
