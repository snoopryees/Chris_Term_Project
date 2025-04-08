import io
from unittest import TestCase
from unittest.mock import patch
from inputs import handle_inventory


class TestHandleInventory(TestCase):

    @patch('builtins.input', return_value='1')
    def test_use_small_potion(self, _):
        character = {
            "Inventory": {"small_pot": 1},
            "Current HP": 50,
            "Max-HP": 100
        }
        expected = {
            "Inventory": {},
            "Current HP": 70,
            "Max-HP": 100
        }
        actual = handle_inventory(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='2')
    def test_medium_potion_not_in_inventory(self, _):
        character = {
            "Inventory": {"small_pot": 1},
            "Current HP": 30,
            "Max-HP": 100
        }
        expected = {
            "Inventory": {"small_pot": 1},
            "Current HP": 30,
            "Max-HP": 100
        }
        actual = handle_inventory(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='3')
    def test_large_potion_cannot_overheal(self, _):
        character = {
            "Inventory": {"large_pot": 1},
            "Current HP": 90,
            "Max-HP": 100
        }
        expected = {
            "Inventory": {},
            "Current HP": 100,
            "Max-HP": 100
        }
        actual = handle_inventory(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='4')
    def test_choose_back_does_not_change_state(self, _):
        character = {
            "Inventory": {"medium_pot": 2},
            "Current HP": 60,
            "Max-HP": 100
        }
        expected = {
            "Inventory": {"medium_pot": 2},
            "Current HP": 60,
            "Max-HP": 100
        }
        actual = handle_inventory(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', return_value='5')
    def test_invalid_input_does_nothing(self, _):
        character = {
            "Inventory": {"medium_pot": 1},
            "Current HP": 40,
            "Max-HP": 100
        }
        expected = {
            "Inventory": {"medium_pot": 1},
            "Current HP": 40,
            "Max-HP": 100
        }
        actual = handle_inventory(character)
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_empty_inventory_prints_message(self, mock_output):
        character = {
            "Inventory": {},
            "Current HP": 50,
            "Max-HP": 100
        }
        handle_inventory(character)
        expected_output = "\nCurrent inventory:\nYour inventory is empty\n"
        actual_output = mock_output.getvalue()
        self.assertEqual(expected_output, actual_output)
