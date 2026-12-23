"""Regenerate the column "R-Breast Dmean (Gy), FB" of Supplemental Information 5
(peerj-14-22054-s005.xlsx, Sheet1, cells AD4:AD33, patients 1-30) of Lu, Su & Chen 2026,
PeerJ 14:e22054, from NumPy's legacy generator seeded with 42, and compare every cell.

The program:
  np.random.seed(42)
  r_breast_dmean_fb = np.round(np.random.normal(1.2752, 0.3293, 30), 2)   # normal draws 0-29

27 of the 30 published cells equal the generated values at the printed 2 decimals. Cells of
patients 16, 17 and 21 differ from the generated value by one unit of the last digit (0.01);
they are listed and are not counted as reproduced.

Writes compare.csv and exits non-zero if any of the 27 claimed cells differs.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 30
MEAN, SD = 1.2752, 0.3293
NOT_CLAIMED = {16, 17, 21}          # patients whose printed value is 0.01 from the generated one
COLUMN = 'R-Breast Dmean (Gy) FB'

# ---- the generating program -------------------------------------------------------------
np.random.seed(42)
generated = np.random.normal(MEAN, SD, N)          # normal draws 0-29

z = np.random.RandomState(42).standard_normal(N)   # the same draws as standard normals
assert np.array_equal(generated, MEAN + SD * z)

# ---- compare with the published sheet ---------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'table3_raw_data.csv', encoding='utf-8')))
assert len(rows) == N
out = []
ok = 0
misses = []
largest = 0.0
for i, r in enumerate(rows):
    case = int(r['Case#'])
    pub = float(r[COLUMN])
    gen = float(generated[i])
    d = pub - gen
    reproduced = abs(d) <= 0.005                   # printed to 0.01: generated rounds to it
    if case in NOT_CLAIMED:
        misses.append(f'patient {case} (cell AD{r["sheet_row"]}): published {r[COLUMN]}, '
                      f'generated {gen:.4f} -> {gen:.2f}')
        assert not reproduced
    else:
        ok += reproduced
        largest = max(largest, abs(d))
    out.append({
        'Case#': case,
        'cell': f'AD{r["sheet_row"]}',
        'normal_draw': i,
        'published': r[COLUMN],
        'generated': repr(gen),
        'diff': '0' if d == 0 else f'{d:.2e}',
    })

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(out)

n_claimed = N - len(NOT_CLAIMED)
print(f'{COLUMN}, patients 1-30 (cells AD4:AD33): NumPy seed 42, '
      f'np.random.normal({MEAN}, {SD}, 30), rounded to 0.01')
print(f'  largest |published - generated| over the reproduced cells: {largest:.4f}')
print('  not reproduced (one unit of the last printed digit away):')
for m in misses:
    print('   ', m)
print(f'\n{ok} of {n_claimed} claimed cells reproduced (27 of the column\'s 30 cells); compare.csv written.')
sys.exit(0 if ok == n_claimed else 1)
