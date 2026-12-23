"""Consistency checks for Lu, Su & Chen 2026 (PeerJ 14:e22054) that need no random-number
generator: Table 3 recomputed from Supplemental Information 5 ("Raw data for Table 3").

Inputs: table3_raw_data.csv (the sheet, transcribed) and table3_published.csv (Table 3,
transcribed from the article). Run: python checks.py
"""

import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sheet = list(csv.DictReader(open(HERE / 'table3_raw_data.csv', encoding='utf-8')))
table = list(csv.DictReader(open(HERE / 'table3_published.csv', encoding='utf-8')))


def col(name):
    return np.array([float(r[name]) for r in sheet])


def mean_sd(text):
    m, s = text.replace(',', '').split('±')
    return float(m), float(s)


def hodges_lehmann(d):
    """Hodges-Lehmann estimate (median of Walsh averages) and the usual large-sample 95% CI."""
    n = len(d)
    walsh = np.sort([(d[i] + d[j]) / 2 for i in range(n) for j in range(i, n)])
    k = int(np.floor(n * (n + 1) / 4 - 1.959964 * np.sqrt(n * (n + 1) * (2 * n + 1) / 24)))
    return float(np.median(walsh)), float(walsh[k - 1]), float(walsh[len(walsh) - k])


def wilcoxon_p(a, b):
    """Two-sided Wilcoxon signed-rank test, normal approximation with ties (as in SPSS)."""
    return float(stats.wilcoxon(a, b, method='approx', correction=False).pvalue)


# ---- 1. mean ± SD of every Table 3 row ---------------------------------------------------
print('1. Table 3 mean ± SD recomputed from the sheet (30 patients; cGy columns divided by 100):')
agree = total = 0
for t in table:
    f = float(t['sheet_to_table_factor'])
    for arm in ('ABC', 'FB'):
        x = col(f"{t['sheet_columns']} {arm}") * f
        pm, ps = mean_sd(t[arm])
        dec = len(t[arm].split('±')[0].strip().split('.')[1])
        got_m, got_s = round(x.mean(), dec), round(x.std(ddof=1), dec)
        same = abs(got_m - pm) < 1e-9 and abs(got_s - ps) < 1e-9
        agree += same
        total += 1
        if not same:
            print(f'   differs: {t["Structure"]} {t["Parameter"]} {arm}: published {t[arm]}, '
                  f'sheet {x.mean():.{dec}f} ± {x.std(ddof=1):.{dec}f}')
print(f'   {agree} of {total} mean ± SD entries agree at the printed precision.')

# ---- 2. the R-Breast Dmean row -----------------------------------------------------------
fb, abc = col('R-Breast Dmean (Gy) FB'), col('R-Breast Dmean (Gy) ABC')
d = abc - fb
hl, lo, hi = hodges_lehmann(d)
print('\n2. R-Breast Dmean (Gy), the row that contains the generated column (FB):')
print(f'   Table 3: ABC 1.04 ± 0.35, FB 1.21 ± 0.30, effect estimate -0.24 (-0.40, -0.04), P = 0.035 (Wilcoxon).')
print(f'   Sheet:   ABC {abc.mean():.2f} ± {abc.std(ddof=1):.2f}, FB {fb.mean():.2f} ± {fb.std(ddof=1):.2f}, '
      f'Hodges-Lehmann {hl:.3f} (95% CI {lo:.3f}, {hi:.3f}), Wilcoxon P = {wilcoxon_p(abc, fb):.3f}.')
print(f'   Shapiro-Wilk on the paired differences: P = {stats.shapiro(d).pvalue:.3f} '
      f'(below 0.05, so the Methods route this row to the Wilcoxon test, as Table 3 marks it).')
print(f'   Mean paired difference {d.mean():.3f}; paired t-test P = {stats.ttest_rel(abc, fb).pvalue:.3f}.')

# ---- 3. the three cells that differ from the generated values ----------------------------
print('\n3. Patients 16, 17 and 21 (cells AD19, AD20, AD24) printed as 1.08, 0.95, 1.75; the generated')
print('   values round to 1.09, 0.94, 1.76 (replay.py). With those three cells set to 1.09, 0.94, 1.76:')
fb_g = fb.copy()
for case, v in [(16, 1.09), (17, 0.94), (21, 1.76)]:
    fb_g[case - 1] = v
hl_g, lo_g, hi_g = hodges_lehmann(abc - fb_g)
print(f'   FB {fb_g.mean():.2f} ± {fb_g.std(ddof=1):.2f}, Hodges-Lehmann {hl_g:.3f} '
      f'(95% CI {lo_g:.3f}, {hi_g:.3f}), Wilcoxon P = {wilcoxon_p(abc, fb_g):.3f}.')
print(f'   The column sum changes by {fb.sum() - fb_g.sum():+.2f}; the Table 3 entries for this row are the same either way.')

# ---- 4. other rows: effect estimates and P-values ----------------------------------------
print('\n4. Effect estimates and P-values of the other Table 3 rows, recomputed with the test Table 3 names')
print('   (a = Wilcoxon, Hodges-Lehmann estimate; * = paired t-test, mean difference):')
for t in table:
    f = float(t['sheet_to_table_factor'])
    a = col(f"{t['sheet_columns']} ABC") * f
    b = col(f"{t['sheet_columns']} FB") * f
    dd = a - b
    if t['P-value'].endswith('a'):
        est, p = hodges_lehmann(dd)[0], wilcoxon_p(a, b)
    else:
        est, p = dd.mean(), float(stats.ttest_rel(a, b).pvalue)
    pub_est = re.split(r'\s*\(', t['Effect Estimate (95% CI)'].replace('−', '-'))[0]
    print(f'   {t["Structure"]:8s} {t["Parameter"]:11s} published {pub_est:>7s}, P {t["P-value"]:>7s} | '
          f'sheet {est:8.3f}, P {p:.3g}')


def agrees(value, printed):
    """value rounds to the printed number (half a unit of its last digit, plus float slack)."""
    dec = len(printed.split('.')[1]) if '.' in printed else 0
    return abs(value - float(printed)) <= 0.5 * 10 ** -dec + 1e-9


n_est = n_p = 0
for t in table:
    f = float(t['sheet_to_table_factor'])
    a = col(f"{t['sheet_columns']} ABC") * f
    b = col(f"{t['sheet_columns']} FB") * f
    if t['P-value'].endswith('a'):
        est, p = hodges_lehmann(a - b)[0], wilcoxon_p(a, b)
    else:
        est, p = (a - b).mean(), float(stats.ttest_rel(a, b).pvalue)
    pub_est = re.split(r'\s*\(', t['Effect Estimate (95% CI)'].replace('−', '-'))[0]
    pub_p = t['P-value'].rstrip('a*')
    n_est += agrees(est, pub_est)
    n_p += (p < 0.001) if pub_p == '<0.001' else agrees(p, pub_p)
print(f'   Effect estimate agrees at the printed precision in {n_est} of {len(table)} rows; '
      f'P-value agrees in {n_p} of {len(table)} rows.')
