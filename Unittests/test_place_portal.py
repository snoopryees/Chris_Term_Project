from unittest import TestCase
from game import place_portal


class TestPlacePortal(TestCase):
    def test_place_portal_3x3(self):
        board = {
            (0, 0): 'Empty Room', (0, 1): 'Empty Room', (0, 2): 'Shop',
            (1, 0): 'Empty Room', (1, 1): 'Empty Room', (1, 2): 'Empty Room',
            (2, 0): 'Empty Room', (2, 1): 'Empty Room', (2, 2): 'Empty Room'
        }
        expected = {
            (0, 0): 'Empty Room', (0, 1): 'Empty Room', (0, 2): 'Shop',
            (1, 0): 'Empty Room', (1, 1): 'Portal Room', (1, 2): 'Empty Room',
            (2, 0): 'Empty Room', (2, 1): 'Empty Room', (2, 2): 'Empty Room'
        }
        actual = place_portal(board, 3, 3)
        self.assertEqual(expected, actual)


    def test_place_portal_5x5(self):
        board = {
            (0, 0): 'Empty Room', (0, 1): 'Empty Room', (0, 2): 'Shop', (0, 3): 'Empty Room', (0, 4): 'Empty Room',
            (1, 0): 'Empty Room', (1, 1): 'Empty Room', (1, 2): 'Empty Room', (1, 3): 'Empty Room', (1, 4): 'Empty Room',
            (2, 0): 'Empty Room', (2, 1): 'Empty Room', (2, 2): 'Empty Room', (2, 3): 'Empty Room', (2, 4): 'Empty Room',
            (3, 0): 'Empty Room', (3, 1): 'Empty Room', (3, 2): 'Empty Room', (3, 3): 'Empty Room', (3, 4): 'Empty Room',
            (4, 0): 'Empty Room', (4, 1): 'Empty Room', (4, 2): 'Empty Room', (4, 3): 'Empty Room', (4, 4): 'Empty Room'
        }
        expected = {
            (0, 0): 'Empty Room', (0, 1): 'Empty Room', (0, 2): 'Shop', (0, 3): 'Empty Room', (0, 4): 'Empty Room',
            (1, 0): 'Empty Room', (1, 1): 'Empty Room', (1, 2): 'Empty Room', (1, 3): 'Empty Room', (1, 4): 'Empty Room',
            (2, 0): 'Empty Room', (2, 1): 'Empty Room', (2, 2): 'Portal Room', (2, 3): 'Empty Room', (2, 4): 'Empty Room',
            (3, 0): 'Empty Room', (3, 1): 'Empty Room', (3, 2): 'Empty Room', (3, 3): 'Empty Room', (3, 4): 'Empty Room',
            (4, 0): 'Empty Room', (4, 1): 'Empty Room', (4, 2): 'Empty Room', (4, 3): 'Empty Room', (4, 4): 'Empty Room'
        }
        actual = place_portal(board, 5, 5)
        self.assertEqual(expected, actual)


    def test_place_portal_2x2(self):
        board = {
            (0, 0): 'Empty Room', (0, 1): 'Shop',
            (1, 0): 'Empty Room', (1, 1): 'Empty Room'
        }
        expected = {
            (0, 0): 'Empty Room', (0, 1): 'Shop',
            (1, 0): 'Empty Room', (1, 1): 'Portal Room'
        }
        actual = place_portal(board, 2, 2)
        self.assertEqual(expected, actual)
