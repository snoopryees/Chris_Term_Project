import io
from unittest import TestCase
from unittest.mock import patch

from game import describe_current_location


class TestDescribeCurrentLocation(TestCase):
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location(self, mock_output):
        board = {
            (0, 0): "Grassland Room",
            (0, 1): "Sleepy Room",
            (1, 0): "Empty Room",
            (1, 1): "Grassland Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 0}

        describe_current_location(board, character)
        the_game_printed_this = mock_output.getvalue()
        expected_output = "You are in 'Grassland Room' and your coordinates are (0, and 0)\n"
        self.assertEqual(expected_output, the_game_printed_this)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_sleepy_room(self, mock_output):
        board = {
            (0, 0): "Grassland Room",
            (0, 1): "Sleepy Room",
            (1, 0): "Empty Room",
            (1, 1): "Grassland Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 1}

        describe_current_location(board, character)
        the_game_printed_this = mock_output.getvalue()
        expected_output = "You are in 'Sleepy Room' and your coordinates are (0, and 1)\n"
        self.assertEqual(expected_output, the_game_printed_this)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_empty_room(self, mock_output):
        board = {
            (0, 0): "Grassland Room",
            (0, 1): "Sleepy Room",
            (1, 0): "Empty Room",
            (1, 1): "Grassland Room"
        }
        character = {"X-coordinate": 1, "Y-coordinate": 0}

        describe_current_location(board, character)
        the_game_printed_this = mock_output.getvalue()
        expected_output = "You are in 'Empty Room' and your coordinates are (1, and 0)\n"
        self.assertEqual(expected_output, the_game_printed_this)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_last_room(self, mock_output):
        board = {
            (0, 0): "Grassland Room",
            (0, 1): "Sleepy Room",
            (1, 0): "Empty Room",
            (1, 1): "Grassland Room"
        }
        character = {"X-coordinate": 1, "Y-coordinate": 1}

        describe_current_location(board, character)
        the_game_printed_this = mock_output.getvalue()
        expected_output = "You are in 'Grassland Room' and your coordinates are (1, and 1)\n"
        self.assertEqual(expected_output, the_game_printed_this)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_larger_board(self, mock_output):
        board = {
            (0, 0): "Grassland Room", (0, 1): "Sleepy Room", (0, 2): "Empty Room",
            (1, 0): "Empty Room", (1, 1): "Grassland Room", (1, 2): "Sleepy Room",
            (2, 0): "Sleepy Room", (2, 1): "Empty Room", (2, 2): "Grassland Room"
        }
        character = {"X-coordinate": 2, "Y-coordinate": 2}

        describe_current_location(board, character)
        the_game_printed_this = mock_output.getvalue()
        expected_output = "You are in 'Grassland Room' and your coordinates are (2, and 2)\n"
        self.assertEqual(expected_output, the_game_printed_this)
