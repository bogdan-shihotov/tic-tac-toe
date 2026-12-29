import unittest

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


if __name__ == "__main__":
    unittest.main()
