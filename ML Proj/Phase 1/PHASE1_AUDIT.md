# Phase 1 submission audit — 17 November 2026

## Completed full experiment

All **30 manual model/group experiments** completed on **12,354 county-years**
from **983 counties, 12 states and 2006–2020**, with 131 combined predictors.
The shared split contains 8,647 training and 3,707 held-out observations, seed 42.
PLSR/SVR/DTR/RFR use the full documented grids with 10-fold tuning. Two independent
folds run concurrently. Actual experiment time was 29.97 minutes on this computer.

The best combined-input model is SVR: **R² = 0.9251, RMSE = 0.6285 MT/ha**.
These are this implementation's held-out results, not the original authors' values.
This is an independent dataset and approximate Python GWRFR implementation;
exact author-data/SpatialML reproduction is not claimed.

## Deliverables

- `main_all_models.ipynb`: the single implementation, with completed full-run
  outputs. It cleans sources, builds/reloads processed data, fits manual models,
  evaluates predictions and saves 15 figures. It contains no report generation
  or LaTeX compiler code.
- `report.tex` and `report.pdf`: the standalone 11-page report using actual full
  results. The PDF was compiled and visually reviewed, with no overfull boxes.
- `results/notebook/full/`: predictions, all metrics, yearly results, full CV
  scores, selected parameters, importances, figures, shared split, settings,
  environment and verified completion record.
- `data/processed/notebook/full/`: the rebuilt dataset, missing-value audit,
  excluded county-years and source hashes. Raw county sources are preserved.
- `README.md`, `requirements.txt`, source documentation and verification records.

Temporary report builders, test runners, preview images and compilation files
were removed. Superseded baseline LaTeX fragments were removed. The notebook is
retained for model/figure reproduction; the only report source is `report.tex`.
Historical baseline result tables elsewhere in `results/` remain separate from
current manual results and are not used in the final report.

## Requirement coverage

| Requirement | Evidence |
|---|---|
| Cover page | Project/paper titles, Group 25, names and roll numbers, course/semester/institution and submission date. |
| Introduction/problem | Yield regression, motivation, objective and geographic context. |
| Base-paper summary | Six model families, five input groups and original findings explained separately. |
| Dataset | Source links, years, geography, row/county counts, target, features and physical units. |
| Preprocessing | Yield filters, validated joins, numeric conversion, complete cases, 118 excluded records and training-fold scaling. Upstream extraction is distinguished from notebook steps. |
| Methodology | Manual least squares, PLS1, epsilon-SVR dual solver, weighted CART, bootstrapped forests and spatial local/global blending. |
| Experimental setup | Seed, split, folds, full grids, selected settings, environment, source/input hashes and runtime. |
| Own results | All 30 actual full-cohort experiments, tables, held-out scatter plots, yearly errors and feature importance. |
| Paper comparison | Separate original/own columns for all five groups; original values checked directly in paper Figures 5–9. |
| Discussion/conclusion | Actual rankings, feature-group differences, local/global comparison, challenges, limits and Phase 2 work. |
| References | Paper DOI, datasets, numerical libraries, Numba compiler and algorithm reference. |
| Reproducible code | Single notebook, included county tables, dependencies, README, exact seed/settings and saved outputs. |

## Verification evidence

`results/notebook_validation.json` records:

- 90 aggregate metric checks against saved predictions.
- 1,350 yearly metric checks.
- 3,750 validation-fold scores and selected-parameter consistency.
- 115 retained source-table hash checks.
- 15 result figures and 30 original-paper comparisons.
- SVR KKT/equality checks, exact candidate-reuse tests and blocked scikit-learn
  imports during the complete run.
- Notebook, processed-data and final PDF/TeX hashes.

NumPy implements the algorithms. Numba compiles the handwritten loops; it does
not supply models. SciPy is used for spatial distances and the normal distribution.
No scikit-learn model, preprocessing, splitting, tuning or metric function is used.

## Scientific limitations

County-year splitting shares counties between train/test years and measures
within-region interpolation. It is not future-year or unseen-county validation.
Yearly errors are slices of the same holdout. Soil is static and county-wide;
dynamic measurements use crop fractions and the documented extraction windows.
Current releases, QA and complete-case filtering differ from exact author inputs.
GWRFR uses 120 nearest training observations, fixed 100-tree/depth-15/leaf-2
forests, a 0.75 local blend and degree distances. It is not verified equivalent
to SpatialML. Its settings also differ from the tuned global forest, so their
comparison is not a controlled test of spatial weighting alone.
