import io
from unittest import TestCase
from unittest.mock import patch
from game import getuserchoice


class TestGetUserChoice(TestCase):
    @patch('builtins.input', return_value='n')
    def test_getuserchoice_north(self, _):
        expected = 'n'
        actual = getuserchoice()
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='s')
    def test_getuserchoice_south(self, _):
        expected = 's'
        actual = getuserchoice()
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='e')
    def test_getuserchoice_east(self, _):
        expected = 'e'
        actual = getuserchoice()
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='w')
    def test_getuserchoice_west(self, _):
        expected = 'w'
        actual = getuserchoice()
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='N')
    def test_getuserchoice_uppercase(self, _):
        expected = 'n'
        actual = getuserchoice()
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='  E  ')
    def test_getuserchoice_with_spaces(self, _):
        expected = 'e'
        actual = getuserchoice()
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='x')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_getuserchoice_invalid_direction(self, mock_output, _):
        expected_output = "You did not enter a valid direction.\n"
        getuserchoice()
        actual_output = mock_output.getvalue()
        self.assertEqual(expected_output, actual_output)

    @patch('builtins.input', return_value='north')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_getuserchoice_full_word(self, mock_output, _):
        expected_output = "You did not enter a valid direction.\n"
        getuserchoice()
        actual_output = mock_output.getvalue()
        self.assertEqual(expected_output, actual_output)
