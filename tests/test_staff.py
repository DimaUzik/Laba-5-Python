import unittest

from src.staff import Staff


class TestStaff(unittest.TestCase):
    def setUp(self):
        self.staff = Staff("Марія", 28, 1800, "Аналітик", 80)

    def test_attributes(self):
        self.assertEqual(self.staff.position, "Аналітик")
        self.assertEqual(self.staff.efficiency, 80)
        self.assertEqual(self.staff.role, "Персонал")

    def test_performance_score(self):
        self.assertEqual(self.staff.performance_score(), 40)

    def test_invalid_efficiency(self):
        with self.assertRaises(ValueError):
            Staff("Марія", 28, 1800, "Аналітик", 0)

    def test_str(self):
        self.assertEqual(str(self.staff), "Персонал: Марія, 28 р., зарплата 1800, Аналітик, ефективність 80")

    def test_repr(self):
        self.assertEqual(repr(self.staff), "Staff('Марія', 28, 1800, 'Аналітик', 80)")


if __name__ == '__main__':
    unittest.main()
