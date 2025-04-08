from unittest import TestCase

from characters import isalive


class TestIsAlive(TestCase):

    def test_isalive_positive_hp(self):
        character = {"Current HP": 5}
        expected = True
        actual = isalive(character)
        self.assertEqual(expected, actual)

    def test_isalive_zero_hp(self):
        character = {"Current HP": 0}
        expected = False
        actual = isalive(character)
        self.assertEqual(expected, actual)

    def test_isalive_negative_hp(self):
        character = {"Current HP": -1}
        expected = False
        actual = isalive(character)
        self.assertEqual(expected, actual)

    def test_isalive_large_positive_hp(self):
        character = {"Current HP": 100}
        expected = True
        actual = isalive(character)
        self.assertEqual(expected, actual)
