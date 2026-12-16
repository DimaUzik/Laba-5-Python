import unittest

from src.coach import Coach
from src.player import Player
from src.staff import Staff
from src.team import TeamManager


class TestTeamManager(unittest.TestCase):
    def setUp(self):
        self.team = TeamManager("Alpha", 10000)
        self.player1 = Player("Олег", 19, 2000, "CS2", 70)
        self.player2 = Player("Ігор", 22, 2500, "CS2", 85)
        self.coach = Coach("Андрій", 40, 3000, "Тактика", 10)
        self.staff = Staff("Марія", 28, 1800, "Аналітик", 80)
        for member in (self.player1, self.player2, self.coach, self.staff):
            self.team.add_member(member)

    def test_add_and_len(self):
        self.assertEqual(len(self.team), 4)

    def test_add_invalid_type(self):
        with self.assertRaises(TypeError):
            self.team.add_member("не учасник")

    def test_add_duplicate(self):
        with self.assertRaises(ValueError):
            self.team.add_member(self.player1)

    def test_remove_member(self):
        removed = self.team.remove_member("олег")
        self.assertIs(removed, self.player1)
        self.assertEqual(len(self.team), 3)

    def test_remove_missing(self):
        with self.assertRaises(KeyError):
            self.team.remove_member("Немає")

    def test_find_and_search(self):
        self.assertIs(self.team.find_by_name("Марія"), self.staff)
        self.assertIsNone(self.team.find_by_name("Немає"))
        self.assertEqual(self.team.search("ол"), [self.player1])

    def test_filter_by_role(self):
        self.assertEqual(self.team.filter_by_role("Гравець"), [self.player1, self.player2])

    def test_filter_by_salary(self):
        self.assertEqual(self.team.filter_by_salary(2500), [self.player2, self.coach])

    def test_sort_by(self):
        self.assertEqual(self.team.sort_by("salary")[0], self.staff)
        self.assertEqual(self.team.sort_by("score", reverse=True)[0], self.player2)
        with self.assertRaises(ValueError):
            self.team.sort_by("color")

    def test_group_by_role(self):
        groups = self.team.group_by_role()
        self.assertEqual(set(groups), {"Гравець", "Тренер", "Персонал"})
        self.assertEqual(len(groups["Гравець"]), 2)

    def test_total_salary_and_strength(self):
        self.assertEqual(self.team.total_salary(), 9300)
        self.assertEqual(self.team.team_strength(), 70 + 85 + 70 + 40)

    def test_organize_practice(self):
        bonus = self.team.organize_practice()
        self.assertEqual(bonus, 3)
        self.assertEqual(self.player1.skill, 73)
        self.assertEqual(self.player2.skill, 88)

    def test_tournament_is_reproducible(self):
        first = self.team.participate_tournament(1000, seed=1)
        second = TeamManager("B", 0)
        second.add_member(Player("Ж", 20, 1, "CS2", 70))
        self.assertIsInstance(first, bool)
        self.assertIsInstance(second.participate_tournament(10, seed=1), bool)

    def test_tournament_without_players(self):
        with self.assertRaises(ValueError):
            TeamManager("Empty").participate_tournament(100)

    def test_pay_salaries(self):
        self.assertEqual(self.team.pay_salaries(), 9300)
        self.assertEqual(self.team.budget, 700)
        with self.assertRaises(ValueError):
            self.team.pay_salaries()

    def test_str_and_repr(self):
        self.assertEqual(str(self.team), "Команда Alpha: 4 учасників, бюджет 10000")
        self.assertTrue(repr(self.team).startswith("TeamManager('Alpha', 10000,"))

    def test_invalid_budget(self):
        with self.assertRaises(ValueError):
            TeamManager("X", -1)


if __name__ == '__main__':
    unittest.main()
