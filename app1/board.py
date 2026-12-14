import re

FILES = "abcdefgh"
EMPTY = "&nbsp;"

# FE0E keeps the black pawn from showing up as an emoji
BLACK_PAWN = "&#9823;&#xFE0E;"
WHITE_PAWN = "&#9817;"

# files a to h
BLACK_BACK_RANK = ["&#9820;", "&#9822;", "&#9821;", "&#9819;", "&#9818;", "&#9821;", "&#9822;", "&#9820;"]
WHITE_BACK_RANK = ["&#9814;", "&#9816;", "&#9815;", "&#9813;", "&#9812;", "&#9815;", "&#9816;", "&#9814;"]


class MoveError(ValueError):
    pass


def initial_board():
    board = {}
    for i, f in enumerate(FILES):
        for rank in range(1, 9):
            board[f"{f}{rank}"] = EMPTY
        board[f"{f}8"] = BLACK_BACK_RANK[i]
        board[f"{f}7"] = BLACK_PAWN
        board[f"{f}2"] = WHITE_PAWN
        board[f"{f}1"] = WHITE_BACK_RANK[i]
    return board


def board_rows(board):
    # rank 8 goes first so it ends up at the top
    rows = []
    for rank in range(8, 0, -1):
        rows.append([(f"{f}{rank}", board[f"{f}{rank}"]) for f in FILES])
    return rows


def normalize_square(text):
    square = (text or "").strip().lower()
    if not re.fullmatch("[a-h][1-8]", square):
        raise MoveError(f"'{text}' is not a valid square, try something like e2.")
    return square


def check_move(board, src, dst):
    # only checks that the move makes sense, not the actual chess rules
    if src == dst:
        raise MoveError("The two squares must be different.")
    if board[src] == EMPTY:
        raise MoveError(f"There is no piece on {src}.")


def apply_move(board, src, dst):
    check_move(board, src, dst)
    new_board = dict(board)
    new_board[dst] = new_board[src]
    new_board[src] = EMPTY
    return new_board
