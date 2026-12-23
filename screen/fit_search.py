"""How the constants 1.2752 and 0.3293 were chosen, and why no single (mean, SD) reproduces all
30 cells of "R-Breast Dmean (Gy), FB" from the first 30 normal draws of NumPy seed 42.

Run from the repository root: python screen/fit_search.py
"""

import csv
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / 'table3_raw_data.csv', encoding='utf-8')))
p = np.array([float(r['R-Breast Dmean (Gy) FB']) for r in rows])
z = np.random.RandomState(42).standard_normal(30)
HALF = 0.005


def minimax(idx):
    """Smallest t such that some a, b give |a + b z - p| <= t on the rows idx."""
    A, B = [], []
    for i in idx:
        A.append([1, z[i], -1]); B.append(p[i])
        A.append([-1, -z[i], -1]); B.append(-p[i])
    return linprog([0, 0, 1], A_ub=A, b_ub=B, bounds=[(None, None)] * 3).x


def count(a, b):
    ok = np.abs(a + b * z - p) <= HALF
    return int(ok.sum()), [int(i) + 1 for i in np.where(~ok)[0]]


print('1. Minimax fit of a + b z to the published values (largest error t; t <= 0.005 means')
print('   every printed value is reproduced):')
for name, idx in [('patients 1-30', range(30)), ('patients 1-15', range(15)),
                  ('patients 16-30', range(15, 30)),
                  ('patients 1-30 without 16, 17, 21', [i for i in range(30) if i + 1 not in (16, 17, 21)])]:
    a, b, t = minimax(idx)
    print(f'   {name:34s} a = {a:.5f}, b = {b:.5f}, t = {t:.5f}')

print('\n2. Grid search, a in 1.2600-1.2900 and b in 0.3180-0.3380, step 0.0001:')
best = {}
for a in np.arange(1.2600, 1.2900, 0.0001):
    for b in np.arange(0.3180, 0.3380, 0.0001):
        c, miss = count(a, b)
        if c >= 27:
            best.setdefault(tuple(miss), []).append((round(float(a), 4), round(float(b), 4)))
for miss, pairs in best.items():
    print(f'   27 of 30, patients not reproduced {list(miss)}: {len(pairs)} grid points, e.g. {pairs[0]}')
print('   No grid point reproduces more than 27 cells.')

print('\n3. Constants with 3 decimals that reproduce patients 1-15:',
      [(float(a), float(b)) for a in np.round(np.arange(1.260, 1.290, 0.001), 3)
       for b in np.round(np.arange(0.318, 0.338, 0.001), 3)
       if np.all(np.abs(a + b * z[:15] - p[:15]) <= HALF)] or 'none')
print('   Constants with 4 decimals that reproduce the 27 cells (all except patients 16, 17, 21):')
sols = [(float(a), float(b)) for a in np.round(np.arange(1.2700, 1.2800, 0.0001), 4)
        for b in np.round(np.arange(0.3250, 0.3350, 0.0001), 4)
        if np.all(np.abs(a + b * z - p)[[i for i in range(30) if i + 1 not in (16, 17, 21)]] <= HALF)]
print('  ', sols)

c, miss = count(1.275, 0.329)
print(f'\n4. The screen\'s replay constants 1.275 + 0.329 z: {c} of 30 cells; not reproduced: patients {miss}.')
print(f'   Patient 7 (cell AD10) is stored as 1.8 with number format "0.00", so the sheet shows 1.80;')
print(f'   1.275 + 0.329 z gives {1.275 + 0.329 * z[6]:.4f}, which prints as 1.79. The screen read the cell as')
print('   "1.8" with one decimal and counted it as reproduced.')
