import random
import json
import sys
from itertools import cycle


def save_character(character, filename="character_save.json"):
    """
    Save the character's state to a JSON file.

    This function saves the character's current state (coordinates and HP) to a JSON file.
    If the file already exists, it will be overwritten.

    :param character: A dictionary representing the character with coordinates and HP
    :precondition: character must be a dictionary with "X-coordinate", "Y-coordinate", and "Current HP" keys
    :param filename: The name of the file to save the character data to (default: "character_save.json")
    :postcondition: The character's state is saved to a JSON file
    :return: None
    """
    with open(filename, 'w') as save_file:
        json.dump(character, save_file, indent=6) # PyCharm warns, but TextIO works fine for json.dump
    print(f"\nCharacter saved.")


def load_character(filename="character_save.json"):
    """
    Load the character's state from a JSON file.

    This function loads the character's state from a JSON file if it exists.
    If the file doesn't exist, it creates a new character with default values.

    :param filename: The name of the file to load the character data from (default: "character_save.json")
    :postcondition: Returns either the loaded character state or a new character if no save exists
    :return: A dictionary representing the character
    """
    try:
        with open(filename, 'r') as load_file:
            character = json.load(load_file)
        print(f"\nCharacter loaded successfully.")
        character["X-coordinate"] = 0
        character["Y-coordinate"] = 0
        character["Current Section"] = "Portal"
        return character
    except FileNotFoundError:
        print("\nNo save file found. Creating new character.")
        return make_character()


def make_board(rows, columns, floor_number):
    """
    Create a game board with themed rooms based on floor number.

    Creates a game board represented as a dictionary with randomly assigned rooms.
    Ensures there is exactly one shop in the game.

    :param floor_number:
    :param rows: The number of rows in the game board.
    :precondition: rows must be a positive integer greater than 0.
    :param columns: The number of columns in the game board.
    :precondition: columns must be a positive integer greater than 0.
    :postcondition: The function returns a dictionary representing the game board, where keys are
    tuples of (row, column) indices and values are randomly chosen room types.
    :return: A dictionary representing the game board.
    """
    emptydict = {}

    floor_rooms = {
        1: ["Empty Room", "Dusty Room", "Dirty Room", "Dark Room", "Cobweb Room"],  # Dungeon theme
        2: ["Grassland Room", "Forest Room", "Jungle Room", "Nest Room", "Den Room"],  # Animal kingdom theme
        3: ["Dojo Room", "Garden Room", "Temple Room", "Shrine Room", "Palace Room"]   # Japan theme
    }

    roomlist = floor_rooms.get(floor_number)
    
    # Fill the board with random themed rooms
    for index in range(rows):
        for windex in range(columns):
            emptydict[(index, windex)] = random.choice(roomlist)
    
    # Place one shop at a random location
    shop_location = (random.randint(0, rows-1), random.randint(0, columns-1))
    emptydict[shop_location] = "Shop"
    
    return emptydict


def make_character():
    """
    Create a character dictionary.

    A function that generates a dictionary representing a character with default attributes:
    - X-coordinate: 0
    - Y-coordinate: 0
    - Current HP: 100
    - Max-HP: 100
    - Attack Pwr: 10

    :postcondition: The function returns a dictionary representing the character with default attributes.
    :return: A dictionary representing the character.

    >>> make_character()
    {'X-coordinate': 0, 'Y-coordinate': 0, 'Current HP': 100, 'Max-HP': 100, 'Attack Pwr': 10, 'Current Section': 'Portal', 'Money': 0, 'Exp': 0, 'Inventory': {}, 'Floors Completed': 0, 'Enemies Defeated': 0}
    """
    characterdict = {
        "X-coordinate": 0, 
        "Y-coordinate": 0, 
        "Current HP": 100, 
        "Max-HP": 100,
        "Attack Pwr": 10, 
        "Current Section": "Portal", 
        "Money": 0, 
        "Exp": 0, 
        "Inventory": {}, 
        "Floors Completed": 0, 
        "Enemies Defeated": 0
    }
    return characterdict


def get_enemy_cycle(floor):
    """
    Get the appropriate enemy cycle based on floor number.


    :param floor: Current floor number (1-3)
    :return: An iterator that cycles through the floor's enemies
    """
    floor_enemies = {
        1: cycle([
            {"name": "Slime", "Current HP": 15, "Attack Pwr": 8, "Money": 8, "Exp": 8},
            {"name": "Goblin", "Current HP": 20, "Attack Pwr": 10, "Money": 10, "Exp": 10},
            {"name": "Skeleton", "Current HP": 25, "Attack Pwr": 12, "Money": 12, "Exp": 12}
        ]),
        2: cycle([
            {"name": "Viper", "Current HP": 30, "Attack Pwr": 15, "Money": 15, "Exp": 15},
            {"name": "Snake", "Current HP": 35, "Attack Pwr": 18, "Money": 18, "Exp": 18},
            {"name": "Penguin", "Current HP": 40, "Attack Pwr": 20, "Money": 20, "Exp": 20}
        ]),
        3: cycle([
            {"name": "Ninja", "Current HP": 45, "Attack Pwr": 25, "Money": 25, "Exp": 25},
            {"name": "Samurai", "Current HP": 50, "Attack Pwr": 28, "Money": 28, "Exp": 28},
            {"name": "Shogun", "Current HP": 55, "Attack Pwr": 30, "Money": 30, "Exp": 30}
        ])
    }
    return floor_enemies.get(floor)


def make_enemy(character):
    """
    Create an enemy dictionary based on the current floor.

    Creates an enemy appropriate for the current floor level, cycling through
    the available enemies for that floor in order.

    :param character: The character dictionary containing floor information
    :postcondition: Returns a dictionary representing the next enemy in the cycle for the current floor
    :return: A dictionary containing the enemy's attributes

    >>> character_test = {"Floors Completed": 0}  # Floor 1
    >>> enemy = make_enemy(character_test)
    >>> enemy["name"] in ["Slime", "Goblin", "Skeleton"]
    True
    >>> character_test = {"Floors Completed": 1}  # Floor 2
    >>> enemy = make_enemy(character_test)
    >>> enemy["name"] in ["Viper", "Snake", "Penguin"]
    True
    """
    current_floor = character["Floors Completed"] + 1

    current_enemy_cycle = get_enemy_cycle(current_floor)

    return next(current_enemy_cycle)


def draw_map(board, character, rows, columns):
    """
    Draw the game map with ASCII art showing the character's position and room symbols.

    :param board: A dictionary representing the game board
    :param character: A dictionary representing the character with X and Y coordinates
    :param rows: Number of rows in the board
    :param columns: Number of columns in the board
    :precondition: All parameters must be valid and consistent with each other
    :postcondition: Prints an ASCII representation of the map with the character's position
    :return: None
    """

    room_symbols = {
        # Floor 1 - Dungeon theme
        "Empty Room": " ",
        "Dusty Room": "d",
        "Dirty Room": "~",
        "Dark Room": "#",
        "Cobweb Room": "w",
        
        # Floor 2 - Animal kingdom theme
        "Grassland Room": "^",
        "Forest Room": "f",
        "Jungle Room": "j",
        "Nest Room": "n",
        "Den Room": "d",
        
        # Floor 3 - Japan theme
        "Dojo Room": "d",
        "Garden Room": "g",
        "Temple Room": "t",
        "Shrine Room": "s",
        "Palace Room": "p",
        
        # Special rooms
        "Shop": "S",
        "Portal Room": "O",
        "Upgrade Room": "U",
        "Old Man Room": "M"
    }

    print("+" + ("-" * 3 + "+") * columns)

    for y in range(rows - 1, -1, -1):
        room_line = "|"
        for x in range(columns):
            room = board[(x, y)]
            symbol = room_symbols[room]

            if character["X-coordinate"] == x and character["Y-coordinate"] == y:
                room_display = f"*{symbol}*"
            else:
                room_display = f" {symbol} "

            room_line += room_display + "|"
        print(room_line)
        print("+" + ("-" * 3 + "+") * columns)


def describe_current_location(board, character):
    """
    Describe the current location of the character.

    Function that prints a description of the character's current location on the game board,
    including the room type and coordinates.

    :param board: A dictionary representing the game board, where keys are tuples of (row, column) indices and values
    are room types
    :precondition: board must be a dictionary with valid (row, column) keys and room type values
    :param character: A dictionary representing the character, containing "X-coordinate" and "Y-coordinate" keys
    :precondition: character must be a dictionary with "X-coordinate" and "Y-coordinate" keys
    :postcondition: The function prints a description of the character's current location.
    :return: None

    >>> board_test = {(0, 0): "Grassland Room", (0, 1): "Sleepy Room", (1, 0): "Empty Room", (1, 1): "Grassland Room"}
    >>> character_test = {"X-coordinate": 0, "Y-coordinate": 0}
    >>> describe_current_location(board_test, character_test)
    You are in 'Grassland Room' and your coordinates are (0, and 0)
    """
    roomlocation = board[character["X-coordinate"], character["Y-coordinate"]]
    print(f"You are in '{roomlocation}' and your coordinates are ({character["X-coordinate"]}, "
          f"and {character["Y-coordinate"]})")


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


def move_character(character, direction):
    """
    Move the character in the specified direction.

    This function updates the character's coordinates based on the given direction.
    The character's "X-coordinate" and "Y-coordinate" are modified accordingly.

    :param character: A dictionary representing the character, containing "X-coordinate" and "Y-coordinate" keys.
    :precondition: character must be a dictionary with "X-coordinate" and "Y-coordinate" keys.
    :param direction: A string representing the user's desired direction of movement.
    :precondition: direction must be one of the cardinal directions represented with only the first letter in lowercase
                  form (e.g., "n", "s", "e", "w").
    :postcondition: The character's coordinates are updated based on the direction.
    :return: The updated character dictionary.

    >>> charactertest = {"X-coordinate": 0, "Y-coordinate": 0}
    >>> move_character(charactertest, "n")
    {'X-coordinate': 0, 'Y-coordinate': 1}
    >>> move_character(charactertest, "e")
    {'X-coordinate': 1, 'Y-coordinate': 1}
    """
    directions = ["n", "s", "e", "w"]

    if direction == directions[0]:
        character["Y-coordinate"] += 1
    elif direction == directions[1]:
        character["Y-coordinate"] -= 1
    elif direction == directions[2]:
        character["X-coordinate"] += 1
    elif direction == directions[3]:
        character["X-coordinate"] -= 1

    return character


def check_achieved_goal(board, character):
    """
    Check if the character has achieved the goal.

    A function that checks if the character's current coordinates match the last room in the game board,
    indicating that the character has reached the goal.

    :param board: A dictionary representing the game board, where keys are tuples of (row, column) indices and values
                 are room types.
    :precondition: board must be a dictionary with valid (row, column) keys and room type values.
    :param character: A dictionary representing the character, containing "X-coordinate" and "Y-coordinate" keys.
    :precondition: character must be a dictionary with "X-coordinate" and "Y-coordinate" keys.
    :postcondition: The function determines if the character has reached the goal.
    :return: True if the character has reached the goal, otherwise False.

    >>> boardtest = {(0, 0): "Grassland Room", (0, 1): "Sleepy Room", (1, 0): "Empty Room", (1, 1): "Grassland Room"}
    >>> charactertest = {"X-coordinate": 1, "Y-coordinate": 1}
    >>> check_achieved_goal(boardtest, charactertest)
    True
    >>> charactertest = {"X-coordinate": 0, "Y-coordinate": 0}
    >>> check_achieved_goal(boardtest, charactertest)
    False
    """
    if (character["X-coordinate"], character["Y-coordinate"]) == list(board.keys())[-1]:
        return True

    return False


def check_for_enemy():
    """
    Check if the character encounters a foe.

    A function that determines if the character encounters a foe with a 25% chance.

    :postcondition: The function returns True if a foe is encountered, otherwise False.
    :return: True if a foe is encountered, otherwise False.
    """
    randnum = random.randint(1, 4)

    if randnum == 4:
        return True

    return False


def guessing_game(character, enemy):
    """
    Play a guessing game with the user.

    This function prompts the user to play rock paper scissors. If the guess is incorrect,
    the character takes damage HP. If the guess is correct, nothing happens.

    :param enemy: A dictionary representing the enemy, containing "Current HP" key and "Current Damage" key.
    :precondition: must be a dictionary with "Current HP" key and "Current Damage" key with integer values.
    :param character: A dictionary representing the character, containing "Current HP" key and "Current Damage" key.
    :precondition: must be a dictionary with "Current HP" key and "Current Damage" key with integer values.
    :postcondition: The character's HP is updated based on the outcome of the guessing game.
    :return: The updated character dictionary.
    """
    choices = ['rock', 'paper', 'scissors']
    winningpairs = [('rock', 'scissors'), ('scissors', 'paper'), ('paper', 'rock')]
    enemy_choice = random.choice(choices)
    print(enemy_choice)
    player_choice = input("\nPick either 'rock', 'paper', 'scissors'\n").strip().lower()

    if player_choice in choices:
        pair = player_choice, enemy_choice
        if player_choice == enemy_choice:
            print("You tied against the enemy!\n")
        elif pair in winningpairs:
            print("You won against the enemy!\n")
            enemy["Current HP"] -= character["Attack Pwr"]
            print("Your enemies HP is now:", enemy["Current HP"])
        else:
            print("You lost against the enemy...\n")
            character["Current HP"] -= enemy["Attack Pwr"]
            print("Your current HP is now:", character["Current HP"])

    else:
        print("You did not enter a valid choice.\n")
        character["Current HP"] -= 50
        print("Your current HP is now:", character["Current HP"])

    return character


def isalive(character):
    """
    Check if the character is alive.

    This function checks if the character's HP is greater than 0.

    :param character: A dictionary representing the character, containing "Current HP" key.
    :precondition: character must be a dictionary with "Current HP" key and an integer as the value.
    :postcondition: The function determines if the character is alive.
    :return: True if the character is alive, otherwise False.

    >>> character_test = {"Current HP": 5}
    >>> isalive(character_test)
    True
    >>> character_test = {"Current HP": 0}
    >>> isalive(character_test)
    False
    >>> character_test = {"Current HP": -1}
    >>> isalive(character_test)
    False
    """
    if character["Current HP"] <= 0:
        return False
    return True


def make_portal_board():
    """
    Create a preset portal board with empty rooms and a portal room in the middle.

    :return: A dictionary representing the portal board
    """
    portal_board = {}
    for x in range(5):
        for y in range(5):
            portal_board[(x, y)] = "Empty Room"
    portal_board[(2, 2)] = "Portal Room"
    portal_board[(0, 2)] = "Shop"
    portal_board[(4, 2)] = "Upgrade Room"
    portal_board[(0, 1)] = "Old Man Room"
    return portal_board


def handle_shopping(character):
    # Ensure inventory is a dictionary
    if not isinstance(character.get("Inventory"), dict):
        character["Inventory"] = {}
        
    shop_items = {
        "small_pot": {"name": "Small Potion", "price": 10, "description": "Restores 20 HP"},
        "medium_pot": {"name": "Medium Potion", "price": 25, "description": "Restores 50 HP"},
        "large_pot": {"name": "Large Potion", "price": 50, "description": "Restores 100 HP"}
    }
    
    while True:
        print("\nWelcome to the Shop!")
        print(f"Your current money: ${character['Money']}")
        print("\nAvailable items:")
        for item_id, item in shop_items.items():
            print(f"{item['name']} - ${item['price']} - {item['description']}")
        
        print("\nWhat would you like to buy?")
        print("1. Small Potion ($10)")
        print("2. Medium Potion ($25)")
        print("3. Large Potion ($50)")
        print("4. Exit shop")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            if character["Money"] >= 10:
                character["Money"] -= 10
                character["Inventory"]["small_pot"] = character["Inventory"].get("small_pot", 0) + 1
                print("You bought a Small Potion!")
            else:
                print("Not enough money!")
        elif choice == "2":
            if character["Money"] >= 25:
                character["Money"] -= 25
                character["Inventory"]["medium_pot"] = character["Inventory"].get("medium_pot", 0) + 1
                print("You bought a Medium Potion!")
            else:
                print("Not enough money!")
        elif choice == "3":
            if character["Money"] >= 50:
                character["Money"] -= 50
                character["Inventory"]["large_pot"] = character["Inventory"].get("large_pot", 0) + 1
                print("You bought a Large Potion!")
            else:
                print("Not enough money!")
        elif choice == "4":
            print("Thanks for shopping!")
            break
        else:
            print("Invalid choice!")
        
        print("\nCurrent inventory:")
        if character["Inventory"]:
            for item_id, quantity in character["Inventory"].items():
                item_name = shop_items[item_id]["name"] if item_id in shop_items else item_id
                print(f"- {item_name}: {quantity}")
        else:
            print("Your inventory is empty")
        print(f"Remaining money: ${character['Money']}")
    
    return character


def handle_inventory(character):
    print("\nCurrent inventory:")
    if not character["Inventory"]:
        print("Your inventory is empty")
        return character
        
    # Show inventory
    potion_names = {
        "small_pot": "Small Potion (Heals 20 HP)",
        "medium_pot": "Medium Potion (Heals 50 HP)",
        "large_pot": "Large Potion (Heals 100 HP)"
    }
    
    for item_id, quantity in character["Inventory"].items():
        print(f"- {potion_names[item_id]}: {quantity}")
    
    print(f"\nCurrent HP: {character['Current HP']}/{character['Max-HP']}")
    print("\nWhich potion would you like to use?")
    print("1. Small Potion")
    print("2. Medium Potion")
    print("3. Large Potion")
    print("4. Back")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    if choice == "4":
        return character
        
    potion_values = {
        "1": ("small_pot", 20),
        "2": ("medium_pot", 50),
        "3": ("large_pot", 100)
    }
    
    if choice in potion_values:
        pot_id, heal_amount = potion_values[choice]
        if character["Inventory"].get(pot_id, 0) > 0:
            character["Current HP"] = min(character["Max-HP"], character["Current HP"] + heal_amount)
            character["Inventory"][pot_id] -= 1
            if character["Inventory"][pot_id] == 0:
                del character["Inventory"][pot_id]
            print(f"\nUsed a potion! Current HP: {character['Current HP']}/{character['Max-HP']}")
        else:
            print("\nYou don't have any of that potion!")
    else:
        print("\nInvalid choice!")
    
    return character


def handle_upgrades(character):
    """
    Handle the upgrade system where players can spend experience points.

    Available Upgrades:
    - Max HP (+20 HP) - Cost: 50 exp
    - Attack Power (+5 ATK) - Cost: 75 exp

    :param character: The character dictionary
    :return: Updated character dictionary
    """
    while True:
        print(f"\nWelcome to the Upgrade Room!")
        print(f"Your current stats:")
        print(f"Max HP: {character['Max-HP']}")
        print(f"Attack Power: {character['Attack Pwr']}")
        print(f"Available Experience: {character['Exp']}")
        
        print("""
Available Upgrades:
------------------
1. Increase Max HP (+20) - Cost: 50 exp
2. Increase Attack Power (+5) - Cost: 75 exp
3. Exit
""")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            if character["Exp"] >= 50:
                character["Max-HP"] += 20
                character["Current HP"] += 20
                character["Exp"] -= 50
                print(f"\nMax HP increased! New Max HP: {character['Max-HP']}")
                print(f"Current HP increased to: {character['Current HP']}")
            else:
                print("\nNot enough experience points!")
        
        elif choice == "2":
            if character["Exp"] >= 75:
                character["Attack Pwr"] += 5
                character["Exp"] -= 75
                print(f"\nAttack Power increased! New Attack Power: {character['Attack Pwr']}")
            else:
                print("\nNot enough experience points!")
        
        elif choice == "3":
            print("\nCome back when you have more experience!")
            break
        else:
            print("\nInvalid choice!")
        
        print(f"\nRemaining experience: {character['Exp']}")
    
    return character


def make_boss():
    """
    Create the final boss dictionary.

    A function that generates a dictionary representing the final boss with powerful attributes:
    - Name: Bald Man
    - Current HP: 200
    - Attack Pwr: 40
    - Money: 1000
    - Exp: 1000

    :postcondition: The function returns a dictionary representing the boss with its attributes
    :return: A dictionary representing the boss
    """
    boss = {
        "name": "Bald Man",
        "Current HP": 200,
        "Attack Pwr": 40,
        "Money": 1000,
        "Exp": 1000
    }
    return boss


def handle_boss_battle(character):
    """
    Handle the final boss battle.

    :param character: The character dictionary
    :return: True if boss was defeated, False if player died
    """
    boss = make_boss()
    print("""
╔════════════════════════════════════════╗
║           FINAL BOSS BATTLE            ║
║                                        ║
╚════════════════════════════════════════╝
""")
    print(f"The bald man appears before you!")
    print("\nPrepare for battle!")

    while boss["Current HP"] > 0:
        guessing_game(character, boss)
        if character["Current HP"] <= 0:
            return False

        if boss["Current HP"] <= 0:
            print("""
╔════════════════════════════════════════╗
║         BOSS BATTLE VICTORY!           ║
║                You Win!                ║
╚════════════════════════════════════════╝
""")
            character["Money"] += boss["Money"]
            character["Exp"] += boss["Exp"]
            print(f"\nYou gained ${boss['Money']} and {boss['Exp']} Experience!")
            return True

    return False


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
                if handle_boss_battle(character):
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


def handle_portal_section(character):
    """
    Handle the portal section of the game.

    :param character: Character dictionary
    :return: Updated character
    """
    portal_board = make_portal_board()

    while True:
        describe_current_location(portal_board, character)
        user_input = getuserchoice()

        if check_nondirection_inputs(user_input, character, portal_board):
            if character["Current Section"] == "Main Game":
                return character
            continue

        validmove = validatemove(portal_board, character, user_input)
        if validmove:
            move_character(character, user_input)
            if portal_board[(character["X-coordinate"], character["Y-coordinate"])] == "Portal Room":
                print("\nYou've found the portal room!")
                print("Interact with the portal to enter the main game!")


        else:
            print("\nYou Bumped into a Wall, Try again.")


def place_portal(board, rows, columns):
    """
    Place a portal in the middle of the dungeon floor.

    :param board: A dictionary representing the game board
    :param rows: Number of rows in the board
    :param columns: Number of columns in the board
    :return: Updated board with portal placed in the middle
    """
    middle_x = rows // 2
    middle_y = columns // 2
    board[(middle_x, middle_y)] = "Portal Room"
    return board


def dialogue(character):
    speeches = [
        "Hello adventurer welcome to the dungeon! You can start by entering the portal and trying to fight through these challenges.",
        "Don't worry about dying, you will wake up back here every time you die and you can upgrade your skills or purchase potions.",
        "Good luck adventurer!"
    ]
    
    if 'dialogue_count' not in character:
        character['dialogue_count'] = 0

    if character['dialogue_count'] == 0:
        print(f"He says: {speeches[0]}")
    elif character['dialogue_count'] == 1:
        print(f"He says: {speeches[1]}")
    else:
        print(f"He says: {speeches[2]}")
    
    character['dialogue_count'] += 1


def game():
    """
    Drives the game
    """
    rows = 5
    columns = 5
    board = make_board(rows, columns, 1)
    current_enemy_cycle = None  # Initialize at start
    
    # Ask user if they want to start a new game or load an existing one
    while True:
        choice = input("\nWould you like to:\n1. Start a new game\n2. Load existing game\nEnter 1 or 2: ").strip()
        if choice in ["1", "2"]:
            break
        else:
            print("Please enter either 1 or 2.")
    
    if choice == "1":
        character = make_character()
        print("\nStarting new game...")
        save_character(character)
    else:
        character = load_character()
        print("\nLoading existing game...")
    
    achievedgoal = False

    # Print initial instructions
    print("\nInput 'help' to learn commands.")

    # Main game loop
    while not achievedgoal:
        if character["Current Section"] == "Portal":
            character = handle_portal_section(character)
            current_enemy_cycle = None
        elif character["Current Section"] == "Main Game":
            describe_current_location(board, character)
            user_input = getuserchoice()

            result = check_nondirection_inputs(user_input, character, board)
            if result == "GAME_COMPLETE":
                achievedgoal = True
                continue
            elif result == "NEXT_FLOOR":
                current_floor = character["Floors Completed"] + 1
                board = make_board(rows, columns, current_floor)
                current_enemy_cycle = None
                continue
            elif result:
                continue

            validmove = validatemove(board, character, user_input)
            if validmove:
                move_character(character, user_input)
                current_room = board[(character["X-coordinate"], character["Y-coordinate"])]
                
                if current_room == "Portal Room":
                    print("\nYou've found the portal! Interact with it to proceed to the next floor.")

                if current_room != "Portal Room" and (check_for_enemy() or character["Enemies Defeated"] >= 3):
                    if current_enemy_cycle is None:
                        current_enemy_cycle = get_enemy_cycle(character["Floors Completed"] + 1)
                    
                    enemy = next(current_enemy_cycle)
                    print(f"\nA {enemy['name']} appears!")
                    while enemy["Current HP"] > 0:
                        guessing_game(character, enemy)
                        if character["Current HP"] <= 0:
                            break
                        elif enemy["Current HP"] <= 0:
                           character["Money"] += enemy["Money"]
                           character["Exp"] += enemy["Exp"]
                           character["Enemies Defeated"] += 1
                           print(f"You gained ${enemy['Money']} and {enemy['Exp']} Dungeon Experience.")
                           print(f"Enemies defeated: {character['Enemies Defeated']}/3")
                           
                           if character["Enemies Defeated"] == 3:
                               print("\nA portal has appeared in the middle of the dungeon!")
                               board = place_portal(board, rows, columns)
                               current_enemy_cycle = None
            else:
                print("\nYou Bumped into a Wall, Try again.")

        if not isalive(character):
            print("\nYou died...\n\nBut you wake up on the floor of the portal room")
            character["Current HP"] = character["Max-HP"]
            character["Current Section"] = "Portal"
            current_enemy_cycle = None  # Reset enemy cycle
    else:
        print("\nYou won!")


def main():
    """
    Drive the program.
    """
    print("Welcome to Nates Simple Game")
    userinput = input("Press ENTER to continue...\n")
    if userinput == "":
        game()


if __name__ == "__main__":
    main()
