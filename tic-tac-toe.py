from random import randrange

board = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]]
moves = {
    1: [0, 0], 2: [0, 1], 3: [0, 2],
    4: [1, 0], 5: [1, 1], 6: [1, 2],
    7: [2, 0], 8: [2, 1], 9: [2, 2],
}


def display_board(current_board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.
    horizontal = "+-------+-------+-------+"
    empty_row = "|       |       |       |"

    print(horizontal)
    for row in current_board:
        print(empty_row)
        print("|   ", end="")
        for cell in row:
            print(cell, "|".center(6), end="")
        print()
        print(empty_row)
        print(horizontal)


def enter_move(current_board):
    # The function accepts the board's current status, asks the user about their move,
    # checks the input, and updates the board according to the user's decision.

    board_copy = [row[:] for row in current_board]

    while True:
        try:
            player_move = int(input("Enter your move: "))
            row, col = moves[player_move]
        except (ValueError, KeyError):
            print("That position doesn't exists, chose another one")
            continue

        if board_copy[row][col] in ("X", "O"):
            print("That position is taken, chose another one")
            continue

        board_copy[row][col] = "O"
        return board_copy


def make_list_of_free_fields(current_board):
    # The function browses the board and builds a list of all the free squares;
    # the list consists of tuples, while each tuple is a pair of row and column numbers.
    free_squares = []

    for r, row in enumerate(current_board):
        for c, cell in enumerate(row):
            if cell not in ("X", "O"):
                free_squares.append((r, c))

    return free_squares


def draw_move(current_board):
    # The function draws the computer's move and updates the board.

    free_fields = make_list_of_free_fields(current_board)
    board_copy = [row[:] for row in current_board]

    if free_fields:
        computer_move = randrange(len(free_fields))
        row, col = free_fields[computer_move]

        board_copy[row][col] = "X"
    return board_copy


def victory_for(current_board, sign):
    # The function analyzes the board's status in order to check if
    # the player using 'O's or 'X's has won the game

    def check(line):
        return len(set(line)) == 1 and sign in line

    lines = []

    # rows
    lines.extend(current_board)

    # columns
    for i in range(3):
        lines.append(
            (current_board[0][i], current_board[1][i], current_board[2][i]))

    # diagonals
    lines.append(
        (current_board[0][0], current_board[1][1], current_board[2][2]))
    lines.append(
        (current_board[0][2], current_board[1][1], current_board[2][0]))

    for line in lines:
        if check(line):
            return True
    return False


def win_logic(current_board):
    if victory_for(current_board, "X"):
        print('['+"Computer wins".center(23, '-')+']')
        return True
    elif victory_for(current_board, "O"):
        print('['+"You win!".center(23, '-')+']')
        return True
    elif not make_list_of_free_fields(current_board):
        print('['+"Is a tie".center(23, '-')+']')
        return True


while True:
    print('['+"Computer's Turn".center(23, '-')+']')
    board = draw_move(board)
    display_board(board)
    if win_logic(board):
        break
    print('['+"Your Turn".center(23, '-')+']')
    board = enter_move(board)
    display_board(board)
    if win_logic(board):
        break
