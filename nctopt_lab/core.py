"""Exact arithmetic checks of headline numbers in arXiv:2612.43432 abstract.

Only the abstract was read. This module formalises what the published
counts/ranges imply, bound, or leave open. Stdlib only, Fraction-exact
wherever the quantity is rational.
"""
from fractions import Fraction
from math import factorial, sqrt

# --- Published numbers (abstract) ---
BENCHMARKS = 38          # functions with a verifiable published NCT circuit
ALREADY_OPTIMAL = 22     # published circuit turned out optimal
CHEAPER = 16             # new circuit cheaper
CHEAPER_OPTIMISED = 12   # of the cheaper: published had been cost-optimised
CHEAPER_UNOPTIMISED = 4  # of the cheaper: published had not
SAVE_OPTIMISED = (1, 4)      # saving range, cost-optimised group
SAVE_UNOPTIMISED = (3, 38)   # saving range, unoptimised group
TIME_LIMIT_S = 20            # each optimum found+proved in < 20 s
BITS = 4


def census():
    """Shares of the 38 benchmarks, exact."""
    return {
        "optimal_share": Fraction(ALREADY_OPTIMAL, BENCHMARKS),
        "cheaper_share": Fraction(CHEAPER, BENCHMARKS),
        "cheaper_optimised_of_cheaper": Fraction(CHEAPER_OPTIMISED, CHEAPER),
        "cheaper_unoptimised_of_cheaper": Fraction(CHEAPER_UNOPTIMISED, CHEAPER),
        "counts_sum": ALREADY_OPTIMAL + CHEAPER,
        "cheaper_split_sum": CHEAPER_OPTIMISED + CHEAPER_UNOPTIMISED,
    }


def wilson(k, n, z=1.959964):
    """Wilson 95% interval for a binomial proportion (float)."""
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def subgroup_rate_bounds():
    """Cheaper-rate per subgroup is NOT determined by the abstract.

    Let a = already-optimal benchmarks in the cost-optimised group,
    a in [0, 22]. Optimised group size = 12 + a, unoptimised = 26 - a.
    The abstract never splits the 22 optimal by group.
    """
    opt_rates = [Fraction(CHEAPER_OPTIMISED, CHEAPER_OPTIMISED + a)
                 for a in range(ALREADY_OPTIMAL + 1)]
    unopt_rates = [Fraction(CHEAPER_UNOPTIMISED,
                            BENCHMARKS - CHEAPER_OPTIMISED - a)
                   for a in range(ALREADY_OPTIMAL + 1)]
    return {
        "optimised_rate_range": (min(opt_rates), max(opt_rates)),
        "unoptimised_rate_range": (min(unopt_rates), max(unopt_rates)),
        # a values where optimised cheaper-rate exceeds unoptimised
        "a_where_optimised_rate_higher": [
            a for a in range(ALREADY_OPTIMAL + 1)
            if opt_rates[a] > unopt_rates[a]],
    }


def saving_bounds():
    """Total/mean saving implied by the two ranges, exact."""
    lo = (CHEAPER_OPTIMISED * SAVE_OPTIMISED[0]
          + CHEAPER_UNOPTIMISED * SAVE_UNOPTIMISED[0])
    hi = (CHEAPER_OPTIMISED * SAVE_OPTIMISED[1]
          + CHEAPER_UNOPTIMISED * SAVE_UNOPTIMISED[1])
    opt = (CHEAPER_OPTIMISED * SAVE_OPTIMISED[0],
           CHEAPER_OPTIMISED * SAVE_OPTIMISED[1])
    unopt = (CHEAPER_UNOPTIMISED * SAVE_UNOPTIMISED[0],
             CHEAPER_UNOPTIMISED * SAVE_UNOPTIMISED[1])
    return {
        "total_saving_range": (lo, hi),
        "optimised_saving_range": opt,
        "unoptimised_saving_range": unopt,
        "mean_per_cheaper_range": (Fraction(lo, CHEAPER),
                                   Fraction(hi, CHEAPER)),
        "mean_per_benchmark_range": (Fraction(lo, BENCHMARKS),
                                     Fraction(hi, BENCHMARKS)),
        # share of total saving from the 4 unoptimised benchmarks
        "unopt_share_range": (Fraction(unopt[0], unopt[0] + opt[1]),
                              Fraction(unopt[1], unopt[1] + opt[0])),
        "median_saving": 0,  # 22 of 38 save exactly 0 -> median is 0
        "range_overlap": (max(SAVE_OPTIMISED[0], SAVE_UNOPTIMISED[0]),
                          min(SAVE_OPTIMISED[1], SAVE_UNOPTIMISED[1])),
    }


def relative_saving_bound(saving):
    """Relative saving s/C needs published cost C, absent from abstract.

    If optimal cost >= 1 then C >= s+1, so s/C <= s/(s+1); as C grows
    s/C -> 0. No positive lower bound exists from the abstract alone.
    """
    return Fraction(saving, saving + 1)


def search_space(bits=BITS):
    """Reversible functions on `bits` lines = permutations of 2**bits rows."""
    return factorial(2 ** bits)


def naive_scan_time(bits, per_second):
    """Toy: seconds to scan every reversible function at a fixed rate."""
    return Fraction(search_space(bits), per_second)


def gate_choices(lines=4):
    """Distinct NCT gate placements on `lines` lines (toy census).

    NOT: lines. CNOT: lines*(lines-1). Toffoli (2 controls):
    lines * C(lines-1, 2).
    """
    from math import comb
    return {
        "NOT": lines,
        "CNOT": lines * (lines - 1),
        "Toffoli": lines * comb(lines - 1, 2),
        "total": lines + lines * (lines - 1) + lines * comb(lines - 1, 2),
    }


def time_bounds():
    """Each of 38 optima < 20 s: only an upper bound on the total."""
    return {
        "total_seconds_upper": BENCHMARKS * TIME_LIMIT_S,
        "mean_seconds_upper": TIME_LIMIT_S,
        # naive full-permutation scan rate needed to finish in 20 s
        "naive_rate_needed_per_s": Fraction(search_space(), TIME_LIMIT_S),
    }


def scaling_ratios():
    """Toy scaling of the permutation space with line count."""
    return {
        "3_to_4_bit": Fraction(search_space(4), search_space(3)),
        "4_to_5_bit": Fraction(search_space(5), search_space(4)),
    }
