# Phase 2: Spatial and Temporal Corn Yield Evaluation

Phase 2 evaluates county-level corn yield models under random, unseen-county, and future-year validation. It also includes GWRFR ablations, early-season forecasts, conformal prediction intervals, and feature-importance analysis.

## Requirements

- Python 3.10 or newer
- JupyterLab or Jupyter Notebook
- NumPy, pandas, SciPy, scikit-learn, Matplotlib, and joblib

Create an environment from the repository root:

```bash
python -m venv .venv
```

Activate it, then install the packages:

```bash
# macOS or Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install numpy pandas scipy scikit-learn matplotlib joblib jupyterlab
```

The repository does not currently include a Phase 2 `requirements.txt`. The package list above reflects imports used by `merged.ipynb`.

## Dataset

The notebook reads `data/corn_belt_modeling_dataset.csv`. The checked-in dataset contains 12,354 county-year rows for 983 counties in 12 states from 2006 to 2020, with 131 predictors and the county yield target. The source data were independently extracted for Phase 1. See the repository root README and Phase 1 data-acquisition notes for source details.

If the dataset is not included in a copy of this repository, prepare the same county-year table before running the notebook and place it at:

```text
Phase 2/data/corn_belt_modeling_dataset.csv
```

The notebook expects county IDs (`geoid`) and years to align row-for-row with the frozen split file `results/splits/temporal_splits.csv`. Keep that row order unchanged. It checks for 12,354 records and matching county/year keys before proceeding. Do not regenerate or reorder the dataset while using the checked-in splits.

## Run the Experiments

From the repository root, launch Jupyter:

```bash
jupyter lab
```

Open `Phase 2/00_setup_splits.ipynb` to inspect how the frozen split files were prepared. The existing split files are already saved under `results/splits/` and should be used to reproduce the reported runs. Then open and run all cells in `Phase 2/merged.ipynb`.

The notebook detects whether it is running from the repository root or from `Phase 2`. By default, `USE_CACHE = True` loads existing result tables where available and skips those expensive model runs. To rerun model fitting, set `USE_CACHE = False` in the constants cell and execute the notebook from the top. This may take substantially longer.

The notebook writes metrics, predictions, tuning outputs, and figures beneath `Phase 2/results/`. It creates the output directories if needed. Use Python 3.10+ and seed 42 for the documented setup. Exact runtime and minor numerical differences can depend on the operating system and package versions.

## Main Paper Tables and Figures

`merged.ipynb` contains the experiment, summary-table, and plot code in its cells. Run all cells to refresh available result files and figures. The main outputs are:

| Paper content | Result source |
|---|---|
| Baselines by validation regime | `results/runtime_comparison.csv`, `results/all_models_metrics.csv` |
| GWRFR ablation and tuned settings | `results/ablation_gwrfr.csv`, `results/gwrfr_inner_cv_tuning.csv` |
| Spatial model comparisons | `results/all_models_metrics.csv` |
| Lead-time forecasts | `results/leadtime_metrics.csv`, `results/leadtime_predictions.csv` |
| Conformal intervals and extreme-year results | `results/uncertainty_metrics.csv`, `results/uncertainty_extreme_years.csv`, `results/uncertainty_predictions.csv` |
| Feature and regional importance | `results/feature_importance_perm_shap.csv`, `results/regional_importance.csv` |
| County and regional errors | `results/county_errors.csv`, `results/regional_errors.csv` |
| Paper figures | `results/figures/fig1_accuracy_vs_runtime`, `fig2_regime_degradation`, `fig3_leadtime_curve`, `fig3b_conformal_extreme_years`, `fig4_xai_regional_drivers` (PNG and PDF) |

The LaTeX paper is `research_paper.tex`. Compile it from `Phase 2` with a LaTeX installation that includes IEEEtran and the packages used in the source:

```bash
latexmk -pdf research_paper.tex
```

Figure paths in the paper should point to the generated files under `results/figures/`. Check those paths before compiling, since the source may refer to a different figure directory.

## Suggested Folder Layout

The current files already follow a useful separation between data, splits, tabular results, figures, and paper source. A clear target layout is:

```text
Phase 2/
├── README.md
├── notebooks/
│   ├── 00_setup_splits.ipynb
│   └── 01_phase2_experiments.ipynb
├── data/
│   └── corn_belt_modeling_dataset.csv
├── results/
│   ├── splits/
│   ├── tables/
│   └── figures/
├── paper/
│   ├── research_paper.tex
│   └── references.bib
└── requirements.txt
```

This is a suggested organization only. The current notebook expects the existing paths `00_setup_splits.ipynb`, `merged.ipynb`, `data/`, and `results/`; moving files requires updating those paths in the notebook and paper. Use descriptive file names such as `01_phase2_experiments.ipynb`, `future_year_metrics.csv`, and `fig03_leadtime_curve.png` when renaming or reorganizing files.
