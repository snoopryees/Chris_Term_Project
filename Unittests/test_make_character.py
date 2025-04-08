from unittest import TestCase
from characters import make_character


class TestMakeCharacter(TestCase):
    def test_make_board_one_coordinate(self):
        actual = make_character()
        expected_output = {
                            "X-coordinate": 0,
                            "Y-coordinate": 0,
                            "Current HP": 100,
                            "Max-HP": 100,
                            "Attack Pwr": 10,
                            "Current Section": "Portal",
                            "Money": 0,
                            "Exp": 0,
                            "Inventory": {},
                            "Floors Completed": 0,
                            "Enemies Defeated": 0
                          }
        self.assertEqual(expected_output, actual)
