from unittest import TestCase
from unittest.mock import patch
from game import make_board


class TestMakeBoard(TestCase):
    @patch('random.choice', return_value="Grassland Room")
    def test_make_board_one_coordinate(self, _):
        actual = make_board(1, 1)
        expected_output = {(0, 0): "Grassland Room"}
        self.assertEqual(expected_output, actual)

    @patch('random.choice', return_value="Empty Room")
    def test_make_board_multiple_coordinates(self, _):
        actual = make_board(2, 2)
        expected_output = {
            (0, 0): "Empty Room", (0, 1): "Empty Room",
            (1, 0): "Empty Room", (1, 1): "Empty Room"
        }
        self.assertEqual(expected_output, actual)

    @patch('random.choice', return_value="Sleepy Room")
    def test_make_board_rectangular_shape(self, _):
        actual = make_board(3, 2)
        expected_output = {
            (0, 0): "Sleepy Room", (0, 1): "Sleepy Room",
            (1, 0): "Sleepy Room", (1, 1): "Sleepy Room",
            (2, 0): "Sleepy Room", (2, 1): "Sleepy Room"
        }
        self.assertEqual(expected_output, actual)

    @patch('random.choice', side_effect=["Empty Room", "Grassland Room", "Sleepy Room", "Empty Room"])
    def test_make_board_different_rooms(self, _):
        actual = make_board(2, 2)
        expected_output = {
            (0, 0): "Empty Room", (0, 1): "Grassland Room",
            (1, 0): "Sleepy Room", (1, 1): "Empty Room"
        }
        self.assertEqual(expected_output, actual)

    def test_make_board_empty_case(self):
        actual = make_board(0, 0)
        expected_output = {}
        self.assertEqual(expected_output, actual)

    def test_make_board_large_dimensions(self):
        actual = make_board(10, 10)
        self.assertEqual(100, len(actual))
        self.assertEqual((9, 9), list(actual.keys())[-1])

    def test_make_board_valid_room_types(self):
        valid_rooms = {"Empty Room", "Sleepy Room", "Grassland Room"}
        board = make_board(5, 5)
        for room_type in board.values():
            self.assertIn(room_type, valid_rooms)
