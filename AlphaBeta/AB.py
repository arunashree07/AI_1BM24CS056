import math
import random

ROWS = 6
COLS = 7

EMPTY = 0
PLAYER = 1
AI = 2

WINDOW_LENGTH = 4


def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]


def drop_piece(board, row, col, piece):
    board[row][col] = piece


def is_valid_location(board, col):
    return board[0][col] == EMPTY


def get_next_open_row(board, col):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == EMPTY:
            return r
    return None


def print_board(board):
    print("\n  0 1 2 3 4 5 6")
    print(" ---------------")
    for row in board:
        print("| " + " ".join(str(cell) if cell != 0 else "." for cell in row) + " |")
    print(" ---------------\n")


def winning_move(board, piece):
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c + i] == piece for i in range(4)):
                return True

    for c in range(COLS):
        for r in range(ROWS - 3):
            if all(board[r + i][c] == piece for i in range(4)):
                return True

    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i][c + i] == piece for i in range(4)):
                return True

    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i][c + i] == piece for i in range(4)):
                return True

    return False


def evaluate_window(window, piece):
    score = 0
    opp_piece = PLAYER if piece == AI else AI

    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opp_piece) == 3 and window.count(EMPTY) == 1:
        score -= 4

    return score


def score_position(board, piece):
    score = 0

    center_array = [board[r][COLS // 2] for r in range(ROWS)]
    center_count = center_array.count(piece)
    score += center_count * 3

    for r in range(ROWS):
        row_array = board[r]
        for c in range(COLS - 3):
            window = row_array[c : c + WINDOW_LENGTH]
            score += evaluate_window(window, piece)

    for c in range(COLS):
        col_array = [board[r][c] for r in range(ROWS)]
        for r in range(ROWS - 3):
            window = col_array[r : r + WINDOW_LENGTH]
            score += evaluate_window(window, piece)

    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)

    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r + 3 - i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(window, piece)

    return score


def get_valid_locations(board):
    return [col for col in range(COLS) if is_valid_location(board, col)]


def is_terminal_node(board):
    return (
        winning_move(board, PLAYER)
        or winning_move(board, AI)
        or len(get_valid_locations(board)) == 0
    )


def minimax(board, depth, alpha, beta, maximizing_player):
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)

    if depth == 0 or is_terminal:
        if is_terminal:
            if winning_move(board, AI):
                return (None, 1_000_000)
            elif winning_move(board, PLAYER):
                return (None, -1_000_000)
            else:
                return (None, 0)
        else:
            return (None, score_position(board, AI))

    if maximizing_player:
        value = -math.inf
        best_col = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = [r[:] for r in board]
            drop_piece(b_copy, row, col, AI)
            new_score = minimax(b_copy, depth - 1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value

    else:
        value = math.inf
        best_col = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = [r[:] for r in board]
            drop_piece(b_copy, row, col, PLAYER)
            new_score = minimax(b_copy, depth - 1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value


def play_game():
    board = create_board()
    game_over = False
    turn = random.choice([PLAYER, AI])
    search_depth = 5

    print("Welcome to Connect 4! You are '1', AI is '2'.")
    print_board(board)

    while not game_over:
        if turn == PLAYER:
            try:
                col = int(input("Your turn! Choose a column (0-6): "))
                if col < 0 or col >= COLS or not is_valid_location(board, col):
                    print("Invalid column. Try again.")
                    continue
            except ValueError:
                print("Please enter a number between 0 and 6.")
                continue

            row = get_next_open_row(board, col)
            drop_piece(board, row, col, PLAYER)

            if winning_move(board, PLAYER):
                print_board(board)
                print("Congratulations! You beat the AI!")
                game_over = True

            turn = AI

        else:
            print("AI is thinking...")
            col, _ = minimax(board, search_depth, -math.inf, math.inf, True)

            if is_valid_location(board, col):
                row = get_next_open_row(board, col)
                drop_piece(board, row, col, AI)

                if winning_move(board, AI):
                    print_board(board)
                    print("AI wins! Better luck next time.")
                    game_over = True

                turn = PLAYER

        if not game_over:
            print_board(board)
            if len(get_valid_locations(board)) == 0:
                print("It's a draw!")
                game_over = True


if __name__ == "__main__":
    play_game()
