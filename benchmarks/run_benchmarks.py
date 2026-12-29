"""Print 7 tables formalising the abstract's headline numbers."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fractions import Fraction  # noqa: E402
from nctopt_lab.core import (  # noqa: E402
    census, wilson, subgroup_rate_bounds, saving_bounds,
    relative_saving_bound, search_space, naive_scan_time,
    gate_choices, time_bounds, scaling_ratios,
)


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Census (38 benchmarks) ==")
c = census()
for k in ("optimal_share", "cheaper_share",
          "cheaper_optimised_of_cheaper", "cheaper_unoptimised_of_cheaper"):
    print(f"  {k}: {c[k]} = {pct(c[k])}")
lo, hi = wilson(22, 38)
print(f"  Wilson 95% for 22/38: [{lo*100:.1f}%; {hi*100:.1f}%]")

print("== 2. Subgroup cheaper-rates: undetermined ==")
b = subgroup_rate_bounds()
print(f"  optimised group rate in [{pct(b['optimised_rate_range'][0])}; "
      f"{pct(b['optimised_rate_range'][1])}]")
print(f"  unoptimised group rate in [{pct(b['unoptimised_rate_range'][0])}; "
      f"{pct(b['unoptimised_rate_range'][1])}]")
print(f"  splits a (0..22) where optimised rate higher: "
      f"{b['a_where_optimised_rate_higher']}")

print("== 3. Saving bounds ==")
s = saving_bounds()
print(f"  total saving in {s['total_saving_range']}, "
      f"optimised {s['optimised_saving_range']}, "
      f"unoptimised {s['unoptimised_saving_range']}")
print(f"  mean/cheaper [{float(s['mean_per_cheaper_range'][0]):.2f}; "
      f"{float(s['mean_per_cheaper_range'][1]):.2f}], "
      f"mean/benchmark [{float(s['mean_per_benchmark_range'][0]):.3f}; "
      f"{float(s['mean_per_benchmark_range'][1]):.3f}]")
print(f"  unoptimised share of saving in "
      f"[{pct(s['unopt_share_range'][0])}; {pct(s['unopt_share_range'][1])}]")
print(f"  median saving = {s['median_saving']}, range overlap = "
      f"{s['range_overlap']}")

print("== 4. Relative saving needs published cost (absent) ==")
for save in (1, 3, 4, 38):
    print(f"  saving {save}: relative <= {relative_saving_bound(save)} "
          f"= {pct(relative_saving_bound(save))} (if optimal >= 1), "
          f"no positive lower bound")

print("== 5. Search space vs <20 s ==")
print(f"  4-bit reversible functions: 16! = {search_space(4):,}")
t = time_bounds()
print(f"  total for 38: < {t['total_seconds_upper']} s; naive scan would "
      f"need > {float(t['naive_rate_needed_per_s']):.3g} functions/s")
for rate in (10**6, 10**9, 10**12):
    print(f"  toy scan at {rate:.0g}/s: "
          f"{float(naive_scan_time(4, rate)):.4g} s")

print("== 6. Gate-placement census (toy) ==")
g = gate_choices(4)
print(f"  NOT {g['NOT']}, CNOT {g['CNOT']}, Toffoli {g['Toffoli']}, "
      f"total {g['total']} placements; circuits of length L: 28^L "
      f"(L=5: {28**5:,}, L=10: {28**10:,})")

print("== 7. Scaling (toy) ==")
r = scaling_ratios()
print(f"  3->4 bit space x{int(r['3_to_4_bit']):,}; "
      f"4->5 bit space x{float(r['4_to_5_bit']):.3g}")
