from unittest import TestCase
from unittest.mock import patch
import io

from combat import guessing_game


class TestGuessingGame(TestCase):

    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='paper')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_wins_paper_beats_rock(self, mock_output, _, __):
        character = {
            "Current HP": 100,
            "Attack Pwr": 10
        }
        enemy = {
            "Current HP": 20,
            "Attack Pwr": 5
        }
        expected_output = "You won against the enemy!\n\nYour enemies HP is now: 10\n"

        guessing_game(character, enemy)
        
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(100, character["Current HP"])
        self.assertEqual(10, enemy["Current HP"])

    @patch('random.choice', return_value='paper')
    @patch('builtins.input', return_value='rock')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_loses_rock_to_paper(self, mock_output, _, __):
        character = {
            "Current HP": 100,
            "Attack Pwr": 10
        }
        enemy = {
            "Current HP": 20,
            "Attack Pwr": 5
        }
        expected_output = "You lost against the enemy...\n\nYour current HP is now: 95\n"

        guessing_game(character, enemy)
        
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(95, character["Current HP"])
        self.assertEqual(20, enemy["Current HP"])

    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='rock')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_ties_rock_to_rock(self, mock_output, _, __):
        character = {
            "Current HP": 100,
            "Attack Pwr": 10
        }
        enemy = {
            "Current HP": 20,
            "Attack Pwr": 5
        }
        expected_output = "You tied against the enemy!\n\n"

        guessing_game(character, enemy)
        
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(100, character["Current HP"])
        self.assertEqual(20, enemy["Current HP"])

    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='invalid')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_enters_invalid_input(self, mock_output, _, __):
        character = {
            "Current HP": 100,
            "Attack Pwr": 10
        }
        enemy = {
            "Current HP": 20,
            "Attack Pwr": 5
        }
        expected_output = "You did not enter a valid choice.\n\nYour current HP is now: 50\n"

        guessing_game(character, enemy)
        
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(50, character["Current HP"])
        self.assertEqual(20, enemy["Current HP"])

    @patch('random.choice', return_value='scissors')
    @patch('builtins.input', return_value='s')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_player_ties_using_single_letter_s(self, mock_output, _, __):
        character = {
            "Current HP": 100,
            "Attack Pwr": 10
        }
        enemy = {
            "Current HP": 20,
            "Attack Pwr": 5
        }
        expected_output = "You tied against the enemy!\n\n"

        guessing_game(character, enemy)
        
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(100, character["Current HP"])
        self.assertEqual(20, enemy["Current HP"])
