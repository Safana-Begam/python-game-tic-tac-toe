from random import randrange


def display_board(board):
    print("+-------" * 3, "+", sep="")
    for row in range(3):
        print("|       " * 3, "|", sep="")
        for col in range(3):
            print("|   " + str(board[row][col]) + "   ", end="")
        print("|")
        print("|       " * 3, "|", sep="")
        print("+-------" * 3, "+", sep="")


def enter_move(board):
    while True:
        move = input("Your turn! Enter your move (1-9): ")
        if not (move.isdigit() and 1 <= int(move) <= 9):
            print("Invalid input! Choose a number from 1 to 9.")
            continue

        move = int(move) - 1
        row, col = move // 3, move % 3

        if board[row][col] in ['X', 'O']:
            print("That cell is already taken!")
            continue

        board[row][col] = 'O'
        break


def make_list_of_free_fields(board):
    free = []
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ['X', 'O']:
                free.append((r, c))
    return free


def victory_for(board, sgn):
    for i in range(3):
        if all(board[i][j] == sgn for j in range(3)):
            return True
        if all(board[j][i] == sgn for j in range(3)):
            return True

    if all(board[i][i] == sgn for i in range(3)):
        return True
    if all(board[i][2 - i] == sgn for i in range(3)):
        return True

    return False


def draw_move(board):
    print("Computer's turn...")
    free = make_list_of_free_fields(board)

    # Try to win
    for row, col in free:
        board[row][col] = 'X'
        if victory_for(board, 'X'):
            return
        board[row][col] = row * 3 + col + 1

    # Try to block player
    for row, col in free:
        board[row][col] = 'O'
        if victory_for(board, 'O'):
            board[row][col] = 'X'
            return
        board[row][col] = row * 3 + col + 1

    # Random move
    row, col = free[randrange(len(free))]
    board[row][col] = 'X'


def play_game():
    board = [[3 * j + i + 1 for i in range(3)] for j in range(3)]
    board[1][1] = 'X'  # computer starts
    human_turn = True

    while True:
        display_board(board)

        if human_turn:
            enter_move(board)
            if victory_for(board, 'O'):
                display_board(board)
                print("🎉 You won!")
                return
        else:
            draw_move(board)
            if victory_for(board, 'X'):
                display_board(board)
                print("💻 Computer won!")
                print("Better luck next time 😌")
                return

        if not make_list_of_free_fields(board):
            display_board(board)
            print("🤝 It's a tie!")
            return

        human_turn = not human_turn


# ---- Game Loop ----

while True:
    play_game()
    choice = input("Do you want to try again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for playing! 👋")
        break
