from unittest import TestCase
from characters import get_enemy_cycle


class TestGetEnemyCycle(TestCase):
    
    def test_get_enemy_cycle_floor_one(self):
        enemy_cycle = get_enemy_cycle(1)
        expected = {"name": "Slime", "Current HP": 15, "Attack Pwr": 8, "Money": 8, "Exp": 8}
        actual = next(enemy_cycle)
        self.assertEqual(expected, actual)


    def test_get_enemy_cycle_floor_two(self):
        enemy_cycle = get_enemy_cycle(2)
        expected = {"name": "Viper", "Current HP": 30, "Attack Pwr": 15, "Money": 15, "Exp": 15}
        actual = next(enemy_cycle)
        self.assertEqual(expected, actual)


    def test_get_enemy_cycle_floor_three(self):
        enemy_cycle = get_enemy_cycle(3)
        expected = {"name": "Ninja", "Current HP": 45, "Attack Pwr": 25, "Money": 25, "Exp": 25}
        actual = next(enemy_cycle)
        self.assertEqual(expected, actual)


    def test_get_enemy_cycle_invalid_floor(self):
        expected = None
        actual = get_enemy_cycle(4)
        self.assertEqual(expected, actual)


    def test_get_enemy_cycle_cycles_properly(self):
        enemy_cycle = get_enemy_cycle(1)
        expected = [
            {"name": "Slime", "Current HP": 15, "Attack Pwr": 8, "Money": 8, "Exp": 8},
            {"name": "Goblin", "Current HP": 20, "Attack Pwr": 10, "Money": 10, "Exp": 10},
            {"name": "Skeleton", "Current HP": 25, "Attack Pwr": 12, "Money": 12, "Exp": 12},
            {"name": "Slime", "Current HP": 15, "Attack Pwr": 8, "Money": 8, "Exp": 8}
        ]
        actual = [next(enemy_cycle) for _ in range(4)]
        self.assertEqual(expected, actual)