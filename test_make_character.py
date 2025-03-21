from unittest import TestCase
from game import make_character


class TestMakeCharacter(TestCase):
    def test_make_board_one_coordinate(self):
        actual = make_character()
        expected_output = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        self.assertEqual(expected_output, actual)
