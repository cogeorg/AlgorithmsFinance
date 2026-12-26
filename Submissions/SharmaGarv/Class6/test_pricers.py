import math
import statistics
import unittest

from pricers import black_scholes_call, grid_draws, normal_draws, price_call_mc, price_call_mc_sums


CASE = (100, 100, 0.04, 0.20, 1)
REFERENCE = 9.9251
PRICERS = (price_call_mc_sums, price_call_mc)


class PricingTests(unittest.TestCase):
    def test_black_scholes_reference(self):
        self.assertAlmostEqual(black_scholes_call(*CASE), REFERENCE, delta=0.00005)

    def test_five_draw_trace(self):
        for price in PRICERS:
            with self.subTest(price=price.__name__):
                estimate, se = price(*CASE, iter((0.5, -1, 1.5, 0, -0.5)))
                self.assertAlmostEqual(estimate, 10.0849, delta=0.0001)
                self.assertAlmostEqual(se, 6.9217, delta=0.0001)

    def test_constant_and_out_of_the_money_payoffs(self):
        for price in PRICERS:
            with self.subTest(price=price.__name__):
                estimate, se = price(*CASE, [0.0] * 7)
                expected = math.exp(-0.04) * (100 * math.exp(0.02) - 100)
                self.assertAlmostEqual(estimate, expected, delta=1e-12)
                self.assertEqual(se, 0.0)
                self.assertEqual(price(100, 109, 0.04, 0.20, 1, [0.0] * 7), (0.0, 0.0))

    def test_invalid_inputs(self):
        for price in PRICERS:
            with self.subTest(price=price.__name__):
                for draws in ([], [0.0]):
                    with self.assertRaises(ValueError):
                        price(*CASE, draws)
                for index in (0, 1, 3, 4):
                    for invalid_value in (0, -1):
                        parameters = list(CASE)
                        parameters[index] = invalid_value
                        with self.assertRaises(ValueError):
                            price(*parameters, [0.0, 0.0])

    def test_coverage(self):
        for price in PRICERS:
            with self.subTest(price=price.__name__):
                covered = 0
                for seed in range(1, 201):
                    estimate, se = price(*CASE, normal_draws(1_000, seed))
                    covered += abs(estimate - REFERENCE) <= 1.96 * se
                self.assertIn(covered, range(184, 197))


class DrawTests(unittest.TestCase):
    def test_seed_reproducibility(self):
        draws = list(normal_draws(20, 42))
        self.assertEqual(len(draws), 20)
        self.assertEqual(draws, list(normal_draws(20, 42)))

    def test_normal_draw_distribution(self):
        draws = list(normal_draws(100_000, 42))
        # Sampling SEs are about 0.00316, 0.00447 and 0.00049 respectively.
        self.assertAlmostEqual(statistics.mean(draws), 0.0, delta=0.013)
        self.assertAlmostEqual(statistics.variance(draws), 1.0, delta=0.018)
        self.assertAlmostEqual(sum(z < 1.96 for z in draws) / len(draws), 0.975, delta=0.002)

    def test_grid_midpoints(self):
        left, middle, right = grid_draws(3)
        self.assertAlmostEqual(left, -0.9674215661, delta=1e-10)
        self.assertEqual(middle, 0.0)
        self.assertAlmostEqual(right, 0.9674215661, delta=1e-10)


if __name__ == "__main__":
    unittest.main()
