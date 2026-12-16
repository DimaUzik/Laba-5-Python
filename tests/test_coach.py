import unittest

from src.coach import Coach


class TestCoach(unittest.TestCase):
    def setUp(self):
        self.coach = Coach("Андрій", 40, 3000, "Тактика", 10)

    def test_attributes(self):
        self.assertEqual(self.coach.specialization, "Тактика")
        self.assertEqual(self.coach.experience_years, 10)
        self.assertEqual(self.coach.role, "Тренер")

    def test_training_bonus(self):
        self.assertEqual(self.coach.training_bonus(), 3)
        self.assertEqual(Coach("Нік", 30, 1000, "Аім", 2).training_bonus(), 1)

    def test_performance_score(self):
        self.assertEqual(self.coach.performance_score(), 70)
        self.assertEqual(Coach("Нік", 50, 1000, "Аім", 40).performance_score(), 100)

    def test_invalid_experience(self):
        with self.assertRaises(ValueError):
            Coach("Нік", 30, 1000, "Аім", -1)

    def test_str(self):
        self.assertEqual(str(self.coach), "Тренер: Андрій, 40 р., зарплата 3000, Тактика, досвід 10 р.")

    def test_repr(self):
        self.assertEqual(repr(self.coach), "Coach('Андрій', 40, 3000, 'Тактика', 10)")


if __name__ == '__main__':
    unittest.main()
