import unittest

from calc import add, multiply, subtract


class TestCalcTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(1, 2), 3)

    def test_subtract(self):
        self.assertEqual(subtract(5, 2), 3)
        self.assertEqual(subtract(5, 0), 5)
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(0, 0), 0)
        self.assertEqual(subtract(2, 5), -3)
        self.assertEqual(subtract(-2, 5), -7)
        self.assertEqual(subtract(2, -5), 7)
        self.assertEqual(subtract(-2, -5), 3)
        self.assertEqual(subtract(5, 5), 0)
        self.assertEqual(subtract(-5, -5), 0)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(0, 4), 0)
        self.assertEqual(multiply(-3, 4), -12)


if __name__ == "__main__":
    unittest.main()
