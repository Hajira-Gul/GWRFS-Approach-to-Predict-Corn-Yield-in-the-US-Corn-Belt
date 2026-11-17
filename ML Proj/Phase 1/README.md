# Phase 1 — US Corn Belt yield prediction

**Paper 1:** Khan, Li & Maimaitijiang (2022), *A Geographically Weighted Random
Forest Approach to Predict Corn Yield in the US Corn Belt*, Remote Sensing 14,
2843. https://doi.org/10.3390/rs14122843

**Group 25:** Muhammad Umair Ahmad (24i-2545), Hajira Gul (24i-2081).
Machine Learning, Semester 5, Fall 2026, FAST-NUCES.

This package implements six models manually with NumPy across the paper's five predictor groups.
No scikit-learn or other machine-learning model library is used.
It uses independently extracted measurements, including all 120 dynamic features
and 11 official soil properties. It is an adaptation of the paper, not an exact
replication of the authors' processed data or R SpatialML implementation.
`PHASE1_AUDIT.md` maps the submission requirements to evidence and limitations.

## Run the single notebook

Open `main_all_models.ipynb`, select the installed Anaconda Python 3.13 kernel, and
choose **Run All**. From the workspace root you can also launch Jupyter with:

```bash
/opt/anaconda3/bin/jupyter notebook "Phase 1/main_all_models.ipynb"
```

The notebook contains all cleaning, preprocessing, model, evaluation, plotting
and figure-generation code. It requires no other project code files. It rebuilds
the processed data directly from the downloaded county CSVs, saves the data, then
reloads it for modeling. Training requires no internet or Earth Engine login.

The full 30-experiment run is already complete and its notebook outputs are retained.
Leave `RUN_MODE = "full"` to reproduce it. The accelerated experiment took about
30 minutes on this computer; the NumPy fallback is slower.
Use `"check"` for an 80-record real-data execution check with reduced grids and
10-tree forests. It still exercises all 30 combinations and 10-fold tuning;
those outputs are labelled and are not full scientific results. The notebook retains outputs from the completed full run.

Notebook outputs are separate from the earlier baseline:

- `data/processed/notebook/full/`: rebuilt inputs, exclusions, missing-value audit
  and source hashes.
- `results/notebook/full/`: saved settings, split, verified metrics and comparisons.
- `results/notebook/full/{soil,vi,gpp,climate,full}/`: predictions, tuning results,
  yearly errors, selected parameters, feature importance and figures.
- `report.tex` and `report.pdf`: the separate final report written from the completed
  full run. The notebook contains no report-generation or LaTeX compiler code.

Check mode uses corresponding `check` folders. All five groups use the same
complete-case cohort and shared 70/30 split. Scalers are fitted inside training
folds. The supplied report uses the completed full run, not check-mode outputs.

## Reports and historical artifacts

`report.tex` and `report.pdf` contain the completed full manual experiment.
The root `results/*.csv`/figures are historical seven-feature baseline outputs
from the earlier library implementation. Current manual results live only in
`results/notebook/full/`. Historical baseline tables must not be substituted
for the new manual experiments. The notebook does not write or compile LaTeX.

## Install on another computer

Python 3.13 is recommended for the accelerated implementation; this full run
uses the installed Anaconda Python 3.13.5 environment. The Python 3.14 `.venv`
can run the NumPy fallback.
From the `Phase 1` directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook main_all_models.ipynb
```

`requirements.txt` contains only the notebook dependencies. Installed versions
are saved automatically with each run. Superseded environment lists were removed.
The completed run used the installed Anaconda Python 3.13 environment with
Numba to compile the handwritten numerical loops. On this computer, select
`/opt/anaconda3/bin/python` as the notebook kernel for that accelerated path.
Numba is a compiler, not a model implementation. The NumPy fallback also runs,
but full tuning is slower. For optional acceleration on another computer, install Numba in a supported
Python environment with `python -m pip install numba`. Exact versions observed
on this computer are recorded in the saved run settings.

The standalone `report.tex` references saved PNGs using relative paths under
`results/notebook/full/`. Compile it from `Phase 1` with `pdflatex report.tex`
twice when editing the report. The supplied PDF is already compiled. The
notebook itself needs no LaTeX installation. The report is static: if experiments
change, update its tables and discussion to match the new saved results.

## Dataset and preprocessing

The historical scope is 2006–2020 in Arkansas, Illinois, Indiana, Iowa, Kansas,
Minnesota, Missouri, Nebraska, North Dakota, Ohio, South Dakota and Wisconsin.
The verified assembled dataset contains **12,354 county-year records from 983
counties in 12 states**. Complete-case filtering removes 118 of the 12,472 joined
yield records. Exact exclusions and per-column missing counts are saved in the
dataset metadata; these counts differ from the original paper.

| Group | Predictors | Source |
|---|---:|---|
| Soil | 11 | Official USDA state gSSURGO databases, 0–100 cm |
| Vegetation indices | 24 | MODIS/006/MOD13Q1 NDVI + EVI, 12 windows each |
| GPP | 12 | MODIS/006/MOD17A2H, 12 aggregated windows |
| Climate | 84 | PRISM AN81d, 7 variables × 12 windows |
| Full | 131 | All the above |

NASS supplies annual county grain yield, converted from BU/ACRE to MT/ha using
0.0628. Original state CSVs plus the separately downloaded Arkansas source yield
`nass_yield_extended.csv`. Michigan from the original exports is excluded from
the paper's study geography. Duplicate/combined counties and nonnumeric yields
are excluded. Source zero yields are retained, not silently replaced.

Dynamic features are actual county measurements exported using Earth Engine
TIGER/2018 counties and same-year CDL corn class 1. Fractional corn coverage
weights averages on each predictor's native grid. MODIS scale is 0.0001;
NDVI/EVI retain SummaryQA ≤ 1; GPP retains good MODLAND quality and raw values
0–3000. Twelve windows start April 1; eleven last 16 days and the final shorter
window ends October 1. GPP sums native 8-day composites by their start timestamps;
precipitation sums daily values; indices/temperatures/VPD use means. These are
explicit extraction choices, not claims about unspecified author settings.
Early CDL coverage limitations are handled through missing values, with no
silent substitution of a later year's mask.

Soils are rebuilt from original gSSURGO tables. Horizon properties use observed
0–100 cm thickness weights, then component percentages and native county-overlap
acres. SOC/AWS use official Valu1 `soc0_100`/`aws0_100` stock fields. Soil averages
cover **all county soil map units**, not a CDL mask. Each property's weights are
normalized over valid observations; per-property area coverage is saved. SOC is
g C/m², AWS mm, hydraulic conductivity µm/s, bulk density g/cm³, clay/sand percent,
CEC meq/100 g and water-content fractions cm³/cm³. Per-state JSON files document
all conversions. The 1,046-county soil source table has all 11 properties.

The builder validates one-to-one county-year joins and many-to-one soil joins,
then performs complete-case filtering. No invented measurements, environmental
imputation or categorical encoding is used. Year/state are metadata; coordinates
select local neighbours and are not ordinary forest predictors.

## Experimental protocol and limits

Seed 42; random 70/30 **county-year** split. PLSR, SVR, DTR and RFR use 10-fold
manual folds without shuffling and mean validation MSE selection. Two independent
folds run concurrently. Kernel reuse, increasing-C warm starts, exact tree pruning
and seeded forest-prefix reuse retain the full candidate grids. Scaling is
fitted manually within each training fold; fixed GWRFR scaling uses training data
only. Splits and R²/RMSE/MAE are also computed manually. Grids, selected parameters and environment recording are in the notebook.

MLR uses NumPy least squares with an intercept. PLSR uses PLS1 deflation with
training-only centering/scaling. RBF epsilon-SVR uses a pairwise dual solver with
box/equality constraints, KKT tolerance 0.001, a 1,000,000-iteration safety limit and an explicit failure
on nonconvergence. A 1e-10 zero-coefficient tolerance prevents floating-point
subgradient errors on repeated inputs. Its dense training kernel is about 600 MB at full size, plus
working arrays. CART tests all distinct split thresholds with weighted SSE.
Forests bootstrap rows, use all predictors at each split and average predictions;
the compiled path preserves sorted feature order and counts bootstrap repetitions
with integer multiplicities;
bootstrap row multiplicities count for leaf-size checks. Ties and numerical
choices can differ from former library models. Full grids are retained; check
mode reduces them explicitly and records the actual settings.

MLR is ordinary least squares without a grid. GWRFR is a fixed Python
approximation: 120 nearest training **observations**, 100 trees, depth 15, leaf 2,
bi-square weights, 0.75 local / 0.25 global blending and degree-based distances.
Its bandwidth/blending are not CV tuned or verified equivalent to SpatialML.
Repeated years from one county can appear among those 120 observations.

Moran's I first averages held-out residuals by unique county, then uses inverse-
distance, row-standardized 8NN weights with analytical randomization variance.
It is a pooled descriptive diagnostic, not the paper's exact ArcGIS analysis.

The random split shares counties across training and test years. This evaluates
within-region interpolation, not unseen counties or genuinely future seasons.
Yearly tables are slices of that holdout, not leave-one-year-out experiments.
Current data releases, soil depths/masking, QA/binning and the GWRFR approximation
prevent an exact reproduction claim. The report keeps original-paper benchmarks
separate from actual implementation results.

## Sources and retained files

`data_acquisition/README.md` lists the original source URLs, collection IDs and
aggregation details. Its JSON files retain USDA download identifiers and hashes.
The source tables are already included, so running the notebook needs no account
or download. Acquisition scripts, duplicate model implementations, shell wrappers
and their tests have been removed. `main_all_models.ipynb` is the only project
implementation file.

Submit the `Phase 1` folder with `report.tex` and `report.pdf`. Exclude
the workspace-level `.venv` runtime. Large source archives, extracted databases
and temporary execution checks are not retained. The county tables, provenance,
verified baseline artifacts and environment records remain.
