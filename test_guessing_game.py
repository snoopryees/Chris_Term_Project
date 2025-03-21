from unittest import TestCase
from unittest.mock import patch
import io

from game import guessing_game


class TestGuessingGame(TestCase):

    @patch('random.randint', return_value=3)
    @patch('builtins.input', return_value='3')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_correct_guess(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You guessed correctly!\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(10, character["Current HP"])

    @patch('random.randint', return_value=3)
    @patch('builtins.input', return_value='4')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_incorrect_guess(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You did not guess correctly!\n- 1 HP\nYour current HP is now: 9\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(9, character["Current HP"])

    @patch('random.randint', return_value=3)
    @patch('builtins.input', return_value='abc')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_invalid_input(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You did not enter an integer\n\nYou did not guess correctly!\n- 1 HP\nYour current HP is now: 9\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(9, character["Current HP"])

    @patch('random.randint', return_value=3)
    @patch('builtins.input', return_value='6')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_out_of_range_input(self, mock_output, _, __):
        character = {"Current HP": 10}
        expected_output = "You did not guess correctly!\n- 1 HP\nYour current HP is now: 9\n"
        guessing_game(character)
        the_game_printed_this = mock_output.getvalue()
        self.assertEqual(expected_output, the_game_printed_this)
        self.assertEqual(9, character["Current HP"])
