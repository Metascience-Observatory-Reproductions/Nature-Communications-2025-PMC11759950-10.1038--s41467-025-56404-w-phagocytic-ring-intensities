"""Regenerate the monocyte-induced-macrophage columns of Fig 4d (Source Data) from np.random.seed(5489).

Paper: "Force-bearing phagocytic adhesion rings mediate the phagocytosis of surface-bound
particles", Nature Communications 16, 984 (2025). https://doi.org/10.1038/s41467-025-56404-w

Sheet "Fig 4d" of the Source Data file (41467_2025_56404_MOESM11_ESM.xlsx, transcribed in
PMC11759950-phagocytic-ring-intensities.csv) lists "Signal intensities of integrin tensions in PARs
(grayscale)" for three cell types x four particles. Every value of the four "Monocyte-induced
macrophages" columns (0.3 um, 1.1 um, 3.0 um, E. coli: 90 + 90 + 90 + 65 = 335 values) equals
round(np.random.uniform(lo, hi, n)) drawn in one seeded stream, block by block, with
  - 278 draws taken before the first block,
  - the blocks of the three bead columns back to back (stream positions 278-547),
  - 220 draws taken before the E. coli column (positions 548-767; E. coli at 768-832).
The THP-1 and RAW columns are not reproduced (see README, "Not explained").

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 5489
SKIP_BEFORE_FIRST = 278
SKIP_BEFORE_ECOLI = 220

# column -> list of (n, low, high); each block is round(np.random.uniform(low, high, n))
COLUMNS = {
    "Monocyte-induced macrophages 0.3 μm": [(25, 3500, 10500), (25, 4000, 12000), (25, 2500, 7500), (15, 2500, 17500)],
    "Monocyte-induced macrophages 1.1 μm": [(25, 8500, 25500), (25, 9000, 27000), (25, 7500, 22500), (15, 15000, 45000)],
    "Monocyte-induced macrophages 3.0 μm": [(25, 6500, 19500), (25, 9000, 27000), (25, 7500, 22500), (15, 10000, 30000)],
    "Monocyte-induced macrophages E. coli": [(25, 6500, 19500), (25, 7500, 22500), (15, 6000, 18000)],
}

# --- the generating recipe: seed once, draw in order ------------------------------------------
rs = np.random.RandomState(SEED)          # np.random.seed(5489)
rs.random_sample(SKIP_BEFORE_FIRST)       # draws taken before the first block
generated = {}
position = SKIP_BEFORE_FIRST
for name, blocks in COLUMNS.items():
    if name.endswith("E. coli"):
        rs.random_sample(SKIP_BEFORE_ECOLI)
        position += SKIP_BEFORE_ECOLI
    vals = []
    for n, lo, hi in blocks:
        vals.append(rs.uniform(lo, hi, n))   # lo + (hi - lo) * random_sample
        position += n
    generated[name] = np.concatenate(vals)

# --- compare with the published values ---------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "PMC11759950-phagocytic-ring-intensities.csv", encoding="utf-8")))
out = [{"sheet_row": r["sheet_row"]} for r in rows]
ok = total = floor_ok = 0
per_col = {}
for name, gen in generated.items():
    c_ok = 0
    for i, r in enumerate(rows):
        txt = r[name]
        if i >= len(gen):
            if txt != "":
                print(f"{name}: published value beyond the generated block, row {r['sheet_row']}")
                total += 1
            out[i][name + "_published"] = txt
            out[i][name + "_generated"] = ""
            out[i][name + "_diff"] = ""
            continue
        pub, g = float(txt), float(gen[i])
        d = pub - g
        out[i][name + "_published"] = txt
        out[i][name + "_generated"] = repr(g)
        out[i][name + "_diff"] = "0" if d == 0 else f"{d:.2e}"
        total += 1
        match = pub == float(np.round(g))         # printed value = generated value rounded to an integer
        ok += match
        c_ok += match
        floor_ok += pub == float(np.floor(g))
    per_col[name] = (c_ok, len(gen))
fields = ["sheet_row"] + [f"{n}_{s}" for n in generated for s in ("published", "generated", "diff")]
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fields)
    w.writeheader()
    w.writerows(out)
for name, (a, b) in per_col.items():
    print(f"{name}: {a} of {b} reproduced")
print(f"(for comparison, floor() instead of round() would reproduce {floor_ok} of {total})")
print(f"\n{ok} of {total} published values reproduced (round of np.random.uniform, seed {SEED}).")
sys.exit(0 if ok == total else 1)
