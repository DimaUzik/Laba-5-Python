import unittest

from src.player import Player


class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = Player("Олег", 19, 2000, "CS2", 70)

    def test_attributes(self):
        self.assertEqual(self.player.name, "Олег")
        self.assertEqual(self.player.game, "CS2")
        self.assertEqual(self.player.skill, 70)
        self.assertEqual(self.player.role, "Гравець")

    def test_train(self):
        self.player.train(5)
        self.assertEqual(self.player.skill, 75)

    def test_train_limit(self):
        self.player.train(100)
        self.assertEqual(self.player.skill, 100)

    def test_invalid_skill(self):
        with self.assertRaises(ValueError):
            Player("Олег", 19, 2000, "CS2", 101)

    def test_performance_score(self):
        self.assertEqual(self.player.performance_score(), 70)

    def test_str(self):
        self.assertEqual(str(self.player), "Гравець: Олег, 19 р., зарплата 2000, CS2, навичка 70")

    def test_repr(self):
        self.assertEqual(repr(self.player), "Player('Олег', 19, 2000, 'CS2', 70)")


if __name__ == '__main__':
    unittest.main()
