"""Consistency checks on Fig 4d of PMC11759950 that need no random-number generator.

1. Shape of the sheet: values per column, integer-valued, block layout of the monocyte columns.
2. Every monocyte value lies inside the bounds of its block (bounds from the README recipe).
3. Block means vs block centres (a block drawn uniform on [lo, hi] has mean near (lo + hi) / 2).
4. Same-row-boundary segment means for the THP-1 and RAW columns, for contrast.
5. What the paper reports about Fig 4d, and column means across the three cell types.

Run:  python checks.py      (numpy; scipy optional, for one probability)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "PMC11759950-phagocytic-ring-intensities.csv", encoding="utf-8")))
cols = [k for k in rows[0] if k != "sheet_row"]


def column(name):
    return np.array([float(r[name]) for r in rows if r[name] != ""])


print("1. Values per column (all integer-valued?)")
for c in cols:
    v = column(c)
    print(f"  {c:<42} n = {len(v):>3}   min {v.min():>7.0f}   max {v.max():>7.0f}   integers: {bool(np.all(v == np.round(v)))}")
print("  The monocyte columns hold 90, 90, 90 and 65 values; the THP-1 and RAW columns 100, 100, 100 and 50.")

BLOCKS = {
    "Monocyte-induced macrophages 0.3 μm": [(25, 3500, 10500), (25, 4000, 12000), (25, 2500, 7500), (15, 2500, 17500)],
    "Monocyte-induced macrophages 1.1 μm": [(25, 8500, 25500), (25, 9000, 27000), (25, 7500, 22500), (15, 15000, 45000)],
    "Monocyte-induced macrophages 3.0 μm": [(25, 6500, 19500), (25, 9000, 27000), (25, 7500, 22500), (15, 10000, 30000)],
    "Monocyte-induced macrophages E. coli": [(25, 6500, 19500), (25, 7500, 22500), (15, 6000, 18000)],
}

print("\n2-3. Monocyte blocks: bounds, observed range, mean vs centre (z = (mean - centre) / (width / sqrt(12 n)))")
print(f"  {'column':<38} {'rows':>9} {'n':>3} {'[low, high]':>16} {'observed min..max':>18} {'inside':>6} {'mean':>8} {'centre':>8} {'z':>6}")
inside_all = True
z2 = []
for name, blocks in BLOCKS.items():
    v, start = column(name), 0
    for n, lo, hi in blocks:
        seg = v[start:start + n]
        inside = bool(np.all((seg >= lo) & (seg <= hi)))
        inside_all &= inside
        centre = (lo + hi) / 2
        z = (seg.mean() - centre) / ((hi - lo) / np.sqrt(12 * n))
        z2.append(z * z)
        print(f"  {name[28:]:<38} {19 + start:>4}-{18 + start + n:<4} {n:>3} {f'[{lo}, {hi}]':>16} {f'{seg.min():.0f}..{seg.max():.0f}':>18} "
              f"{str(inside):>6} {seg.mean():>8.0f} {centre:>8.0f} {z:>6.2f}")
        start += n
print(f"  all 335 monocyte values inside their block bounds: {inside_all}")
print(f"  sum of z^2 over the {len(z2)} blocks = {sum(z2):.2f} (about {len(z2)} expected if block means scatter around the centre as independent uniform draws do)")
try:
    from scipy.stats import chi2
    print(f"  P(sum of z^2 <= {sum(z2):.2f}) for {len(z2)} degrees of freedom = {chi2.cdf(sum(z2), len(z2)):.4f}")
except ImportError:
    print("  (install scipy to print the chi-square probability)")
print(f"  largest |z| = {max(abs(np.sqrt(z2))):.2f}")

print("\n4. Means of the same row segments (25, 25, 25, 25 rows) in the THP-1 and RAW columns, for contrast")
for c in cols[4:]:
    v = column(c)
    segs = [v[a:a + 25] for a in range(0, len(v), 25)]
    print(f"  {c:<42} " + "  ".join(f"{s.mean():>7.0f}" for s in segs))
print("  Monocyte columns, same 25-row segments (the last holds 15 values; the E. coli column has 3 segments):")
for c in cols[:4]:
    v = column(c)
    segs = [v[a:a + 25] for a in range(0, len(v), 25)]
    print(f"  {c:<42} " + "  ".join(f"{s.mean():>7.0f}" for s in segs))

print("\n5. Column means by cell type (the text says the PAR force signals 'are at comparable levels across different cell species')")
print(f"  {'particle':<10} " + "".join(f"{g:>30}" for g in ("Monocyte-induced macrophages", "THP-1 macrophages", "RAW macrophages")))
for p in ("0.3 μm", "1.1 μm", "3.0 μm", "E. coli"):
    print(f"  {p:<10} " + "".join(f"{column(g + ' ' + p).mean():>30.0f}" for g in ("Monocyte-induced macrophages", "THP-1 macrophages", "RAW macrophages")))
print("  The Fig. 4 caption gives no n, mean, SD or test for panel (d); there is no printed summary to recompute.")
