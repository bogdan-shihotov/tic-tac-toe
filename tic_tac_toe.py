"""Игровая логика «Крестиков-ноликов»."""

EMPTY = " "

WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # строки
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # столбцы
    (0, 4, 8), (2, 4, 6),             # диагонали
)


def get_winner(board):
    """Вернуть "X", "O" или None, если победителя нет."""
    for first, second, third in WINNING_LINES:
        if (
            board[first] != EMPTY
            and board[first] == board[second] == board[third]
        ):
            return board[first]
    return None


def is_draw(board):
    """Вернуть True, если поле заполнено и победителя нет."""
    return all(cell != EMPTY for cell in board) and get_winner(board) is None
