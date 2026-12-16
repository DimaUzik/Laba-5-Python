import unittest

from src.team_member import TeamMember
from src.player import Player


class TestTeamMember(unittest.TestCase):
    def test_abstract_class_cannot_be_created(self):
        with self.assertRaises(TypeError):
            TeamMember("Іван", 20, 1000)

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Player("  ", 20, 1000, "CS2", 50)

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            Player("Іван", 10, 1000, "CS2", 50)

    def test_negative_salary(self):
        with self.assertRaises(ValueError):
            Player("Іван", 20, -1, "CS2", 50)

    def test_salary_setter(self):
        player = Player("Іван", 20, 1000, "CS2", 50)
        player.salary = 1500
        self.assertEqual(player.salary, 1500)
        with self.assertRaises(ValueError):
            player.salary = -5


if __name__ == '__main__':
    unittest.main()
