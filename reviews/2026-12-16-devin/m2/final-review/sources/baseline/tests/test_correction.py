"""Arithmetic regression tests. All inputs are synthetic."""

import unittest
from math import gcd

from experiments.correction.lift import P, certificate, finish, mul, scaled


class TestCorrection(unittest.TestCase):
    def test_full_gcd_but_no_successful_pair(self):
        f, g = P([11, 10]), P([7, -11])
        F, G, d = scaled(f, g, 2, 1)
        self.assertEqual(d, 17)
        c, tries = certificate(f, g, 2, d)
        self.assertEqual(tries, 1)
        self.assertEqual(finish(f, g, 2, 1, F, G, d, c), (P([0, -7]), P([-6, 1])))

    def test_proper_ideal(self):
        for j in (2, 3):
            f, g = P([j]), P([0, j])
            _, _, d = scaled(f, g, 2, 1)
            self.assertEqual(d, j * j)
            self.assertIsNone(certificate(f, g, 2, d)[0])

    def test_unit_without_shifts(self):
        f, g = P([1]), P([])
        F, G, d = scaled(f, g, 4, 17)
        c, count = certificate(f, g, 4, d)
        self.assertEqual((d, count), (1, 0))
        self.assertEqual(finish(f, g, 4, 17, F, G, d, c), (P([]), P([17])))

    def test_rank_zero(self):
        with self.assertRaises(ValueError):
            scaled(P([]), P([]), 4, 1)

    def test_published_degree_four_witness(self):
        # Pornin and Prest, ePrint 2019/015, failure probability example.
        f, g = P([-2, 1]), P([0, 0, 1, 9])
        F0, G0 = P([0, 1]), P([4, 2, 1])
        self.assertEqual(mul(f, G0, 4) - mul(g, F0, 4), P([1]))
        F, G, d = scaled(f, g, 4, 1)
        self.assertEqual(d, 17)
        c, _ = certificate(f, g, 4, d)
        U, V = finish(f, g, 4, 1, F, G, d, c)
        self.assertEqual(mul(f, V, 4) - mul(g, U, 4), P([1]))

    def test_composite_gcd(self):
        # Sparse degree-2048 examples, each needing both residues for this list.
        for q, f0, g0 in [
            (16760833, (-1656, 1931), (3111, 1160)),
            (8380417, (2346, 343), (-1781, 756)),
        ]:
            with self.subTest(q=q):
                n = 2048
                f, g = P(list(f0)), P(list(g0))
                ng = sum(x**n for x in g0)
                F, G, d = scaled(f, g, n, q)
                self.assertEqual(d, 12289 * 40961)
                for a, expected in [(1, 12289), (-1, 40961)]:
                    nh = sum((x + a * y) ** n for x, y in zip(f0, g0))
                    self.assertEqual(gcd(ng, nh), expected)
                    self.assertIsNone(certificate(f, g, n, d, [a])[0])
                answers = []
                for shifts in ([1, -1], [-1, 1]):
                    c, t = certificate(f, g, n, d, shifts)
                    self.assertEqual(t, 2)
                    answers.append(finish(f, g, n, q, F, G, d, c))
                self.assertEqual(answers[0], answers[1])
