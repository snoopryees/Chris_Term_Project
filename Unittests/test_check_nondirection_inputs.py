from unittest import TestCase
from unittest.mock import patch
import io
from inputs import check_nondirection_inputs


class TestCheckNonDirectionInputs(TestCase):
    @patch('inputs.draw_map')
    def test_map_command(self, mock_draw_map):
        character = {
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }
        expected = True
        actual = check_nondirection_inputs("map", character, board)
        self.assertEqual(expected, actual)
        mock_draw_map.assert_called_once()


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_help_command_portal(self, mock_output):
        character = {
            "Current Section": "Portal"
        }
        board = {(0, 0): "Empty Room"}

        expected = True
        actual = check_nondirection_inputs("help", character, board)

        self.assertEqual(expected, actual)
        self.assertIn("Movement", mock_output.getvalue())
        self.assertIn("You can input North (N), South (S), East (E), West (W)", mock_output.getvalue())
        self.assertIn("Input 'map' to view the map", mock_output.getvalue())
        self.assertIn("Input 'quit' to save and exit", mock_output.getvalue())
        self.assertIn("Input 'help' to view this message again", mock_output.getvalue())
        self.assertIn("Input 'int' to interact with the shop/upgrades/npcs", mock_output.getvalue())
        self.assertIn("Input 'item' to view and use items", mock_output.getvalue())


    @patch('sys.stdout', new_callable=io.StringIO)
    def test_help_command_main_game(self, mock_output):
        character = {
            "Current Section": "Main Game"
        }
        board = {(0, 0): "Empty Room"}

        expected = True
        actual = check_nondirection_inputs("help", character, board)

        self.assertEqual(expected, actual)
        self.assertIn("Movement", mock_output.getvalue())
        self.assertIn("You can input North (N), South (S), East (E), West (W)", mock_output.getvalue())
        self.assertIn("Input 'map' to view the map", mock_output.getvalue())
        self.assertIn("Input 'quit' to save and exit", mock_output.getvalue())
        self.assertIn("Input 'help' to view this message again", mock_output.getvalue())
        self.assertIn("Input 'int' to interact with the shop/portal", mock_output.getvalue())
        self.assertIn("Input 'item' to view and use items", mock_output.getvalue())


    @patch('inputs.save_character')
    @patch('sys.exit')
    def test_quit_command(self, mock_exit, mock_save):
        character = {
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }
        check_nondirection_inputs("quit", character, board)
        mock_save.assert_called_once_with(character)
        mock_exit.assert_called_once()


    @patch('inputs.handle_inventory')
    def test_item_command(self, mock_inventory):
        """
        Test the 'item' command calls handle_inventory.
        """
        character = {
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }
        expected = True
        actual = check_nondirection_inputs("item", character, board)
        self.assertEqual(expected, actual)
        mock_inventory.assert_called_once_with(character)


    @patch('inputs.dialogue')
    def test_interact_old_man(self, mock_dialogue):
        character = {
            "X-coordinate": 1,
            "Y-coordinate": 1,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }
        actual = check_nondirection_inputs("int", character, board)
        expected = True
        self.assertEqual(expected, actual)
        mock_dialogue.assert_called_once_with(character)


    def test_interact_portal_to_main_game(self):
        character = {
            "X-coordinate": 1,
            "Y-coordinate": 0,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }
        actual = check_nondirection_inputs("int", character, board)
        expected = True
        actual_character_section = character["Current Section"]
        expected_character_section = "Main Game"
        self.assertEqual(expected, actual)
        self.assertEqual(actual_character_section, expected_character_section)

    @patch('inputs.handle_boss_battle')
    @patch('inputs.make_boss')
    def test_interact_portal_to_boss(self, _, mock_boss_battle):
        character = {
            "X-coordinate": 1,
            "Y-coordinate": 0,
            "Current Section": "Main Game",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 3,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }
        mock_boss_battle.return_value = True

        expected = "GAME_COMPLETE"
        actual = check_nondirection_inputs("int", character, board)
        self.assertEqual(expected, actual)
        mock_boss_battle.assert_called_once()

    def test_interact_portal_next_floor(self):
        character = {
            "X-coordinate": 1,
            "Y-coordinate": 0,
            "Current Section": "Main Game",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 1,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }

        expected = "NEXT_FLOOR"
        actual = check_nondirection_inputs("int", character, board)
        self.assertEqual(expected, actual)

        expected_enemies_defeated = 0
        actual_enemies_defeated = character["Enemies Defeated"]
        self.assertEqual(expected_enemies_defeated, actual_enemies_defeated)

    @patch('inputs.handle_shopping')
    def test_interact_shop(self, mock_shopping):
        character = {
            "X-coordinate": 0,
            "Y-coordinate": 1,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }

        expected = True
        actual = check_nondirection_inputs("int", character, board)
        self.assertEqual(expected, actual)

        mock_shopping.assert_called_once_with(character)

    @patch('inputs.handle_upgrades')
    def test_interact_upgrade_room(self, mock_upgrades):
        character = {
            "X-coordinate": 2,
            "Y-coordinate": 2,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }

        expected = True
        actual = check_nondirection_inputs("int", character, board)
        self.assertEqual(expected, actual)

        mock_upgrades.assert_called_once_with(character)

    def test_interact_empty_room(self):
        character = {
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }

        expected = True
        actual = check_nondirection_inputs("int", character, board)
        self.assertEqual(expected, actual)


    def test_invalid_command(self):
        character = {
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Current Section": "Portal",
            "Current HP": 100,
            "Max-HP": 100,
            "Floors Completed": 0,
            "Enemies Defeated": 0,
            "Inventory": {}
        }
        board = {
            (0, 0): "Empty Room",
            (0, 1): "Shop",
            (1, 0): "Portal Room",
            (1, 1): "Old Man Room",
            (2, 2): "Upgrade Room"
        }

        expected = False
        actual = check_nondirection_inputs("invalid", character, board)
        self.assertEqual(expected, actual)