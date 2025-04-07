from unittest import TestCase

from game import check_achieved_goal


class TestCheckAchievedGoal(TestCase):

    def test_goal_achieved(self):
        board = {(0, 0): "Grassland Room", (0, 1): "Sleepy Room", (1, 0): "Empty Room", (1, 1): "Grassland Room"}
        character = {"X-coordinate": 1, "Y-coordinate": 1}
        expected = True
        actual = check_achieved_goal(board, character)
        self.assertEqual(expected, actual)

    def test_goal_not_achieved(self):
        board = {(0, 0): "Grassland Room", (0, 1): "Sleepy Room", (1, 0): "Empty Room", (1, 1): "Grassland Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        expected = False
        actual = check_achieved_goal(board, character)
        self.assertEqual(expected, actual)

    def test_goal_achieved_larger_board(self):
        board = {(0, 0): "A", (0, 1): "B", (1, 0): "C", (1, 1): "D", (2, 0): "E", (2, 1): "F"}
        character = {"X-coordinate": 2, "Y-coordinate": 1}
        expected = True
        actual = check_achieved_goal(board, character)
        self.assertEqual(expected, actual)

    def test_goal_not_achieved_larger_board(self):
        board = {(0, 0): "A", (0, 1): "B", (1, 0): "C", (1, 1): "D", (2, 0): "E", (2, 1): "F"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        expected = False
        actual = check_achieved_goal(board, character)
        self.assertEqual(expected, actual)

    def test_goal_achieved_single_room(self):
        board = {(0, 0): "Grassland Room"}
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        expected = True
        actual = check_achieved_goal(board, character)
        self.assertEqual(expected, actual)
