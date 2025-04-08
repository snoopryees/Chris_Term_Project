import io
from unittest import TestCase
from unittest.mock import patch

from game import describe_current_location


class TestDescribeCurrentLocation(TestCase):

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_empty_room(self, mock_output):
        board = {(0, 0): "Empty Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Empty Room' and your coordinates are (0, and 0)\n", mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_forest_room(self, mock_output):
        board = {(0, 0): "Forest Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Forest Room' and your coordinates are (0, and 0)\n", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_dojo_room(self, mock_output):
        board = {(0, 0): "Dojo Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Dojo Room' and your coordinates are (0, and 0)\n", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_shop(self, mock_output):
        board = {(0, 0): "Shop"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Shop' and your coordinates are (0, and 0)\n", mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_portal_room(self, mock_output):
        board = {(0, 0): "Portal Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Portal Room' and your coordinates are (0, and 0)\n", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_different_coordinates(self, mock_output):
        board = {(1, 1): "Empty Room"}
        character = {"X-coordinate": 1, "Y-coordinate": 1}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Empty Room' and your coordinates are (1, and 1)\n", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_multiple_rooms(self, mock_output):
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Forest Room",
            (1, 0): "Dojo Room",
            (1, 1): "Shop"
        }
        character = {"X-coordinate": 1, "Y-coordinate": 1}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Shop' and your coordinates are (1, and 1)\n", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_zero_coordinates(self, mock_output):
        board = {(0, 0): "Empty Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Empty Room' and your coordinates are (0, and 0)\n", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_describe_current_location_large_coordinates(self, mock_output):
        board = {(5, 5): "Empty Room"}
        character = {"X-coordinate": 5, "Y-coordinate": 5}
        describe_current_location(board, character)
        self.assertEqual("You are in 'Empty Room' and your coordinates are (5, and 5)\n", mock_output.getvalue())
