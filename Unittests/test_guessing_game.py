from unittest import TestCase
from unittest.mock import patch
import io

from game import guessing_game


class TestGuessingGame(TestCase):

    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='paper')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_wins(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You won against the enemy!\n\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(10, character["Current HP"])

    @patch('random.choice', return_value='paper')
    @patch('builtins.input', return_value='rock')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_loses(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You lost against the enemy...\n\nYour current HP is now: 9\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(9, character["Current HP"])

    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='rock')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_tie(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You tied against the enemy!\n\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(10, character["Current HP"])

    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='invalid')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_invalid_input(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You did not enter a valid choice.\n\nYour current HP is now: 9\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(9, character["Current HP"])
