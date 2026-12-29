import unittest
from fractions import Fraction
from math import factorial

from nctopt_lab.core import (
    census, wilson, subgroup_rate_bounds, saving_bounds,
    relative_saving_bound, search_space, naive_scan_time,
    gate_choices, time_bounds, scaling_ratios,
)


class TestCensus(unittest.TestCase):
    def test_counts_consistent(self):
        c = census()
        self.assertEqual(c["counts_sum"], 38)
        self.assertEqual(c["cheaper_split_sum"], 16)

    def test_shares(self):
        c = census()
        self.assertEqual(c["optimal_share"], Fraction(11, 19))
        self.assertEqual(c["cheaper_share"], Fraction(8, 19))
        self.assertEqual(c["optimal_share"] + c["cheaper_share"], 1)

    def test_cheaper_split(self):
        c = census()
        self.assertEqual(c["cheaper_optimised_of_cheaper"], Fraction(3, 4))
        self.assertEqual(c["cheaper_unoptimised_of_cheaper"], Fraction(1, 4))

    def test_wilson_wide(self):
        lo, hi = wilson(22, 38)
        self.assertAlmostEqual(lo, 0.4219, places=3)
        self.assertAlmostEqual(hi, 0.7215, places=3)
        self.assertLess(lo, 0.5)  # cannot exclude coin-flip share


class TestSubgroups(unittest.TestCase):
    def test_rate_ranges(self):
        b = subgroup_rate_bounds()
        self.assertEqual(b["optimised_rate_range"],
                         (Fraction(6, 17), Fraction(1, 1)))
        self.assertEqual(b["unoptimised_rate_range"],
                         (Fraction(2, 13), Fraction(1, 1)))

    def test_ordering_undetermined(self):
        b = subgroup_rate_bounds()
        higher = b["a_where_optimised_rate_higher"]
        # some splits make optimised rate higher, others lower: both exist
        self.assertTrue(0 < len(higher) < 23)


class TestSavings(unittest.TestCase):
    def test_total_range(self):
        s = saving_bounds()
        self.assertEqual(s["total_saving_range"], (24, 200))
        self.assertEqual(s["optimised_saving_range"], (12, 48))
        self.assertEqual(s["unoptimised_saving_range"], (12, 152))

    def test_means(self):
        s = saving_bounds()
        self.assertEqual(s["mean_per_cheaper_range"],
                         (Fraction(3, 2), Fraction(25, 2)))
        self.assertEqual(s["mean_per_benchmark_range"],
                         (Fraction(12, 19), Fraction(100, 19)))

    def test_unopt_share(self):
        s = saving_bounds()
        self.assertEqual(s["unopt_share_range"],
                         (Fraction(1, 5), Fraction(38, 41)))

    def test_median_zero(self):
        self.assertEqual(saving_bounds()["median_saving"], 0)

    def test_overlap(self):
        self.assertEqual(saving_bounds()["range_overlap"], (3, 4))

    def test_relative_bound(self):
        self.assertEqual(relative_saving_bound(38), Fraction(38, 39))
        self.assertEqual(relative_saving_bound(1), Fraction(1, 2))


class TestSearchSpace(unittest.TestCase):
    def test_4bit_permutations(self):
        self.assertEqual(search_space(4), factorial(16))
        self.assertEqual(search_space(4), 20922789888000)

    def test_gate_choices(self):
        g = gate_choices(4)
        self.assertEqual((g["NOT"], g["CNOT"], g["Toffoli"]), (4, 12, 12))
        self.assertEqual(g["total"], 28)

    def test_naive_scan(self):
        # at 1e9 functions/s a full scan takes ~5.81 hours
        hours = float(naive_scan_time(4, 10**9)) / 3600
        self.assertAlmostEqual(hours, 5.812, places=2)

    def test_time_bounds(self):
        t = time_bounds()
        self.assertEqual(t["total_seconds_upper"], 760)
        self.assertGreater(float(t["naive_rate_needed_per_s"]), 10**12)

    def test_scaling(self):
        r = scaling_ratios()
        self.assertEqual(r["3_to_4_bit"], 518918400)
        self.assertGreater(r["4_to_5_bit"], 10**22)


if __name__ == "__main__":
    unittest.main()
