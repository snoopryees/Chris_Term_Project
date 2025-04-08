from unittest import TestCase
from unittest.mock import patch
import io
from combat import handle_boss_battle


class TestHandleBossBattle(TestCase):
    @patch('character.make_boss')
    @patch('combat.guessing_game')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_handle_boss_battle_victory(self, mock_output, mock_guessing, mock_make_boss):
        """
        Test boss battle where player wins.
        """
        character = {"Current HP": 100, "Money": 0, "Exp": 0}
        boss = {"Current HP": 200, "Money": 1000, "Exp": 1000}
        mock_make_boss.return_value = boss

        def guessing_effect(char, enemy):
            enemy["Current HP"] = 0
            return char

        mock_guessing.side_effect = guessing_effect
        expected = True
        expected_output = (
            "\n"
            "╔════════════════════════════════════════╗\n"
            "║           FINAL BOSS BATTLE            ║\n"
            "║                                        ║\n"
            "╚════════════════════════════════════════╝\n"
            "\n"
            "The bald man appears before you!\n"
            "\n"
            "Prepare for battle!\n"
            "\n"
            "╔════════════════════════════════════════╗\n"
            "║         BOSS BATTLE VICTORY!           ║\n"
            "║                You Win!                ║\n"
            "╚════════════════════════════════════════╝\n"
            "\n"
            "\n"
            "You gained $1000 and 1000 Experience!\n"
        )
        actual = handle_boss_battle(character, mock_make_boss)
        self.assertEqual(expected, actual)
        self.assertEqual(expected_output, mock_output.getvalue())

    @patch('character.make_boss')
    @patch('combat.guessing_game')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_handle_boss_battle_defeat(self, mock_output, mock_guessing, mock_make_boss):
        """
        Test boss battle where player loses.
        """
        character = {"Current HP": 100, "Money": 0, "Exp": 0}
        boss = {"Current HP": 200, "Money": 1000, "Exp": 1000}
        mock_make_boss.return_value = boss

        def guessing_effect(char, enemy):
            char["Current HP"] = 0
            return char

        mock_guessing.side_effect = guessing_effect
        expected = False
        expected_output = (
            "\n"
            "╔════════════════════════════════════════╗\n"
            "║           FINAL BOSS BATTLE            ║\n"
            "║                                        ║\n"
            "╚════════════════════════════════════════╝\n"
            "\n"
            "The bald man appears before you!\n"
            "\n"
            "Prepare for battle!\n"
        )
        actual = handle_boss_battle(character, mock_make_boss)
        self.assertEqual(expected, actual)
        self.assertEqual(expected_output, mock_output.getvalue())