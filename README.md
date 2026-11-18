# Reproducing data in "Force-bearing phagocytic adhesion rings mediate the phagocytosis of surface-bound particles" with a random number generator

**Summary**

- All 335 values in the four "Monocyte-induced macrophages" columns of sheet "Fig 4d" of the paper's Source Data file (0.3 μm, 1.1 μm, 3.0 μm beads and *E. coli*; cells C19:E108 and F19:F83) equal, as integers, the output of one seeded NumPy / MATLAB stream (`np.random.seed(5489)`, MATLAB's default stream), 335 of 335.
- The recipe is `round(np.random.uniform(low, high, n))` in blocks of 25 and 15 values, one `[low, high]` per block, drawn in order from a single stream (positions 278-547 for the bead columns, 768-832 for *E. coli*).
- The paper presents these values as "Signal intensities of integrin tensions in PARs (grayscale)" for individual phagocytic adhesion rings measured in microscopy experiments; it does not say they were simulated.
- The same sheet's THP-1 and RAW columns (700 values) are not reproduced by any generator we tried, so the match covers one of three cell types.

## Paper

Subhankar Kundu, Kaushik Pal, Arghajit Pyne, Xuefeng Wang. "Force-bearing phagocytic adhesion rings mediate the phagocytosis of surface-bound particles". *Nature Communications* 16, 984 (2025). DOI: [10.1038/s41467-025-56404-w](https://doi.org/10.1038/s41467-025-56404-w). Europe PMC: [PMC11759950](https://europepmc.org/article/PMC/PMC11759950).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Fig. 4 shows phagocytic adhesion rings (PARs) around surface-bound beads and *E. coli* in three kinds of macrophage. Panel (d) is a set of violin plots, one per cell type and particle. The caption reads: "Average fluorescence intensities of integrin tension signals in PARs in response to single surface-bound particles. Each point represents an individual PAR. Each experiment in (a, b, c) was repeated three times independently with similar results. Data in (d) are collected from three independent experiments. Source data are provided in the Source Data file."

The Results section "PARs were consistently formed in all tested macrophages" says: "The average fluorescence intensities of force signals in PARs were quantified and displayed in Fig. 4d. The PAR force signals to a certain particle type are at comparable levels across different cell species, indicating that these macrophages respond similarly to the surface-bound particles."

The Methods ("Microscopy and data processing") say that "Image processing and analysis were conducted using the software (NIS-element) provided with the microscope combined with self-compiled MatLab code", and ("Quantification and statistical analysis") "All the data were analyzed by ImageJ or Matlab codes and plotted with Graphpad prism." The Data availability statement says: "All data supporting the findings of this study are included within the article and its supplementary files." The article's text does not mention simulated, random or synthetic values.

Sheet "Fig 4d" of `41467_2025_56404_MOESM11_ESM.xlsx` (Source Data) has three blocks of four columns (headers "Monocyte-induced macrophages", "THP-1 macrophages", "RAW macrophages"; sub-columns "0.3 μm", "1.1 μm", "3.0 μm", "E. coli"), one integer per row, starting at row 19. `PMC11759950-phagocytic-ring-intensities.csv` transcribes all 12 columns, with `sheet_row` the Excel row number.

## Finding

The four monocyte columns come from one program like this (MATLAB's default stream; NumPy gives the same numbers):

```matlab
rng('default');                                   % Mersenne Twister, seed 5489
rand(278,1);                                      % 278 draws taken before the first block
b = @(n,lo,hi) round(lo + (hi-lo)*rand(n,1));     % = round(np.random.uniform(lo, hi, n))
c03  = [b(25,3500,10500);  b(25,4000,12000);  b(25,2500,7500);   b(15,2500,17500)];   % 0.3 μm, rows 19-108
c11  = [b(25,8500,25500);  b(25,9000,27000);  b(25,7500,22500);  b(15,15000,45000)];  % 1.1 μm
c30  = [b(25,6500,19500);  b(25,9000,27000);  b(25,7500,22500);  b(15,10000,30000)];  % 3.0 μm
rand(220,1);                                      % 220 draws not in this sheet
ecol = [b(25,6500,19500);  b(25,7500,22500);  b(15,6000,18000)];                      % E. coli, rows 19-83
```

- Each column is built from blocks of 25 rows (the last block of 15 rows), and each block has its own range. Fourteen of the 15 ranges are a round centre ± 50% (for example 7000 ± 3500); the last block of the 0.3 μm column is 10000 ± 75%. All centres are multiples of 1000.
- The ranges are the roundest `[low, high]` that reproduce every value of the block; they come from fitting the published numbers, not from anything the paper states.
- The values are integers and equal the generated value rounded to the nearest integer. Rounding down instead matches only 170 of 335.
- The blocks follow each other with no gap inside the bead columns (0.3 μm at stream positions 278-367, 1.1 μm at 368-457, 3.0 μm at 458-547), then 220 draws are skipped and *E. coli* occupies 768-832.
- The paper does not say these values were simulated; it describes them as intensities measured in individual PARs.

Run `python replay.py`; it prints, last line:

```
335 of 335 published values reproduced (round of np.random.uniform, seed 5489).
```

`octave --no-gui --quiet replay.m` prints `335 of 335 published values reproduced in MATLAB/Octave.` The block table is in the Technical notes.

## Published vs generated values

Generated values are rounded to integers, as printed. First and last rows of each block (all 335 rows, with unrounded generated values and differences, are in `compare.csv`); the *E. coli* column ends at row 83.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">0.3 μm</th><th colspan="2">1.1 μm</th><th colspan="2">3.0 μm</th><th colspan="2">E. coli</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>19</td><td>8391</td><td>8391</td><td>11159</td><td>11159</td><td>12628</td><td>12628</td><td>10895</td><td>10895</td></tr>
<tr><td>43</td><td>3797</td><td>3797</td><td>22402</td><td>22402</td><td>14765</td><td>14765</td><td>18076</td><td>18076</td></tr>
<tr><td>44</td><td>4572</td><td>4572</td><td>13693</td><td>13693</td><td>26013</td><td>26013</td><td>19484</td><td>19484</td></tr>
<tr><td>68</td><td>7334</td><td>7334</td><td>14853</td><td>14853</td><td>20620</td><td>20620</td><td>13038</td><td>13038</td></tr>
<tr><td>69</td><td>5784</td><td>5784</td><td>9084</td><td>9084</td><td>14692</td><td>14692</td><td>14220</td><td>14220</td></tr>
<tr><td>83</td><td>2763</td><td>2763</td><td>17066</td><td>17066</td><td>12987</td><td>12987</td><td>15383</td><td>15383</td></tr>
<tr><td>93</td><td>5832</td><td>5832</td><td>17517</td><td>17517</td><td>15381</td><td>15381</td><td></td><td></td></tr>
<tr><td>94</td><td>10587</td><td>10587</td><td>40332</td><td>40332</td><td>20607</td><td>20607</td><td></td><td></td></tr>
<tr><td>108</td><td>17225</td><td>17225</td><td>38542</td><td>38542</td><td>18848</td><td>18848</td><td></td><td></td></tr>
</table>

## Supporting observations

`python checks.py` prints these.

1. All 335 monocyte values lie inside the `[low, high]` of their block (observed minima and maxima per block are listed; for example 2577 in a block with low 2500, 42480 in a block with high 45000).
2. The block means sit close to the block centres. The z-scores of the 15 block means, against the spread of a mean of independent uniform draws, are all below 1.1 in size, and their squares sum to 2.83 (about 15 would be expected for independent uniform draws; the chance of a sum this small is about 0.0003 for 15 degrees of freedom, from `checks.py` with scipy). The block means follow from the generator's output at those stream positions; we do not know why they are this close to round centres.
3. The monocyte columns hold 90, 90, 90 and 65 values; the THP-1 and RAW columns hold 100, 100, 100 and 50. All 12 columns are integer-valued.
4. The Fig. 4 caption gives no n, mean, SD or test for panel (d), and the text gives no number from it, so there is no printed summary to recompute. The column means are similar across the three cell types (for example 1.1 μm: 18593, 20465 and 20249), as the text says.
5. The monocyte 1.1 μm column has a 15-row block drawn from `[15000, 45000]` at rows 94-108 (mean 30565), against 14613-17095 in the three blocks above it. The corresponding rows of the THP-1 and RAW columns show no such step (`checks.py` section 4).

## Not explained

- **THP-1 and RAW columns of Fig 4d** (700 values, 100, 100, 100, 50 per cell type): not reproduced. `rngdetect screen --gpu --deep` on those eight columns found nothing against any indexed generator and seed (`screen/`, `THP-1.csv`, `RAW.csv`), and a correlation scan of the first 15 values of each column against the first 20,000 draws of seed 5489 found no match. The correlation scans are `screen/scan_first15.py` and `screen/scan_all_sheets.py` (output saved next to them; the second scans every numeric column of all 25 sheets of the Source Data file against seed 5489, blocks of 12 values, 30,000 draws, and lists columns whose best window correlates above 0.97: the four monocyte columns at 0.99999999, and two columns (Fig 1g K, Fig 2d D) at 0.972, which is what chance gives when the best of 30,000 windows is taken for each 12-value block).
- **The 278 draws before the first block and the 220 draws between the 3.0 μm and *E. coli* columns.** No published value in the workbook that we could find uses them; they could have been consumed by values that are not in the file, or by the THP-1 and RAW data being produced in some other way.
- **How the per-block ranges were chosen**, and why the 0.3 μm last block is ±75% while the other last blocks are ±50%.
- **Whether the violin plots of Fig. 4d are drawn from these cells.** The Source Data file and the caption say so, but we have not compared the plot with the cells beyond a visual look at the shapes.

## Open checks

- Compare Fig. 4d's plotted points with the sheet (the published figure is a raster image).
- The 2023 bioRxiv preprint of this work ("Macrophages form integrin-mediated adhesion rings to pinch off surface-bound objects for phagocytosis", 10.1101/2023.08.01.551462) was not downloaded; whether it shows an earlier version of Fig. 4d is unchecked.
- The raw microscopy data behind the intensities are not in the Source Data file.

## Technical notes

- The stream is NumPy's legacy `RandomState` (Mersenne Twister, MT19937) seeded with 5489, which is also MATLAB's default stream; one double uses two 32-bit words, and `random_sample` and MATLAB's `rand` give identical doubles. Stream positions count doubles.
- `np.random.uniform(low, high, n)` equals `low + (high - low) * random_sample(n)`; this is the form the replay scripts use.
- The blocks (stream positions are 0-based draws):

| column | rows | n | stream positions | `[low, high]` |
|---|---|---|---|---|
| 0.3 μm | 19-43 | 25 | 278-302 | [3500, 10500] |
| 0.3 μm | 44-68 | 25 | 303-327 | [4000, 12000] |
| 0.3 μm | 69-93 | 25 | 328-352 | [2500, 7500] |
| 0.3 μm | 94-108 | 15 | 353-367 | [2500, 17500] |
| 1.1 μm | 19-43 | 25 | 368-392 | [8500, 25500] |
| 1.1 μm | 44-68 | 25 | 393-417 | [9000, 27000] |
| 1.1 μm | 69-93 | 25 | 418-442 | [7500, 22500] |
| 1.1 μm | 94-108 | 15 | 443-457 | [15000, 45000] |
| 3.0 μm | 19-43 | 25 | 458-482 | [6500, 19500] |
| 3.0 μm | 44-68 | 25 | 483-507 | [9000, 27000] |
| 3.0 μm | 69-93 | 25 | 508-532 | [7500, 22500] |
| 3.0 μm | 94-108 | 15 | 533-547 | [10000, 30000] |
| *E. coli* | 19-43 | 25 | 768-792 | [6500, 19500] |
| *E. coli* | 44-68 | 25 | 793-817 | [7500, 22500] |
| *E. coli* | 69-83 | 15 | 818-832 | [6000, 18000] |

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'Monocyte-induced macrophages' | `np.random.seed(5489)`, then `3500 + 7000 * np.random.random_sample(303)` | `rng('default')`, then `3500 + 7000 * rand(303, 1)` | 278–302 | 25 of 25 |
| F1B2 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'Monocyte-induced macrophages' | `np.random.seed(5489)`, then `4000 + 8000 * np.random.random_sample(328)` | `rng('default')`, then `4000 + 8000 * rand(328, 1)` | 303–327 | 25 of 25 |
| F1B3 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'Monocyte-induced macrophages' | `np.random.seed(5489)`, then `2500 + 5000 * np.random.random_sample(353)` | `rng('default')`, then `2500 + 5000 * rand(353, 1)` | 328–352 | 25 of 25 |
| F1B4 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '1.1 μm' | `np.random.seed(5489)`, then `8500 + 17000 * np.random.random_sample(393)` | `rng('default')`, then `8500 + 17000 * rand(393, 1)` | 368–392 | 25 of 25 |
| F1B5 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '1.1 μm' | `np.random.seed(5489)`, then `9000 + 18000 * np.random.random_sample(418)` | `rng('default')`, then `9000 + 18000 * rand(418, 1)` | 393–417 | 25 of 25 |
| F1B6 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '1.1 μm' | `np.random.seed(5489)`, then `7500 + 15000 * np.random.random_sample(443)` | `rng('default')`, then `7500 + 15000 * rand(443, 1)` | 418–442 | 25 of 25 |
| F1B7 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '3.0 μm' | `np.random.seed(5489)`, then `6500 + 13000 * np.random.random_sample(483)` | `rng('default')`, then `6500 + 13000 * rand(483, 1)` | 458–482 | 25 of 25 |
| F1B8 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '3.0 μm' | `np.random.seed(5489)`, then `9000 + 18000 * np.random.random_sample(508)` | `rng('default')`, then `9000 + 18000 * rand(508, 1)` | 483–507 | 25 of 25 |
| F1B9 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '3.0 μm' | `np.random.seed(5489)`, then `7500 + 15000 * np.random.random_sample(533)` | `rng('default')`, then `7500 + 15000 * rand(533, 1)` | 508–532 | 25 of 25 |
| F1B10 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'E. coli' | `np.random.seed(5489)`, then `6500 + 13000 * np.random.random_sample(793)` | `rng('default')`, then `6500 + 13000 * rand(793, 1)` | 768–792 | 25 of 25 |
| F1B11 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'E. coli' | `np.random.seed(5489)`, then `7500 + 15000 * np.random.random_sample(818)` | `rng('default')`, then `7500 + 15000 * rand(818, 1)` | 793–817 | 25 of 25 |
| F1B12 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'Monocyte-induced macrophages' | `np.random.seed(5489)`, then `2500 + 15000 * np.random.random_sample(368)` | `rng('default')`, then `2500 + 15000 * rand(368, 1)` | 353–367 | 15 of 15 |
| F1B13 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '1.1 μm' | `np.random.seed(5489)`, then `15000 + 30000 * np.random.random_sample(458)` | `rng('default')`, then `15000 + 30000 * rand(458, 1)` | 443–457 | 15 of 15 |
| F1B14 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column '3.0 μm' | `np.random.seed(5489)`, then `10000 + 20000 * np.random.random_sample(548)` | `rng('default')`, then `10000 + 20000 * rand(548, 1)` | 533–547 | 15 of 15 |
| F1B15 | 41467_2025_56404_MOESM11_ESM.xlsx [Fig 4d], column 'E. coli' | `np.random.seed(5489)`, then `6000 + 12000 * np.random.random_sample(833)` | `rng('default')`, then `6000 + 12000 * rand(833, 1)` | 818–832 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PMC11759950-phagocytic-ring-intensities.csv` | all 12 columns of sheet "Fig 4d" (rows 19-118), transcribed, with `sheet_row` = Excel row |
| `replay.py` | regenerates the four monocyte columns with NumPy, compares every cell, writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave (the file is the Octave state for MATLAB's default stream) |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, generated (exact) and diff for each of the 335 values |
| `screen/` | `rngdetect screen` output for the THP-1 and RAW columns (no match) |
| `requirements.txt`, `.gitignore` | `numpy`; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This research was supported by the National Institute of General Medical Sciences (R35GM128747) awarded to X.W."
