import io
from unittest import TestCase
from unittest.mock import patch
from inputs import handle_upgrades


class TestHandleUpgrades(TestCase):

    @patch('builtins.input', side_effect=['1', '3'])
    def test_increase_max_hp_successfully(self, _):
        character = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 100}
        expected = {'Max-HP': 120, 'Current HP': 120, 'Attack Pwr': 10, 'Exp': 50}
        actual = handle_upgrades(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['2', '3'])
    def test_increase_attack_power_successfully(self, _):
        character = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 100}
        expected = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 15, 'Exp': 25}
        actual = handle_upgrades(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['1', '3'])
    def test_not_enough_exp_for_max_hp(self, _):
        character = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 40}
        expected = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 40}
        actual = handle_upgrades(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['2', '3'])
    def test_not_enough_exp_for_attack(self, _):
        character = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 50}
        expected = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 50}
        actual = handle_upgrades(character)
        self.assertEqual(expected, actual)

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_invalid_input_prints_message(self, mock_output, _):
        character = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 100}
        handle_upgrades(character)

        actual_output = mock_output.getvalue()
        expected_output = "\nInvalid choice!"

        self.assertEqual(expected_output in actual_output, True)  # Check if the message is part of the printed output

    @patch('builtins.input', side_effect=['3'])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_exit_immediately(self, mock_output, _):
        character = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 100}
        expected = {'Max-HP': 100, 'Current HP': 100, 'Attack Pwr': 10, 'Exp': 100}
        actual = handle_upgrades(character)
        self.assertEqual(expected, actual)

        expected_output = "Come back when you have more experience!"
        actual_output = mock_output.getvalue()
        self.assertEqual(expected_output in actual_output, True) # Checks if comeback message in large print string
