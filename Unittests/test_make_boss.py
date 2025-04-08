import unittest
from characters import make_boss

class TestMakeBoss(unittest.TestCase):
    def test_make_boss_returns_correct_dictionary(self):
        expected_boss = {
            "name": "Bald Man",
            "Current HP": 200,
            "Attack Pwr": 40,
            "Money": 1000,
            "Exp": 1000
        }
        actual_boss = make_boss()
        self.assertEqual(expected_boss, actual_boss)
