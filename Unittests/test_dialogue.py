from unittest import TestCase
from unittest.mock import patch
import io
from inputs import dialogue


class TestDialogue(TestCase):
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_dialogue_first_message(self, mock_output):
        character = {}
        expected_character = {'dialogue_count': 1}
        expected_output = "He says: Hello adventurer welcome to the dungeon! You can start by entering the portal and trying to fight through these challenges.\n"
        
        actual_character = dialogue(character)
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(expected_character, actual_character)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_dialogue_second_message(self, mock_output):
        character = {'dialogue_count': 1}
        expected_character = {'dialogue_count': 2}
        expected_output = "He says: Don't worry about dying, you will wake up back here every time you die and you can upgrade your skills or purchase potions.\n"
        
        actual_character = dialogue(character)
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(expected_character, actual_character)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_dialogue_third_message(self, mock_output):
        character = {'dialogue_count': 2}
        expected_character = {'dialogue_count': 3}
        expected_output = "He says: Good luck adventurer!\n"
        
        actual_character = dialogue(character)
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(expected_character, actual_character)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_dialogue_repeat_message(self, mock_output):
        character = {'dialogue_count': 3}
        expected_character = {'dialogue_count': 4}
        expected_output = "He says: Good luck adventurer!\n"
        
        actual_character = dialogue(character)
        self.assertEqual(expected_output, mock_output.getvalue())
        self.assertEqual(expected_character, actual_character)
