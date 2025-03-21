from unittest import TestCase
from game import validatemove


class TestValidateMove(TestCase):
    def test_validatemove_all_directions(self):
        board = {
            (0, 0): "Empty Room", (0, 1): "Grassland Room",
            (1, 0): "Sleepy Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        self.assertEqual(True, validatemove(board, character, "n"))
        self.assertEqual(False, validatemove(board, character, "s"))
        self.assertEqual(True, validatemove(board, character, "e"))
        self.assertEqual(False, validatemove(board, character, "w"))

    def test_validatemove_board_edges(self):
        board = {(0, 0): "Empty Room", (0, 1): "Grassland Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        self.assertEqual(True, validatemove(board, character, "n"))
        self.assertEqual(False, validatemove(board, character, "s"))
        self.assertEqual(False, validatemove(board, character, "e"))
        self.assertEqual(False, validatemove(board, character, "w"))

    def test_validatemove_negative_coordinates(self):
        board = {
            (0, 0): "Empty Room", (0, 1): "Grassland Room",
            (1, 0): "Sleepy Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        self.assertEqual(False, validatemove(board, character, "w"))
        self.assertEqual(False, validatemove(board, character, "s"))

    def test_validatemove_large_board(self):
        board = {
            (4, 4): "Empty Room", (4, 5): "Grassland Room",
            (5, 4): "Sleepy Room", (4, 3): "Empty Room",
            (3, 4): "Grassland Room"
        }
        character = {"X-coordinate": 4, "Y-coordinate": 4}
        self.assertEqual(True, validatemove(board, character, "n"))
        self.assertEqual(True, validatemove(board, character, "s"))
        self.assertEqual(True, validatemove(board, character, "e"))
        self.assertEqual(True, validatemove(board, character, "w"))

    def test_validatemove_negative_coordinates_rejection(self):
        board = {
            (0, 0): "Empty Room", (0, 1): "Grassland Room",
            (1, 0): "Sleepy Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        self.assertEqual(False, validatemove(board, character, "w"))
        self.assertEqual(False, validatemove(board, character, "s"))
