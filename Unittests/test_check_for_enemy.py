from unittest import TestCase
from unittest.mock import patch

from game import check_for_enemy


class TestCheckForEnemy(TestCase):

    @patch('random.randint', return_value=4)
    def test_check_for_enemy_encounter(self, _):
        expected = True
        actual = check_for_enemy()
        self.assertEqual(expected, actual)

    @patch('random.randint', return_value=1)
    def test_check_for_enemy_return_value_1_no_encounter(self, _):
        expected = False
        actual = check_for_enemy()
        self.assertEqual(expected, actual)

    @patch('random.randint', return_value=2)
    def test_check_for_enemy_return_value_2_no_encounter(self, _):
        expected = False
        actual = check_for_enemy()
        self.assertEqual(expected, actual)

    @patch('random.randint', return_value=3)
    def test_check_for_enemy_return_value_3_no_encounter(self, _):
        expected = False
        actual = check_for_enemy()
        self.assertEqual(expected, actual)
