from unittest import TestCase
from unittest.mock import patch
from game import make_board


class Test_make_board(TestCase):

    @patch('random.choice', return_value="Empty Room")
    @patch('random.randint', return_value=0)
    def test_make_board_one_coordinate(self, _, __):
        actual = make_board(1, 1, 1)
        expected_output = {(0, 0): "Shop"}  # Shop will be placed at (0,0)
        self.assertEqual(expected_output, actual)

    @patch('random.choice', return_value="Empty Room")
    @patch('random.randint', return_value=0)
    def test_make_board_multiple_coordinates(self, _, __):
        actual = make_board(2, 2, 1)
        expected_output = {
            (0, 0): "Shop", (0, 1): "Empty Room",
            (1, 0): "Empty Room", (1, 1): "Empty Room"
        }
        self.assertEqual(expected_output, actual)

    @patch('random.choice', side_effect=["Empty Room", "Dusty Room", "Dark Room", "Cobweb Room"])
    @patch('random.randint', return_value=0)
    def test_make_board_floor_one(self, _, __):
        actual = make_board(2, 2, 1)
        expected_output = {
            (0, 0): "Shop", (0, 1): "Dusty Room",
            (1, 0): "Dark Room", (1, 1): "Cobweb Room"
        }
        self.assertEqual(expected_output, actual)

    @patch('random.choice', side_effect=["Grassland Room", "Forest Room", "Jungle Room", "Nest Room"])
    @patch('random.randint', return_value=0)
    def test_make_board_floor_two(self, _, __):
        actual = make_board(2, 2, 2)
        expected_output = {
            (0, 0): "Shop", (0, 1): "Forest Room",
            (1, 0): "Jungle Room", (1, 1): "Nest Room"
        }
        self.assertEqual(expected_output, actual)

    @patch('random.choice', side_effect=["Dojo Room", "Garden Room", "Temple Room", "Shrine Room"])
    @patch('random.randint', return_value=0)
    def test_make_board_floor_three(self, _, __):
        actual = make_board(2, 2, 3)
        expected_output = {
            (0, 0): "Shop", (0, 1): "Garden Room",
            (1, 0): "Temple Room", (1, 1): "Shrine Room"
        }
        self.assertEqual(expected_output, actual)
