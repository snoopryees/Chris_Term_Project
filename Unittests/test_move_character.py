from unittest import TestCase
from characters import move_character


class TestMoveCharacter(TestCase):

    def test_move_character_north(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        direction = "n"
        expected_character = {"X-coordinate": 0, "Y-coordinate": 1}
        actual_character = move_character(character, direction)
        self.assertEqual(expected_character, actual_character)

    def test_move_character_south(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        direction = "s"
        expected_character = {"X-coordinate": 0, "Y-coordinate": -1}
        actual_character = move_character(character, direction)
        self.assertEqual(expected_character, actual_character)

    def test_move_character_east(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        direction = "e"
        expected_character = {"X-coordinate": 1, "Y-coordinate": 0}
        actual_character = move_character(character, direction)
        self.assertEqual(expected_character, actual_character)

    def test_move_character_west(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        direction = "w"
        expected_character = {"X-coordinate": -1, "Y-coordinate": 0}
        actual_character = move_character(character, direction)
        self.assertEqual(expected_character, actual_character)

    def test_move_character_large_coordinates(self):
        character = {"X-coordinate": 100, "Y-coordinate": 50}
        direction = "e"
        expected_character = {"X-coordinate": 101, "Y-coordinate": 50}
        actual_character = move_character(character, direction)
        self.assertEqual(expected_character, actual_character)
