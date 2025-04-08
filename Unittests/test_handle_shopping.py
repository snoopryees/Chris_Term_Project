import io
from unittest import TestCase
from unittest.mock import patch
from inputs import handle_shopping


class TestHandleShopping(TestCase):

    @patch('builtins.input', side_effect=['1', '4'])  # Buy small potion then exit
    def test_buy_small_potion(self, _):
        character = {'Money': 100, 'Inventory': {}}
        expected = {'Money': 90, 'Inventory': {'small_pot': 1}}
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['2', '4'])  # Buy medium potion then exit
    def test_buy_medium_potion(self, _):
        character = {'Money': 100, 'Inventory': {}}
        expected = {'Money': 75, 'Inventory': {'medium_pot': 1}}
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['3', '4'])  # Buy large potion then exit
    def test_buy_large_potion(self, _):
        character = {'Money': 100, 'Inventory': {}}
        expected = {'Money': 50, 'Inventory': {'large_pot': 1}}
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['1', '1', '1', '1', '1', '1', '4'])  # Buy 6 small potions
    def test_buy_until_broke(self, _):
        character = {'Money': 100, 'Inventory': {}}
        expected = {'Money': 40, 'Inventory': {'small_pot': 6}}
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['4'])  # Exit without buying
    def test_exit_without_buying(self, _):
        character = {'Money': 100, 'Inventory': {}}
        expected = {'Money': 100, 'Inventory': {}}
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['1', '4'])  # Try buying with not enough money
    def test_not_enough_money(self, _):
        character = {'Money': 5, 'Inventory': {}}
        expected = {'Money': 5, 'Inventory': {}}
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['5', '4'])  # Invalid input, then exit
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_invalid_input_message(self, mock_output, _):
        character = {'Money': 100, 'Inventory': {}}
        handle_shopping(character)
        actual_output = mock_output.getvalue()
        expected_output = "Invalid choice!"
        self.assertEqual(expected_output in actual_output, True)  # Checks if "Invalid choice!" is in the printed output


    @patch('builtins.input', side_effect=['1', '2', '3', '4'])
    def test_buy_all_items_once(self, _):
        character = {'Money': 100, 'Inventory': {}}
        expected = {
            'Money': 15,
            'Inventory': {
                'small_pot': 1,
                'medium_pot': 1,
                'large_pot': 1
            }
        }
        actual = handle_shopping(character)
        self.assertEqual(expected, actual)
