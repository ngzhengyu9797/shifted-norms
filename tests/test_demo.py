import unittest

from demo import center, exact_div, worked_example


class TestGaussianExample(unittest.TestCase):
    def test_combined(self):
        norms, pairs, _, F, G = worked_example()
        self.assertEqual(norms, [221, 170, 325])
        self.assertEqual(pairs, (17, 5, 13))
        self.assertEqual((F, G), ((0, -7), (-6, 1)))

    def test_nonintegral(self):
        with self.assertRaises(ArithmeticError):
            exact_div((0, 5), 2)

    def test_odd_moduli(self):
        for d in range(1, 101, 2):
            for n in range(-2 * d, 2 * d + 1):
                k = center((n, 0), d)[0]
                self.assertEqual((n - k) % d, 0)
                self.assertLessEqual(2 * abs(k), d - 1)
                # The closed lower endpoint stays included. At the excluded
                # upper endpoint the affine map is at most 1/2.
                self.assertGreaterEqual(-1 - 2 * k, -d)
                self.assertLessEqual(1 - 2 * k, d)
