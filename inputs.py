import sys
from character import save_character, make_boss
from game import draw_map, dialogue, handle_inventory, handle_shopping, handle_upgrades
from combat import handle_boss_battle


def getuserchoice():
    """
    Retrieve user choice

    Function that retrieves the users input of cardinal directions represented with only the first letter in lowercase form
    or 'map' to display the map or help to teach valid inputs.

    :postcondition: The function either returns a choice or prints a message that informs the user that they did not
    enter a valid input
    :return: User inputted direction if input is 1 of the 4 cardinal directions or 'map', and 'help', and 'quit' if not, return None
    """
    inputs = ["n", "s", "e", "w", "map", "help", "quit", "interact", "item"]
    choice = input(
        "\nWhat would you like to do?\n").strip().lower()
    if choice in inputs:
        return choice
    else:
        print("You did not enter a valid input.")


def validatemove(board, character, direction):
    """
    Checks if direction is valid

    Function that validates if the given direction will not get the character to move out of the board

    :param board: A dictionary representing the game board, where keys are tuples of (row, column) indices and values
    are room types
    :precondition: board must be a dictionary with valid (row, column) keys and room type values
    :param character: A dictionary representing the character, containing "X-coordinate" and "Y-coordinate" keys
    :precondition: character must be a dictionary with "X-coordinate" and "Y-coordinate" keys
    :param direction: A string representing the users desired direction of movement
    :precondition: string must be one of the cardinal directions represented with only the first letter in lowercase form
    :postcondition: The function determines if the move is valid without modifying the character or board.
    :return: True if the move is valid (within bounds), False otherwise.

    >>> boardtest = {(0, 0): "Grassland Room", (0, 1): "Sleepy Room", (1, 0): "Empty Room", (1, 1): "Grassland Room"}
    >>> charactertest = {"X-coordinate": 0, "Y-coordinate": 0}
    >>> validatemove(boardtest, charactertest, "n")
    True
    >>> validatemove(boardtest, charactertest, "s")
    False
    >>> validatemove(boardtest, charactertest, "e")
    True
    >>> validatemove(boardtest, charactertest, "w")
    False
    """
    if direction == "n":
        new_coord = (character["X-coordinate"], character["Y-coordinate"] + 1)
        if new_coord < (0, 0) or new_coord not in board.keys():
            return False

    elif direction == "s":
        new_coord = (character["X-coordinate"], character["Y-coordinate"] - 1)
        if new_coord < (0, 0) or new_coord not in board.keys():
            return False

    elif direction == "e":
        new_coord = (character["X-coordinate"] + 1, character["Y-coordinate"])
        if new_coord < (0, 0) or new_coord not in board.keys():
            return False

    elif direction == "w":
        new_coord = (character["X-coordinate"] - 1, character["Y-coordinate"])
        if new_coord < (0, 0) or new_coord not in board.keys():
            return False

    return True


def check_nondirection_inputs(user_input, character, board):
    """
    Check and handle non-directional inputs like map, help, quit, and interact.

    :param user_input: The user's input command
    :param character: The character dictionary
    :param board: The game board dictionary
    :return: True if a non-direction input was handled, False otherwise
    """
    if user_input == "map":
        rows = max(y for x, y in board.keys()) + 1
        columns = max(x for x, y in board.keys()) + 1
        draw_map(board, character, rows, columns)
        return True

    if user_input == "help":
        if character["Current Section"] == "Portal":
            print("""
Movement
--------
You can input North (N), South (S), East (E), West (W)

Other
-----
Input 'map' to view the map
Input 'quit' to save and exit
Input 'help' to view this message again
Input 'interact' to interact with objects
Input 'item' to view and use items
""")
        else:
            print("""
Movement
--------
You can input North (N), South (S), East (E), West (W)

Other
-----
Input 'map' to view the map
Input 'quit' to save and exit
Input 'help' to view this message again
Input 'interact' to interact with objects or shop
Input 'item' to view and use items
""")
        return True

    if user_input == "quit":
        save_character(character)
        print("\nGame saved. Thanks for playing!")
        sys.exit()

    if user_input == "item":
        handle_inventory(character)
        return True

    if user_input == "interact":
        current_room = board[(character["X-coordinate"], character["Y-coordinate"])]
        if current_room == "Old Man Room":
            print("\nYou talk to the Old Man...\n")
            dialogue(character)
            return True
        elif character["Current Section"] == "Portal" and current_room == "Portal Room":
            print("\nYou interact with the portal...")
            print("The portal begins to glow and pull you in...")
            character["Current Section"] = "Main Game"
            return True
        elif character["Current Section"] == "Main Game" and current_room == "Portal Room":
            character["Floors Completed"] += 1
            if character["Floors Completed"] >= 3:
                print("""
╔════════════════════════════════════════╗
║        ENTERING BOSS CHAMBER           ║
║    Prepare for your final battle!      ║
╚════════════════════════════════════════╝
""")
                if handle_boss_battle(character, make_boss):
                    return "GAME_COMPLETE"
                else:
                    print("\nYou wake up on the floor of the lobby room...")
                    character["Current HP"] = character["Max-HP"]
                    character["Current Section"] = "Portal"
                    return True
            else:
                print(f"\nProceeding to floor {character['Floors Completed'] + 1}...")
                character["X-coordinate"] = 0
                character["Y-coordinate"] = 0
                character["Enemies Defeated"] = 0
                return "NEXT_FLOOR"
        elif current_room == "Shop":
            handle_shopping(character)
            return True
        elif current_room == "Upgrade Room":
            handle_upgrades(character)
            return True
        else:
            print("\nThere's nothing to interact with here.")
            return True

    return False 