# Reproducing data in "Integration of moderate deep-inspiration breath-hold with hypofractionated whole-breast irradiation for early-stage breast cancer: dosimetric benefits and acute toxicity at a county-level center in China" with a random number generator

**Summary**

- In Supplemental Information 5 ("Raw data for Table 3", `peerj-14-22054-s005.xlsx`), 27 of the 30 per-patient values of the column **R-Breast Dmean (Gy), FB** (the mean dose to the right, contralateral, breast under free breathing) equal NumPy's legacy generator after `np.random.seed(42)`: `np.random.normal(1.2752, 0.3293, 30)` rounded to 0.01, patient by patient in order.
- The other three cells (patients 16, 17 and 21) each differ from the generated value by 0.01, one unit of the last printed digit. No single mean and SD reproduces all 30.
- The paper presents the sheet as the treatment-planning data of 30 enrolled patients behind Table 3. The article does not mention simulated or generated values.
- Table 3's row for this parameter (FB 1.21 ± 0.30, effect estimate −0.24, P = 0.035) is recomputed exactly from the sheet. The same row comes out whether the three differing cells hold their printed or their generated values.

## Paper

Wenquan Lu, Jingjing Su, Youfen Chen. "Integration of moderate deep-inspiration breath-hold with hypofractionated whole-breast irradiation for early-stage breast cancer: dosimetric benefits and acute toxicity at a county-level center in China". *PeerJ* 14:e22054 (2026). DOI: [10.7717/peerj.22054](https://doi.org/10.7717/peerj.22054). Europe PMC: [PMC13863290](https://europepmc.org/article/PMC/PMC13863290).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at <https://doi.org/10.7717/peerj.22054> and, in its Supplemental Information section, download "Supplemental Information 5 Raw data for Table 3", the file `peerj-14-22054-s005.xlsx` (also listed under Supplementary material at <https://europepmc.org/article/PMC/PMC13863290>). It has one sheet, `Sheet1`. The values are in column AD, headed `R-Breast` / `Dmean (Gy)` / `FB` in rows 1–3, cells AD4:AD33 (Case# 1–30). `table3_raw_data.csv` in this repository is a transcription of the whole sheet (all 30 rows and 32 value columns), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PeerJ-2026-PMC13863290-10.7717--peerj.22054-contralateral-breast-dose.git
   cd PeerJ-2026-PMC13863290-10.7717--peerj.22054-contralateral-breast-dose
   ```
3. **Install.** You need Python 3. Then run:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` sets), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   R-Breast Dmean (Gy) FB, patients 1-30 (cells AD4:AD33): NumPy seed 42, np.random.normal(1.2752, 0.3293, 30), rounded to 0.01
     largest |published - generated| over the reproduced cells: 0.0049
     not reproduced (one unit of the last printed digit away):
       patient 16 (cell AD19): published 1.08, generated 1.0900 -> 1.09
       patient 17 (cell AD20): published 0.95, generated 0.9417 -> 0.94
       patient 21 (cell AD24): published 1.75, generated 1.7578 -> 1.76

   27 of 27 claimed cells reproduced (27 of the column's 30 cells); compare.csv written.
   ```
   Success is the last line `27 of 27 ...` and exit status 0. The script writes `compare.csv`, with the published value, the exact generated value and their difference for every patient.
5. **Check it by hand, without this repository's code.** Paste this into a Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   fb = np.random.normal(1.2752, 0.3293, 30)
   print(np.round(fb[:5], 2))
   ```
   It prints `[1.44 1.23 1.49 1.78 1.2 ]`. These equal the first five cells of the column:

   | printed | Supplemental Information 5, Sheet1, R-Breast Dmean (Gy), FB |
   |---|---|
   | 1.44 | AD4, Case# 1: 1.44 |
   | 1.23 | AD5, Case# 2: 1.23 |
   | 1.49 | AD6, Case# 3: 1.49 |
   | 1.78 | AD7, Case# 4: 1.78 |
   | 1.2 | AD8, Case# 5: 1.20 |

## Dataset

Supplemental Information 5 is one sheet with a row per patient (Case# 1–30) and, for each of 16 dosimetric parameters, a pair of columns for the two breathing conditions, FB (free breathing) and ABC (active breathing coordinator, the moderate deep-inspiration breath-hold). The parameters are those of Table 3: PTV D98%, D2%, HI and CI; left lung Dmean, V5, V20 and V30; right lung Dmean and V5; heart Dmean and V25; LAD Dmax and Dmean; right breast Dmean and V5.

What the paper says:

- Supplementary caption: "Supplemental Information 5 Raw data for Table 3".
- Table 3 caption: "Dosimetric comparison of target coverage and organ-at-risk sparing between ABC and FB."
- Methods: "A total of 30 patients were ultimately enrolled in the study." "All patients underwent CT simulation using a standardized thoracic scanning protocol with a Philips Big Bore CT scanner (Philips Healthcare, the Netherlands). CT acquisition was performed for each patient under both ABC and free-breathing (FB) conditions". "All CT images were transferred to the Monaco treatment planning system (v6.2.2.0)".
- Results: "To assess the impact of ABC on target coverage and OARs dosimetry, dosimetric parameters were compared between the ABC and FB conditions (Table 3)." and "Significant reduction was also observed in contralateral breast mean (1.04 ± 0.35 vs. 1.21 ± 0.30, P = 0.035) and V 5 Gy (13.44 ± 4.55% vs. 15.92 ± 5.53%, P < 0.001) doses under the ABC condition."
- Data availability: "The data are available in the Supplemental Files ."
- The words "simulation" and "random" appear only for CT simulation scanning of patients, setup-error statistics ("random errors"), and cited randomised trials. The article does not mention simulated or synthetic data or a seed.

## Finding

The complete program. Run it as it stands with NumPy:

```python
import numpy as np

n_patients = 30
np.random.seed(42)

# R-Breast Dmean (Gy), FB: normal with mean 1.2752 and SD 0.3293,
# one draw per patient in Case# order, rounded to 0.01 Gy
r_breast_dmean_fb = np.round(np.random.normal(1.2752, 0.3293, n_patients), 2)

for case in range(n_patients):
    print(case + 1, r_breast_dmean_fb[case])
```

- **Distribution.** Normal draws 0–29 of the seed-42 stream, the first 30 normal values after seeding, one per patient in Case# order, scaled by 0.3293 and shifted by 1.2752.
- **Constants.** No constants with three decimals (mean 1.260–1.290, SD 0.318–0.338) reproduce even patients 1–15. Six pairs with four decimals reproduce the same 27 cells: mean 1.2751–1.2753 and SD 0.3291–0.3293 (`screen/fit_search.py`). The program uses 1.2752 and 0.3293, the pair with the largest margin (largest |published − generated| 0.0049, against the 0.005 that rounding allows).
- **The three other cells.** Patients 16, 17 and 21 are printed as 1.08, 0.95 and 1.75; the generated values are 1.0900, 0.9417 and 1.7578, which print as 1.09, 0.94 and 1.76. No single pair of constants reproduces all 30 cells: the best possible largest error over all 30 is 0.0089 (`screen/fit_search.py`).
- **Not derived.** No other column of the sheet, and not the paired ABC − FB difference, was reproduced (see "Not explained").
- The paper does not say that any of these values were simulated.

To run and check the program, see "How to reproduce".

## Published vs generated values

Built from `compare.csv` (the ABC column is from `table3_raw_data.csv`, for reference).

<table>
<tr><th rowspan="2">Case#</th><th rowspan="2">cell</th><th rowspan="2">normal draw</th><th colspan="3">R-Breast Dmean (Gy), FB</th><th rowspan="2">R-Breast Dmean (Gy), ABC (not generated)</th></tr>
<tr><th>published</th><th>generated, rounded to 0.01</th><th>generated (exact)</th></tr>
<tr><td>1</td><td>AD4</td><td>0</td><td>1.44</td><td>1.44</td><td>1.4388</td><td>0.91</td></tr>
<tr><td>2</td><td>AD5</td><td>1</td><td>1.23</td><td>1.23</td><td>1.2297</td><td>1.23</td></tr>
<tr><td>3</td><td>AD6</td><td>2</td><td>1.49</td><td>1.49</td><td>1.4885</td><td>1.36</td></tr>
<tr><td>4</td><td>AD7</td><td>3</td><td>1.78</td><td>1.78</td><td>1.7767</td><td>1.16</td></tr>
<tr><td>5</td><td>AD8</td><td>4</td><td>1.20</td><td>1.20</td><td>1.1981</td><td>0.85</td></tr>
<tr><td>6</td><td>AD9</td><td>5</td><td>1.20</td><td>1.20</td><td>1.1981</td><td>1.25</td></tr>
<tr><td>7</td><td>AD10</td><td>6</td><td>1.80</td><td>1.80</td><td>1.7952</td><td>0.89</td></tr>
<tr><td>8</td><td>AD11</td><td>7</td><td>1.53</td><td>1.53</td><td>1.5279</td><td>0.92</td></tr>
<tr><td>9</td><td>AD12</td><td>8</td><td>1.12</td><td>1.12</td><td>1.1206</td><td>1.15</td></tr>
<tr><td>10</td><td>AD13</td><td>9</td><td>1.45</td><td>1.45</td><td>1.4539</td><td>0.92</td></tr>
<tr><td>11</td><td>AD14</td><td>10</td><td>1.12</td><td>1.12</td><td>1.1226</td><td>1.18</td></tr>
<tr><td>12</td><td>AD15</td><td>11</td><td>1.12</td><td>1.12</td><td>1.1218</td><td>1.21</td></tr>
<tr><td>13</td><td>AD16</td><td>12</td><td>1.35</td><td>1.35</td><td>1.3549</td><td>0.68</td></tr>
<tr><td>14</td><td>AD17</td><td>13</td><td>0.65</td><td>0.65</td><td>0.6452</td><td>1.82</td></tr>
<tr><td>15</td><td>AD18</td><td>14</td><td>0.71</td><td>0.71</td><td>0.7072</td><td>1.73</td></tr>
<tr><td>16</td><td>AD19</td><td>15</td><td>1.08</td><td>1.09 <b>(differs)</b></td><td>1.0900</td><td>0.92</td></tr>
<tr><td>17</td><td>AD20</td><td>16</td><td>0.95</td><td>0.94 <b>(differs)</b></td><td>0.9417</td><td>0.65</td></tr>
<tr><td>18</td><td>AD21</td><td>17</td><td>1.38</td><td>1.38</td><td>1.3787</td><td>0.72</td></tr>
<tr><td>19</td><td>AD22</td><td>18</td><td>0.98</td><td>0.98</td><td>0.9762</td><td>0.84</td></tr>
<tr><td>20</td><td>AD23</td><td>19</td><td>0.81</td><td>0.81</td><td>0.8101</td><td>1.15</td></tr>
<tr><td>21</td><td>AD24</td><td>20</td><td>1.75</td><td>1.76 <b>(differs)</b></td><td>1.7578</td><td>0.91</td></tr>
<tr><td>22</td><td>AD25</td><td>21</td><td>1.20</td><td>1.20</td><td>1.2009</td><td>0.62</td></tr>
<tr><td>23</td><td>AD26</td><td>22</td><td>1.30</td><td>1.30</td><td>1.2974</td><td>0.75</td></tr>
<tr><td>24</td><td>AD27</td><td>23</td><td>0.81</td><td>0.81</td><td>0.8060</td><td>0.68</td></tr>
<tr><td>25</td><td>AD28</td><td>24</td><td>1.10</td><td>1.10</td><td>1.0959</td><td>0.65</td></tr>
<tr><td>26</td><td>AD29</td><td>25</td><td>1.31</td><td>1.31</td><td>1.3117</td><td>0.85</td></tr>
<tr><td>27</td><td>AD30</td><td>26</td><td>0.90</td><td>0.90</td><td>0.8962</td><td>1.27</td></tr>
<tr><td>28</td><td>AD31</td><td>27</td><td>1.40</td><td>1.40</td><td>1.3989</td><td>1.76</td></tr>
<tr><td>29</td><td>AD32</td><td>28</td><td>1.08</td><td>1.08</td><td>1.0774</td><td>1.62</td></tr>
<tr><td>30</td><td>AD33</td><td>29</td><td>1.18</td><td>1.18</td><td>1.1791</td><td>0.58</td></tr>
</table>

Eight cells (patients 5, 6, 7, 22, 23, 25, 27, 28) are stored as numbers with one decimal (for example 1.8) and the number format `0.00`, so the sheet shows them with two decimals (1.80). They are compared at two decimals.

## Supporting observations

`python checks.py` prints four numbered observations. In brief:

1. **The sheet is the data behind Table 3.** Recomputed from the 30 rows, 28 of Table 3's 32 mean ± SD entries agree at the printed precision. The other four differ by 0.01 in the last digit (PTV CoI ABC, L-Lung V30 FB, Heart V25 ABC and FB).
2. **The right-breast Dmean row.** The sheet gives ABC 1.04 ± 0.35 and FB 1.21 ± 0.30, a Hodges–Lehmann estimate of −0.235 and a Wilcoxon signed-rank P of 0.035 (normal approximation), as Table 3 prints (−0.24, P = 0.035). The Shapiro–Wilk test on the paired differences gives P = 0.030, consistent with the row being marked as a Wilcoxon test. The 95% CI computed here is (−0.395, −0.025); Table 3 prints (−0.40, −0.04).
3. **The three differing cells do not change Table 3.** With patients 16, 17 and 21 set to the generated values (1.09, 0.94, 1.76), the FB column is still 1.21 ± 0.30, and the estimate (−0.235) and P (0.035) are unchanged. The column sum changes by 0.01.
4. **Other rows.** The effect estimate agrees at the printed precision in 11 of the 16 rows and the P-value in 11 of 16 (ten of them "<0.001"). The four PTV rows print P = 0.582, 0.967, 0.826 and 0.201; the sheet gives 0.294, 0.309, 0.275 and 0.235.

`screen/fit_search.py` (output in `screen/fit_search_output.txt`) gives the constant search behind the Finding section.

## No figure comparison

Figure 1 shows the dose distribution and dose-volume histogram of a single patient, and no figure plots the per-patient values of Supplemental Information 5, so there is no overlay.

## Not explained

- **Patients 16, 17 and 21.** Each published value is 0.01 from the generated value at the same stream position (1.08 against 1.0900, 0.95 against 0.9417, 1.75 against 1.7578). The three cells are not reproduced. Possible explanations include later editing of these cells or a different recipe that this search did not find; nothing in the repository decides between them. A second set of constants (for example 1.275 and 0.3258) also reproduces 27 cells, with patients 4, 7 and 16 not reproduced instead (`screen/fit_search.py`).
- **The other 31 columns** of the sheet, including the paired ABC column of the same parameter, and the ABC − FB difference of right-breast Dmean, were not reproduced. `rngdetect screen` (CPU, deep, every generator and seed of its main index) was run on them (`screen/other_columns.csv`, output in `screen/out/`) and SCREEN_RESULT_PLACEHOLDER
- **Constants.** The mean and SD that reproduce the 27 cells are not round numbers at three decimals. How they were chosen is not known.

## Open checks

- The Hodges–Lehmann 95% CI for the right-breast row (−0.40, −0.04 printed) was not reproduced exactly; SPSS's interval method may differ from the large-sample formula used in `checks.py`.
- The PTV-row P-values in Table 3 do not follow from the sheet with the Wilcoxon test; which values or test they came from is open.
- A search of Europe PMC for the title words and for the three authors together found no earlier version (preprint, thesis or conference abstract) of this work.
- The screen's own replay kit uses the constants 1.275 and 0.329 and counts patients 1–15 as reproduced. With those constants patient 7 (cell AD10, shown as 1.80) generates 1.7946, which prints as 1.79; the kit read the cell as 1.8 with one decimal. The constants in this repository reproduce all of patients 1–15 at two decimals.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.normal(loc, scale, n)` in NumPy's legacy generator returns `loc + scale * z` for standard normals `z` from the polar method, generated in pairs. The 30 values are the first 30 normals after `np.random.seed(42)`, with no draws before them.
- The Methods say "All data were analyzed using SPSS version 24.0". SPSS's own generators are not involved: the stream is NumPy's.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-14-22054-s005.xlsx [Sheet1] | `np.random.seed(42)`, then `np.random.normal(1.275, 0.329, 15)` | — | 0–14 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table3_raw_data.csv` | Supplemental Information 5 (`peerj-14-22054-s005.xlsx`, Sheet1), transcribed: all 30 rows and 32 value columns, with the sheet row number; cells formatted `0.00` are written with two decimals |
| `table3_published.csv` | Table 3 of the article, transcribed, with the matching sheet columns |
| `replay.py` | regenerates the R-Breast Dmean (Gy), FB column, compares every cell, writes `compare.csv` |
| `compare.csv` | per patient: cell, normal draw, published, generated (exact) and diff |
| `checks.py` | Table 3 recomputed from the sheet (means, SDs, Hodges–Lehmann estimates, Wilcoxon and t-tests) |
| `screen/fit_search.py`, `screen/fit_search_output.txt` | the search for the constants and the proof that no pair reproduces all 30 cells |
| `screen/other_columns.csv`, `screen/out/` | the other columns of the sheet and the ABC − FB difference, screened with `rngdetect screen`, and its output |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python screen/fit_search.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work was supported by Zhejiang Provincial Health Science and Technology Project (No. 2023XY161). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
