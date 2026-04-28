def print_board(board):
    print("\nPlay Ground: ")
    for row in board:
        print(" | ".join(row))
        print("-" * 10)


def check_win(board, player): 
    # rows
    for row in board: 
        if row[0] == row[1] == row[2] == player: 
            return True

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]  == player: 
            return True

    # \ or /
    if board[0][0] == board[1][1] == board[2][2] == player: 
        return True
    if board[0][2] == board[1][1] == board[2][0] == player: 
        return True

    return False


def is_draw(board): 
    for row in board: 
        for cell in row:
            if cell == " ": 
                return False
    return True


def get_empty(board): 
    empty = []
    for r in range(3): 
        for c in range(3): 
            if board[r][c] == " ": 
                empty.append((r, c))
    return empty

import random

# AI level1 
def ai_level_1(board): 
    return random.choice(get_empty(board))


# AI level2
def ai_level_2(board, ai_player): 
    empty = get_empty(board)
    nearby_moves = []
    #check empty
    for r, c in empty:
        # check nearby
        for dr in [-1, 0, 1]: 
            for dc in [-1, 0, 1]: 
                nr = r + dr
                nc = c + dc
                # in board
                if 0 <= nr < 3 and 0 <= nc < 3: 
                    if board[nr][nc] == ai_player: 
                        nearby_moves.append((r, c))

    if nearby_moves:
        return random.choice(nearby_moves)

    return random.choice(empty)


def get_ai_move(board, level, ai_player):
    if level == 1:
        return ai_level_1(board)
    else:
        return ai_level_2(board, ai_player)


def tic_tac_toe():
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    print("How many players?")
    print("1. One player (vs AI)")
    print("2. Two players")

    num_players = int(input("Enter 1 or 2: "))

    ai_level = 0
    if num_players == 1:
        print("Choose AI level:")
        print("1. Random")
        print("2. Near itself")
        ai_level = int(input("Enter AI level: "))

    current_player = "X"

    while True:
        print_board(board)

        # AI move
        if num_players == 1 and current_player == "O":
            print("AI is thinking...")
            row, col = get_ai_move(board, ai_level, "O")
            board[row][col] = "O"

        # Player move
        else:
            print("Player", current_player, "turn")

            try:
                row = int(input("Row (0-2): "))
                col = int(input("Col (0-2): "))
            except ValueError:
                print("Invalid input.")
                continue

            if not (0 <= row <= 2 and 0 <= col <= 2):
                print("Out of bounds.")
                continue

            if board[row][col] != " ":
                print("Cell occupied.")
                continue

            board[row][col] = current_player

        # Check game end
        if check_win(board, current_player): 
            print_board(board)
            print("Player", current_player, "wins!")
            break

        if is_draw(board): 
            print_board(board)
            print("Draw!")
            break

        # switch player
        current_player = "O" if current_player == "X" else "X"


tic_tac_toe()