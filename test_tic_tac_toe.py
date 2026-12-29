import unittest
from unittest.mock import patch

import tic_tac_toe
from tic_tac_toe import get_winner, is_draw


EMPTY = " "


def make_board(x_cells=(), o_cells=()):
    """Создать поле 3×3; номера клеток 1–9, как в SPEC.md."""
    board = [EMPTY] * 9
    for cell in x_cells:
        board[cell - 1] = "X"
    for cell in o_cells:
        board[cell - 1] = "O"
    return board


class FakeInput:
    """Подменяет input(): выдаёт заданные ответы и запоминает приглашения."""

    def __init__(self, answers):
        self.answers = iter(answers)
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return next(self.answers)


class TestWinner(unittest.TestCase):
    def test_x_wins_in_rows(self):
        cases = [
            ((1, 2, 3), (4, 8)),
            ((4, 5, 6), (1, 8)),
            ((7, 8, 9), (1, 5)),
        ]
        for x_cells, o_cells in cases:
            with self.subTest(x_cells=x_cells):
                board = make_board(x_cells=x_cells, o_cells=o_cells)
                self.assertEqual(get_winner(board), "X")

    def test_o_wins_in_rows(self):
        cases = [
            ((1, 2, 3), (4, 6, 8)),
            ((4, 5, 6), (1, 3, 8)),
            ((7, 8, 9), (1, 5, 6)),
        ]
        for o_cells, x_cells in cases:
            with self.subTest(o_cells=o_cells):
                board = make_board(x_cells=x_cells, o_cells=o_cells)
                self.assertEqual(get_winner(board), "O")

    def test_x_wins_in_columns(self):
        cases = [
            ((1, 4, 7), (2, 9)),
            ((2, 5, 8), (1, 9)),
            ((3, 6, 9), (1, 2)),
        ]
        for x_cells, o_cells in cases:
            with self.subTest(x_cells=x_cells):
                board = make_board(x_cells=x_cells, o_cells=o_cells)
                self.assertEqual(get_winner(board), "X")

    def test_o_wins_in_columns(self):
        cases = [
            ((1, 4, 7), (2, 3, 8)),
            ((2, 5, 8), (1, 3, 9)),
            ((3, 6, 9), (1, 2, 4)),
        ]
        for o_cells, x_cells in cases:
            with self.subTest(o_cells=o_cells):
                board = make_board(x_cells=x_cells, o_cells=o_cells)
                self.assertEqual(get_winner(board), "O")

    def test_x_wins_on_diagonals(self):
        cases = [
            ((1, 5, 9), (2, 3)),
            ((3, 5, 7), (1, 2)),
        ]
        for x_cells, o_cells in cases:
            with self.subTest(x_cells=x_cells):
                board = make_board(x_cells=x_cells, o_cells=o_cells)
                self.assertEqual(get_winner(board), "X")

    def test_o_wins_on_diagonals(self):
        cases = [
            ((1, 5, 9), (2, 3, 6)),
            ((3, 5, 7), (1, 2, 9)),
        ]
        for o_cells, x_cells in cases:
            with self.subTest(o_cells=o_cells):
                board = make_board(x_cells=x_cells, o_cells=o_cells)
                self.assertEqual(get_winner(board), "O")

    def test_no_winner_returns_none(self):
        board = make_board(x_cells=(1, 5), o_cells=(2, 9))
        self.assertIsNone(get_winner(board))


class TestDraw(unittest.TestCase):
    def test_full_board_without_winner_is_draw(self):
        board = make_board(
            x_cells=(1, 3, 4, 8, 9),
            o_cells=(2, 5, 6, 7),
        )
        self.assertTrue(is_draw(board))

    def test_incomplete_board_is_not_draw(self):
        board = make_board(
            x_cells=(1, 3, 4, 8),
            o_cells=(2, 5, 6, 7),
        )
        self.assertFalse(is_draw(board))

    def test_full_board_with_winner_is_not_draw(self):
        board = make_board(
            x_cells=(1, 2, 3, 5, 7),
            o_cells=(4, 6, 8, 9),
        )
        self.assertFalse(is_draw(board))


class TestParseMove(unittest.TestCase):
    def setUp(self):
        self.board = [EMPTY] * 9

    def test_accepts_all_cell_numbers(self):
        for number in range(1, 10):
            with self.subTest(number=number):
                self.assertEqual(
                    tic_tac_toe.parse_move(str(number), self.board),
                    number - 1,
                )

    def test_ignores_spaces_around_number(self):
        self.assertEqual(tic_tac_toe.parse_move("  5  ", self.board), 4)

    def test_accepts_free_cell_on_partially_filled_board(self):
        board = make_board(x_cells=(1, 5), o_cells=(2, 9))
        self.assertEqual(tic_tac_toe.parse_move("3", board), 2)

    def test_recognizes_q_regardless_of_case(self):
        for text in ("q", "Q", " q ", "Q "):
            with self.subTest(text=text):
                self.assertIsNone(tic_tac_toe.parse_move(text, self.board))

    def test_rejects_empty_input(self):
        for text in ("", "   "):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "пуст"):
                    tic_tac_toe.parse_move(text, self.board)

    def test_rejects_non_numeric_input(self):
        for text in ("abc", "1.5", "q1"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "целое число"):
                    tic_tac_toe.parse_move(text, self.board)

    def test_rejects_number_out_of_range(self):
        for text in ("0", "10", "-1"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "от 1 до 9"):
                    tic_tac_toe.parse_move(text, self.board)

    def test_rejects_occupied_cell(self):
        board = make_board(x_cells=(5,), o_cells=(9,))
        with self.assertRaisesRegex(ValueError, "Клетка 5 уже занята"):
            tic_tac_toe.parse_move("5", board)

    def test_rejects_occupied_cell_with_spaces(self):
        board = make_board(o_cells=(1,))
        with self.assertRaisesRegex(ValueError, "Клетка 1 уже занята"):
            tic_tac_toe.parse_move(" 1 ", board)


class TestFormatBoard(unittest.TestCase):
    def test_empty_board_shows_cell_numbers(self):
        expected = (
            " 1 | 2 | 3\n"
            "---+---+---\n"
            " 4 | 5 | 6\n"
            "---+---+---\n"
            " 7 | 8 | 9"
        )
        self.assertEqual(tic_tac_toe.format_board([EMPTY] * 9), expected)

    def test_board_shows_marks_in_occupied_cells(self):
        board = make_board(x_cells=(5,), o_cells=(9,))
        expected = (
            " 1 | 2 | 3\n"
            "---+---+---\n"
            " 4 | X | 6\n"
            "---+---+---\n"
            " 7 | 8 | O"
        )
        self.assertEqual(tic_tac_toe.format_board(board), expected)


class TestComputerMove(unittest.TestCase):
    def test_computer_takes_winning_move(self):
        board = make_board(x_cells=(4, 8), o_cells=(1, 2))
        self.assertEqual(tic_tac_toe.get_computer_move(board), 2)

    def test_computer_blocks_player_winning_move(self):
        board = make_board(x_cells=(1, 2), o_cells=(4, 8))
        self.assertEqual(tic_tac_toe.get_computer_move(board), 2)

    def test_computer_prefers_win_over_block(self):
        board = make_board(x_cells=(1, 2), o_cells=(4, 5))
        self.assertEqual(tic_tac_toe.get_computer_move(board), 5)

    def test_computer_chooses_only_free_cell_at_random(self):
        board = make_board(x_cells=(1, 5), o_cells=(2, 9))
        with patch(
            "random.choice",
            side_effect=lambda free_cells: free_cells[0],
        ) as choose:
            move = tic_tac_toe.get_computer_move(board)

        self.assertEqual(move, 2)
        self.assertEqual(choose.call_args.args[0], [2, 3, 5, 6, 7])


class TestReadPlayerMove(unittest.TestCase):
    def test_returns_cell_index_for_valid_move(self):
        board = [EMPTY] * 9
        answers = FakeInput(["5"])
        outputs = []
        move = tic_tac_toe.read_player_move(board, answers, outputs.append)
        self.assertEqual(move, 4)
        self.assertEqual(outputs, [])
        self.assertEqual(len(answers.prompts), 1)
        self.assertIn("1–9", answers.prompts[0])
        self.assertIn("q", answers.prompts[0])

    def test_shows_errors_and_repeats_until_valid_move(self):
        board = make_board(x_cells=(5,))
        answers = FakeInput(["", "abc", "10", "5", "2"])
        outputs = []
        move = tic_tac_toe.read_player_move(board, answers, outputs.append)
        self.assertEqual(move, 1)
        self.assertEqual(len(answers.prompts), 5)
        self.assertEqual(len(outputs), 4)
        for message in outputs:
            self.assertTrue(message.startswith("Ошибка:"))
        self.assertEqual(board, make_board(x_cells=(5,)))

    def test_q_returns_none(self):
        for answer in ("q", "Q", " q "):
            with self.subTest(answer=answer):
                board = [EMPTY] * 9
                answers = FakeInput([answer])
                outputs = []
                move = tic_tac_toe.read_player_move(
                    board, answers, outputs.append
                )
                self.assertIsNone(move)
                self.assertEqual(outputs, [])


class TestAskPlayAgain(unittest.TestCase):
    def test_yes_answers_return_true(self):
        for answer in ("д", "да", "Д", " ДА ", "д "):
            with self.subTest(answer=answer):
                answers = FakeInput([answer])
                outputs = []
                self.assertTrue(
                    tic_tac_toe.ask_play_again(answers, outputs.append)
                )
                self.assertEqual(outputs, [])

    def test_no_and_q_answers_return_false(self):
        for answer in ("н", "нет", "Н", " НЕТ ", "q", "Q", " q "):
            with self.subTest(answer=answer):
                answers = FakeInput([answer])
                outputs = []
                self.assertFalse(
                    tic_tac_toe.ask_play_again(answers, outputs.append)
                )
                self.assertEqual(outputs, [])

    def test_invalid_answer_shows_error_and_repeats_question(self):
        answers = FakeInput(["", "maybe", "д"])
        outputs = []
        result = tic_tac_toe.ask_play_again(answers, outputs.append)
        self.assertTrue(result)
        self.assertEqual(len(answers.prompts), 3)
        self.assertEqual(len(outputs), 2)
        for message in outputs:
            self.assertTrue(message.startswith("Ошибка:"))
        self.assertIn("Сыграть ещё?", answers.prompts[0])


class TestPlayOneGame(unittest.TestCase):
    def test_player_win_shows_final_board_and_result(self):
        board = [EMPTY] * 9
        answers = FakeInput(["1", "2", "3"])
        outputs = []
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[3, 7],
        ) as computer_move:
            finished = tic_tac_toe.play_one_game(
                board, answers, outputs.append
            )

        self.assertTrue(finished)
        self.assertEqual(outputs[0], tic_tac_toe.format_board([EMPTY] * 9))
        self.assertEqual(outputs[-2], tic_tac_toe.format_board(board))
        self.assertEqual(outputs[-1], "Вы выиграли!")
        self.assertEqual(board[0:3], ["X", "X", "X"])
        self.assertEqual(computer_move.call_count, 2)

    def test_computer_win_shows_result(self):
        board = [EMPTY] * 9
        answers = FakeInput(["4", "5", "8"])
        outputs = []
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[0, 1, 2],
        ) as computer_move:
            finished = tic_tac_toe.play_one_game(
                board, answers, outputs.append
            )

        self.assertTrue(finished)
        self.assertEqual(outputs[-1], "Компьютер выиграл.")
        self.assertEqual(computer_move.call_count, 3)

    def test_draw_shows_result(self):
        board = [EMPTY] * 9
        answers = FakeInput(["1", "3", "4", "8", "9"])
        outputs = []
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[1, 4, 5, 6],
        ) as computer_move:
            finished = tic_tac_toe.play_one_game(
                board, answers, outputs.append
            )

        self.assertTrue(finished)
        self.assertEqual(outputs[-1], "Ничья.")
        self.assertTrue(all(cell != EMPTY for cell in board))
        self.assertEqual(computer_move.call_count, 4)

    def test_invalid_moves_show_errors_and_do_not_change_state(self):
        board = [EMPTY] * 9
        answers = FakeInput(["", "abc", "10", "1", "1", "2", "3"])
        outputs = []
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[4, 5],
        ) as computer_move:
            finished = tic_tac_toe.play_one_game(
                board, answers, outputs.append
            )

        self.assertTrue(finished)
        errors = [
            message for message in outputs if message.startswith("Ошибка:")
        ]
        self.assertEqual(len(errors), 4)
        self.assertEqual(outputs[-1], "Вы выиграли!")
        self.assertEqual(computer_move.call_count, 2)

    def test_q_returns_false_without_finishing_game(self):
        for answer in ("q", "Q", " q "):
            with self.subTest(answer=answer):
                board = [EMPTY] * 9
                answers = FakeInput([answer])
                outputs = []
                finished = tic_tac_toe.play_one_game(
                    board, answers, outputs.append
                )
                self.assertFalse(finished)
                self.assertEqual(
                    outputs, [tic_tac_toe.format_board([EMPTY] * 9)]
                )
                self.assertEqual(board, [EMPTY] * 9)


class TestPlayGame(unittest.TestCase):
    def test_play_again_starts_new_empty_game_and_q_exits(self):
        answers = FakeInput(["1", "2", "3", "д", "q"])
        outputs = []
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[3, 7],
        ) as computer_move:
            tic_tac_toe.play_game(answers, outputs.append)

        empty_board = tic_tac_toe.format_board([EMPTY] * 9)
        self.assertEqual(outputs.count(empty_board), 2)
        self.assertEqual(outputs[-1], empty_board)
        self.assertIn("Вы выиграли!", outputs)
        self.assertEqual(computer_move.call_count, 2)
        self.assertEqual(len(answers.prompts), 5)

    def test_invalid_play_again_answer_repeats_question(self):
        answers = FakeInput(["1", "2", "3", "maybe", "нет"])
        outputs = []
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[3, 7],
        ):
            tic_tac_toe.play_game(answers, outputs.append)

        errors = [
            message for message in outputs if message.startswith("Ошибка:")
        ]
        self.assertEqual(len(errors), 1)
        play_again_prompts = [
            prompt
            for prompt in answers.prompts
            if "Сыграть ещё?" in prompt
        ]
        self.assertEqual(len(play_again_prompts), 2)
        self.assertIn("Вы выиграли!", outputs)

    def test_q_at_play_again_prompt_exits(self):
        answers = FakeInput(["1", "2", "3", "Q"])
        outputs = []
        empty_board = tic_tac_toe.format_board([EMPTY] * 9)
        with patch(
            "tic_tac_toe.get_computer_move",
            side_effect=[3, 7],
        ):
            tic_tac_toe.play_game(answers, outputs.append)

        self.assertEqual(outputs.count(empty_board), 1)
        self.assertIn("Вы выиграли!", outputs)
        self.assertEqual(len(answers.prompts), 4)


if __name__ == "__main__":
    unittest.main()
