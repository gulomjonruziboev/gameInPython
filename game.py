import random


def print_board(board):
    print()
    for row in range(3):
        start = row * 3
        print(f" {board[start]} | {board[start + 1]} | {board[start + 2]} ")
        if row < 2:
            print("---+---+---")
    print()


def winner(board, mark):
    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    return any(board[a] == board[b] == board[c] == mark for a, b, c in wins)


def board_full(board):
    return all(cell in ("X", "O") for cell in board)


def available_moves(board):
    return [i for i, cell in enumerate(board) if cell not in ("X", "O")]


def player_move(board):
    while True:
        move = input("Choose a square (1-9): ").strip()
        if not move.isdigit():
            print("Please enter a number from 1 to 9.")
            continue

        idx = int(move) - 1
        if idx not in range(9):
            print("That square is out of range.")
            continue
        if board[idx] in ("X", "O"):
            print("That square is already taken.")
            continue
        return idx


def best_computer_move(board):
    # 1) Win now if possible
    for idx in available_moves(board):
        trial = board[:]
        trial[idx] = "O"
        if winner(trial, "O"):
            return idx

    # 2) Block player win
    for idx in available_moves(board):
        trial = board[:]
        trial[idx] = "X"
        if winner(trial, "X"):
            return idx

    # 3) Take center
    if board[4] not in ("X", "O"):
        return 4

    # 4) Prefer corners
    corners = [i for i in (0, 2, 6, 8) if board[i] not in ("X", "O")]
    if corners:
        return random.choice(corners)

    # 5) Take any remaining side
    return random.choice(available_moves(board))


def play():
    board = [str(i) for i in range(1, 10)]
    print("Welcome to Tic-Tac-Toe!")
    print("You are X. Computer is O.")

    while True:
        print_board(board)

        # Player turn
        p_idx = player_move(board)
        board[p_idx] = "X"

        if winner(board, "X"):
            print_board(board)
            print("You win!")
            return
        if board_full(board):
            print_board(board)
            print("It's a draw!")
            return

        # Computer turn
        c_idx = best_computer_move(board)
        board[c_idx] = "O"
        print(f"Computer chooses square {c_idx + 1}.")

        if winner(board, "O"):
            print_board(board)
            print("Computer wins!")
            return
        if board_full(board):
            print_board(board)
            print("It's a draw!")
            return


if __name__ == "__main__":
    play()
