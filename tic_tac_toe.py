"""Игровая логика «Крестиков-ноликов»."""

import random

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


def format_board(board):
    """Вернуть поле 3×3 в виде текста для терминала."""
    labels = [
        board[index] if board[index] != EMPTY else str(index + 1)
        for index in range(9)
    ]
    return (
        f" {labels[0]} | {labels[1]} | {labels[2]}\n"
        "---+---+---\n"
        f" {labels[3]} | {labels[4]} | {labels[5]}\n"
        "---+---+---\n"
        f" {labels[6]} | {labels[7]} | {labels[8]}"
    )


def parse_move(text, board):
    """Разобрать ход игрока.

    Вернуть индекс клетки от 0 до 8, None для выхода по q или выбросить
    ValueError с понятным сообщением при ошибке ввода.
    """
    move_text = text.strip()
    if move_text.lower() == "q":
        return None
    if not move_text:
        raise ValueError(
            "Ход не может быть пустым. Введите номер клетки от 1 до 9."
        )
    try:
        cell_number = int(move_text)
    except ValueError:
        raise ValueError("Нужно ввести целое число от 1 до 9.")
    if cell_number < 1 or cell_number > 9:
        raise ValueError("Число должно быть от 1 до 9.")
    cell_index = cell_number - 1
    if board[cell_index] != EMPTY:
        raise ValueError(f"Клетка {cell_number} уже занята.")
    return cell_index


def read_player_move(board, input_func=input, output_func=print):
    """Запросить ход игрока, пока он не введёт корректное значение или q."""
    while True:
        text = input_func("Ваш ход (1–9, q — выход): ")
        try:
            move = parse_move(text, board)
        except ValueError as error:
            output_func(f"Ошибка: {error}")
            continue
        return move


def ask_play_again(input_func=input, output_func=print):
    """Спросить, сыграть ли ещё. Вернуть True для новой партии."""
    while True:
        answer = input_func("Сыграть ещё? (д/н): ").strip().lower()
        if answer in ("д", "да"):
            return True
        if answer in ("н", "нет", "q"):
            return False
        output_func("Ошибка: введите «д» или «н» (q — выход).")


def find_winning_move(board, symbol):
    """Найти клетку, сразу дающую symbol три в ряд, или вернуть None."""
    for line in WINNING_LINES:
        cells = [board[index] for index in line]
        if cells.count(symbol) == 2 and cells.count(EMPTY) == 1:
            return line[cells.index(EMPTY)]
    return None


def get_computer_move(board):
    """Выбрать клетку для хода компьютера."""
    winning_move = find_winning_move(board, "O")
    if winning_move is not None:
        return winning_move
    blocking_move = find_winning_move(board, "X")
    if blocking_move is not None:
        return blocking_move
    free_cells = [index for index, cell in enumerate(board) if cell == EMPTY]
    return random.choice(free_cells)


def get_result_message(board):
    """Вернуть сообщение о результате партии или None, если она идёт."""
    winner = get_winner(board)
    if winner == "X":
        return "Вы выиграли!"
    if winner == "O":
        return "Компьютер выиграл."
    if is_draw(board):
        return "Ничья."
    return None


def play_one_game(board, input_func=input, output_func=print):
    """Провести одну партию.

    Вернуть False, если игрок вышел командой q, иначе True.
    """
    output_func(format_board(board))
    while True:
        move = read_player_move(board, input_func, output_func)
        if move is None:
            return False

        board[move] = "X"
        output_func(format_board(board))
        result = get_result_message(board)
        if result is not None:
            output_func(result)
            return True

        computer_move = get_computer_move(board)
        board[computer_move] = "O"
        output_func(format_board(board))
        result = get_result_message(board)
        if result is not None:
            output_func(result)
            return True


def play_game(input_func=input, output_func=print):
    """Запускать партии, пока игрок не откажется играть или не введёт q."""
    while True:
        board = [EMPTY] * 9
        if not play_one_game(board, input_func, output_func):
            return
        if not ask_play_again(input_func, output_func):
            return


if __name__ == "__main__":
    play_game()
