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


    @patch('builtins.input', return_value='north')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_getuserchoice_full_word(self, mock_output, _):
        expected_output = "You did not enter a valid input.\n"
        getuserchoice()
        actual_output = mock_output.getvalue()
        self.assertEqual(expected_output, actual_output)


    @patch('builtins.input', return_value='map')
    def test_getuserchoice_map(self, _):
        expected = 'map'
        actual = getuserchoice()
        self.assertEqual(expected, actual)


    @patch('builtins.input', return_value='help')
    def test_getuserchoice_help(self, _):
        expected = 'help'
        actual = getuserchoice()
        self.assertEqual(expected, actual)


    @patch('builtins.input', return_value='quit')
    def test_getuserchoice_quit(self, _):
        expected = 'quit'
        actual = getuserchoice()
        self.assertEqual(expected, actual)


    @patch('builtins.input', return_value='int')
    def test_getuserchoice_interact(self, _):
        expected = 'int'
        actual = getuserchoice()
        self.assertEqual(expected, actual)


    @patch('builtins.input', return_value='item')
    def test_getuserchoice_item(self, _):
        expected = 'item'
        actual = getuserchoice()
        self.assertEqual(expected, actual)


    @patch('builtins.input', return_value='invalid')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_getuserchoice_invalid(self, mock_output, _):
        getuserchoice()
        expected_output = "You did not enter a valid input.\n"
        self.assertEqual(expected_output, mock_output.getvalue())
