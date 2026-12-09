import unittest

from calc import add, multiply, subtract, subtract_1209231338, subtract_1210003520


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
        self.assertEqual(subtract(10 ** 9, 10 ** 9 - 1), 1)
        self.assertEqual(subtract(-(10 ** 9), 10 ** 9), -2 * 10 ** 9)
        self.assertEqual(subtract(1, 1), 0)
        self.assertEqual(subtract(100, 50), 50)
        self.assertEqual(subtract(-100, -50), -50)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(0, 4), 0)
        self.assertEqual(multiply(4, 0), 0)
        self.assertEqual(multiply(-3, 4), -12)
        self.assertEqual(multiply(3, -4), -12)
        self.assertEqual(multiply(-3, -4), 12)

    def test_subtract_1209231338(self):
        self.assertEqual(subtract_1209231338(5, 3), 2)
        self.assertEqual(subtract_1209231338(5, 0), 5)
        self.assertEqual(subtract_1209231338(0, 5), -5)
        self.assertEqual(subtract_1209231338(0, 0), 0)
        self.assertEqual(subtract_1209231338(2, 5), -3)
        self.assertEqual(subtract_1209231338(-2, 5), -7)
        self.assertEqual(subtract_1209231338(2, -5), 7)
        self.assertEqual(subtract_1209231338(-2, -5), 3)

    def test_subtract_1210003520(self):
        self.assertEqual(subtract_1210003520(5, 3), 2)
        self.assertEqual(subtract_1210003520(5, 0), 5)
        self.assertEqual(subtract_1210003520(0, 5), -5)
        self.assertEqual(subtract_1210003520(0, 0), 0)
        self.assertEqual(subtract_1210003520(2, 5), -3)
        self.assertEqual(subtract_1210003520(-2, 5), -7)
        self.assertEqual(subtract_1210003520(2, -5), 7)
        self.assertEqual(subtract_1210003520(-2, -5), 3)


if __name__ == "__main__":
    unittest.main()
