from unittest import TestCase
from unittest.mock import patch
import io
from inputs import draw_map


class TestDrawMap(TestCase):
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_draw_map_2x2(self, mock_output):
        board = {
            (0, 0): "Empty Room", (0, 1): "Shop",
            (1, 0): "Dark Room", (1, 1): "Portal Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        expected_output = (
            "+---+---+\n"
            "| S | O |\n"
            "+---+---+\n"
            "|* *| # |\n"
            "+---+---+\n"
        )
        draw_map(board, character, 2, 2)
        self.assertEqual(expected_output, mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_draw_map_special_rooms(self, mock_output):
        board = {
            (0, 0): "Shop", (0, 1): "Portal Room",
            (1, 0): "Upgrade Room", (1, 1): "Old Man Room"
        }
        character = {"X-coordinate": 1, "Y-coordinate": 1}
        expected_output = (
            "+---+---+\n"
            "| O |*M*|\n"
            "+---+---+\n"
            "| S | U |\n"
            "+---+---+\n"
        )
        draw_map(board, character, 2, 2)
        self.assertEqual(expected_output, mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_draw_map_floor_one_rooms(self, mock_output):
        board = {
            (0, 0): "Empty Room", (0, 1): "Dusty Room",
            (1, 0): "Dark Room", (1, 1): "Cobweb Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 1}
        expected_output = (
            "+---+---+\n"
            "|*d*| w |\n"
            "+---+---+\n"
            "|   | # |\n"
            "+---+---+\n"
        )
        draw_map(board, character, 2, 2)
        self.assertEqual(expected_output, mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_draw_map_floor_two_rooms(self, mock_output):
        board = {
            (0, 0): "Grassland Room", (0, 1): "Forest Room",
            (1, 0): "Jungle Room", (1, 1): "Nest Room"
        }
        character = {"X-coordinate": 1, "Y-coordinate": 0}
        expected_output = (
            "+---+---+\n"
            "| f | n |\n"
            "+---+---+\n"
            "| ^ |*j*|\n"
            "+---+---+\n"
        )
        draw_map(board, character, 2, 2)
        self.assertEqual(expected_output, mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_draw_map_floor_three_rooms(self, mock_output):
        board = {
            (0, 0): "Dojo Room", (0, 1): "Garden Room",
            (1, 0): "Temple Room", (1, 1): "Shrine Room"
        }
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        expected_output = (
            "+---+---+\n"
            "| g | s |\n"
            "+---+---+\n"
            "|*d*| t |\n"
            "+---+---+\n"
        )
        draw_map(board, character, 2, 2)
        self.assertEqual(expected_output, mock_output.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_draw_lobby_map(self, mock_output):
        board = {
            (0, 0): "Empty Room", (0, 1): "Old Man Room", (0, 2): "Shop", (0, 3): "Empty Room", (0, 4): "Empty Room",
            (1, 0): "Empty Room", (1, 1): "Empty Room", (1, 2): "Empty Room", (1, 3): "Empty Room", (1, 4): "Empty Room",
            (2, 0): "Empty Room", (2, 1): "Empty Room", (2, 2): "Portal Room", (2, 3): "Empty Room", (2, 4): "Empty Room",
            (3, 0): "Empty Room", (3, 1): "Empty Room", (3, 2): "Empty Room", (3, 3): "Empty Room", (3, 4): "Empty Room",
            (4, 0): "Empty Room", (4, 1): "Empty Room", (4, 2): "Upgrade Room", (4, 3): "Empty Room", (4, 4): "Empty Room"
        }
        character = {"X-coordinate": 2, "Y-coordinate": 2}
        expected_output = (
            "+---+---+---+---+---+\n"
            "|   |   |   |   |   |\n"
            "+---+---+---+---+---+\n"
            "|   |   |   |   |   |\n"
            "+---+---+---+---+---+\n"
            "| S |   |*O*|   | U |\n"
            "+---+---+---+---+---+\n"
            "| M |   |   |   |   |\n"
            "+---+---+---+---+---+\n"
            "|   |   |   |   |   |\n"
            "+---+---+---+---+---+\n"
        )
        draw_map(board, character, 5, 5)
        self.assertEqual(expected_output, mock_output.getvalue())
