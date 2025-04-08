from unittest import TestCase
from unittest.mock import patch
import io
from combat import handle_boss_battle


class TestHandleBossBattle(TestCase):
    @patch('combat.guessing_game')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_handle_boss_battle_victory(self, mock_output, mock_guessing):
        character = {"Current HP": 100, "Money": 0, "Exp": 0}
        boss = {"Current HP": 200, "Money": 1000, "Exp": 1000}

        def guessing_effect(char, enemy):
            enemy["Current HP"] = 0
            return char

        mock_guessing.side_effect = guessing_effect

        expected = True
        actual = handle_boss_battle(character, lambda: boss)

        self.assertEqual(expected, actual)
        self.assertEqual(1000, character["Money"])
        self.assertEqual(1000, character["Exp"])
        self.assertIn("BOSS BATTLE VICTORY!", mock_output.getvalue())
        self.assertIn("You gained $1000 and 1000 Experience!", mock_output.getvalue())

    @patch('combat.guessing_game')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_handle_boss_battle_defeat(self, mock_output, mock_guessing):
        character = {"Current HP": 100, "Money": 0, "Exp": 0}
        boss = {"Current HP": 200, "Money": 1000, "Exp": 1000}

        def guessing_effect(char, enemy):
            char["Current HP"] = 0
            return char

        mock_guessing.side_effect = guessing_effect

        expected = False
        actual = handle_boss_battle(character, lambda: boss)

        self.assertEqual(expected, actual)
        self.assertEqual(0, character["Money"])
        self.assertEqual(0, character["Exp"])
        self.assertIn("FINAL BOSS BATTLE", mock_output.getvalue())
        self.assertNotIn("BOSS BATTLE VICTORY!", mock_output.getvalue())
