# Dungeon Crawler Game

## My name:

Nathan Hong

## My student number:

A01454880

## My GitHub name:

snoopryees

## Game Description

A text-based dungeon crawler roguelike game where players navigate through themed floors, battle enemies using rock-paper-scissors mechanics, and upgrade their character to face the final boss.

## Game Overview
- Navigate through three themed floors (Dungeon, Animal Kingdom, and Japan)
- Battle enemies using rock-paper-scissors combat system
- Collect money and experience to upgrade your character
- Find and use the portal to progress through floors
- Face the final boss after completing all floors

## How to Play
1. Start a new game or load a saved game
2. Use commands to navigate and interact:
   - Movement: n (North), s (South), e (East), w (West)
   - map: View the current map
   - help: Display available commands
   - int: Interact with rooms/objects
   - item: Use items from inventory
   - quit: Save and exit game
3. In combat use commands:
   - rock
   - paper
   - scissors
   All three can be shortend to just using the first letters
   (eg: rock and r are the same)

## Required Elements Implementation

| Required Element          | Implementation Location                                                                             |
|---------------------------|-----------------------------------------------------------------------------------------------------|
| Immutable Data Structures | `game.py` - Board coordinates as tuples (lines 20–264)                                              |
| Mutable Data Structures   | `characters.py` - Character dictionary (lines 7–25), `combat.py` - Enemy dictionaries (lines 1–106) |
| Exception Handling        | `characters.py` - Load character function (lines 83–95)                                             |
| Minimized Variable Scope  | `game.py` - Local variables in game loop (lines 164–264)                                            |
| Function Decomposition    | All files - Each function handles one specific task                                                 |
| Simple Flat Code          | `game.py` - Main game loop with clear flow (lines 164–264)                                          |
| Comprehensions            | `game.py` - Portal board creation (line 134)                                                        |
| If-statements             | `combat.py` - Combat logic (lines 35–45)                                                            |
| Loops                     | `game.py` - Main game loop (lines 164–264), Board creation (lines 46–50)                            |
| Membership Operator       | `inputs.py` - Input validation (lines 150–160)                                                      |
| Range Function            | `game.py` - Board creation loops (lines 46–50)                                                      |
| Itertools                 | `characters.py` - Enemy cycle creation (lines 83–120)                                               |
| Random Module             | `combat.py` - Enemy encounters (lines 98–106)                                                       |
| Function Annotations      | `game.py` - `make_board` function (line 20)                                                         |
| Tests                     | `Unittests/` directory - Complete test coverage for all functions                                   |
| Formatted Output          | `game.py` - Location descriptions (lines 91–95)                                                     |


## Game Features
- Three uniquely themed floors
- Shop system for buying potions
- Upgrade system for character improvement
- Save/Load functionality
- Progressive difficulty
- Final boss battle

## Installation

1. Ensure Python 3.x is installed on your system.
2. Download or clone the repository containing all game files.
3. You can run the game using either of the following methods:
   - From the command line in the game directory:
     ```
     python3 game.py
     ```
   - Or directly in PyCharm:
     - Open `game.py`
     - Right-click anywhere in the file
     - Select **Run 'main'** (or press `Shift+F10` if configured)


## Files Structure
- `game.py`: Main game logic and board management
- `characters.py`: Character-related functions
- `combat.py`: Combat system implementation
- `inputs.py`: Input handling and validation
- `Unittests/`: Test files for all functions