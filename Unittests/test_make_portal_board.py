import unittest
from game import make_portal_board

class TestMakePortalBoard(unittest.TestCase):
    def test_make_portal_board(self):

        expected_board = {
            (0, 0): 'Empty Room', (0, 1): 'Old Man Room', (0, 2): 'Shop', (0, 3): 'Empty Room', (0, 4): 'Empty Room',
            (1, 0): 'Empty Room', (1, 1): 'Empty Room', (1, 2): 'Empty Room', (1, 3): 'Empty Room', (1, 4): 'Empty Room',
            (2, 0): 'Empty Room', (2, 1): 'Empty Room', (2, 2): 'Portal Room', (2, 3): 'Empty Room', (2, 4): 'Empty Room',
            (3, 0): 'Empty Room', (3, 1): 'Empty Room', (3, 2): 'Empty Room', (3, 3): 'Empty Room', (3, 4): 'Empty Room',
            (4, 0): 'Empty Room', (4, 1): 'Empty Room', (4, 2): 'Upgrade Room', (4, 3): 'Empty Room', (4, 4): 'Empty Room'
        }

        actual_board = make_portal_board()
        self.assertEqual(actual_board, expected_board)
