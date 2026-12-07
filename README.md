# GWRFS Approach to Predict Corn Yield in the US Corn Belt

**Paper:** Khan, Li & Maimaitijiang (2022), *A Geographically Weighted Random Forest Approach to Predict Corn Yield in the US Corn Belt*, Remote Sensing 14, 2843. https://doi.org/10.3390/rs14122843

**Group 25:** Muhammad Umair Ahmad (24i-2545), Hajira Gul (24i-2081).
Machine Learning, Semester 5, Fall 2026, FAST-NUCES.

---

## Overview

This repository contains two phases of work that extend and evaluate the Geographically Weighted Random Forest (GWRFR) model for county-level corn yield prediction in the US Corn Belt.

| Phase | Focus | Key Notebook |
|-------|-------|--------------|
| **Phase 1** | Reproduce GWRFR and baseline models (MLR, PLSR, SVR, DTR, RFR) using manual NumPy implementations on independently extracted data. Random 70/30 split only. | `Phase 1/main_all_models.ipynb` |
| **Phase 2** | Rigorous evaluation under spatial, temporal, and uncertainty-aware regimes. GWRFR ablation, spatial alternatives, early-season forecasting, conformal prediction, and explainability. | `Phase 2/merged.ipynb` |

The Phase 2 paper is available at `Phase 2/Research_article.pdf` and `Phase 2/research_paper.tex`.

---

## Dataset

- **Scope:** 2006–2020, 12 states (AR, IL, IN, IA, KS, MN, MO, NE, ND, OH, SD, WI)
- **Records:** 12,354 county-year observations from 983 counties (complete cases)
- **Target:** NASS grain yield converted to MT/ha (1 BU/ACRE = 0.0628 MT/ha)
- **Predictors (131 total):**
  - 11 gSSURGO soil properties (0–100 cm)
  - 24 MODIS vegetation indices (NDVI + EVI, 12 windows each)
  - 12 MODIS GPP values (12 windows)
  - 84 PRISM climate variables (7 variables × 12 windows)

Dynamic features are actual county measurements from Google Earth Engine (TIGER/2018 counties, same-year CDL corn class). Soil properties are rebuilt from original gSSURGO tables.

---

## Phase 1 — Model Reproduction

**Notebook:** `Phase 1/main_all_models.ipynb`

Six models implemented manually with NumPy (no scikit-learn for model logic):
- Multiple Linear Regression (MLR)
- Partial Least Squares Regression (PLSR)
- RBF ε-SVR (pairwise dual solver)
- Decision Tree Regressor (CART)
- Random Forest Regressor (RFR)
- Geographically Weighted Random Forest (GWRFR) — fixed approximation

**Validation:** Single random 70/30 county-year split (seed 42). PLSR, SVR, DTR, RFR use 10-fold manual CV without shuffling.

**Outputs:** `Phase 1/results/notebook/full/` — metrics, predictions, feature importance, figures, parameter selections.
**Report:** `Phase 1/report.pdf` (compiled from `report.tex`).

---

## Phase 2 — Rigorous Evaluation

**Notebook:** `Phase 2/merged.ipynb`

### Validation Regimes (frozen splits, seed 42)
1. **Random 70/30** — 8,647 train / 3,707 test county-years
2. **Spatial (5-fold county-grouped)** — ~2,471 rows per fold, zero county overlap
3. **Temporal (forward)** — Train 2006–2016, Calibrate 2015–2016, Test 2017–2020
4. **LOYO 2012 drought** — Calibrate 2010–2011, Test 2012
5. **LOYO 2019 flood** — Calibrate 2017–2018, Test 2019

### Studies

| Study | Description |
|-------|-------------|
| **Spatial / GWRFR Ablation** | Six steps: base → feature subsampling → Haversine distance → county-distinct neighbourhoods → CV-tuned bandwidth/blend → linear year detrending. Uses scikit-learn. |
| **Spatial Alternatives** | GWSVR (local SVR), GBDT, GBDT+IDW, GBDT+Detrend+IDW. |
| **Early-Season Forecasting** | Five horizons (June–Harvest), three feature sets (Raw / Raw+Eng / Raw+Eng+Detrend). Models: RFR, SVR, GBDT from scratch (NumPy). |
| **Conformal Prediction** | Three 90% methods: Standard Split, Spatial Haversine, Residual-Normalised. Stress-tested on 2012 drought and 2019 flood. |
| **Explainability** | Held-out permutation importance (10 repeats), grouped by feature group (soil, vegetation, GPP, climate) and sub-region (Western Plains, Core/Northern, Southern). State/county error tables. |

### Key Results

| Regime | Best Model | RMSE (MT/ha) |
|--------|------------|--------------|
| Random | SVR | 0.628 |
| Unseen County | SVR | 0.641 |
| Future Years | GBDT + Spatial IDW | 1.086 |
| 2012 Drought (H5) | GBDT (residual-norm) | 1.62 (coverage 89%) |
| 2019 Flood (H5) | Standard conformal | 1.15 (coverage 82%) |

- **Ablation:** Feature subsampling and county-distinct neighbourhoods give clearest gains. CV-tuned bandwidth (k=30, α=0.75) reduces future-year RMSE to 1.139. Detrending reverses bias (−0.50 → +0.44) and lowers MAE by 8.8%.
- **Lead time:** Detrended GBDT at early August (1.154 MT/ha) ≈ raw RFR at harvest (1.159 MT/ha) — ~2 months useful lead time.
- **Conformal:** No method reaches 90% coverage on future years (74–86%). Residual-normalised restores drought coverage (81–89%) but widens intervals ~60%. Standard method works best for flood.
- **Drivers:** July EVI (`evi_07`, ΔRMSE = 0.377) is the top feature. Vegetation dominates in all sub-regions, strongest in Western Plains (grouped ΔRMSE 1.64).

**Figures:** `Phase 2/results/figures/` (PNG + PDF)
**Tables:** `Phase 2/results/*.csv`
**Paper:** `Phase 2/Research_article.pdf`

---

## Installation

### Phase 1
```bash
cd "Phase 1"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook main_all_models.ipynb
```
- Python 3.13 recommended for accelerated (Numba) path; Python 3.14 works for NumPy fallback.
- Kernel: select Anaconda Python 3.13 if available.

### Phase 2
```bash
cd "Phase 2"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pandas scikit-learn matplotlib scipy joblib
jupyter notebook merged.ipynb
```
- Uses scikit-learn for spatial study; from-scratch NumPy models for forecasting/conformal/XAI.
- Random seed 42 everywhere.

---

## Reproducing Results

### Phase 1
Open `Phase 1/main_all_models.ipynb`, set `RUN_MODE = "full"`, run all cells. The notebook retains completed full-run outputs. Check mode (`RUN_MODE = "check"`) runs on 80 records with reduced grids.

### Phase 2
Open `Phase 2/merged.ipynb`, run all cells. `USE_CACHE = True` by default (loads saved CSVs). Set `USE_CACHE = False` to retrain everything. The notebook generates all tables, figures, and CSV outputs under `Phase 2/results/`.

---

## Directory Structure

```
.
├── Phase 1/
│   ├── main_all_models.ipynb          # Main notebook (all models)
│   ├── requirements.txt
│   ├── report.tex / report.pdf        # Final report
│   ├── PHASE1_AUDIT.md                # Requirements mapping
│   ├── data/
│   │   ├── raw/nass_states/           # Original state CSVs
│   │   └── processed/                 # Built by notebook
│   ├── results/
│   │   └── notebook/full/             # Current manual experiment outputs
│   └── data_acquisition/
│       ├── README.md                  # Source URLs, IDs, hashes
│       └── *.json                     # Download manifests
│
├── Phase 2/
│   ├── merged.ipynb                   # Main notebook (all studies)
│   ├── research_paper.tex             # LaTeX source
│   ├── Research_article.pdf           # Compiled paper
│   ├── data/
│   │   └── corn_belt_modeling_dataset.csv
│   ├── results/
│   │   ├── splits/                    # Frozen split indices
│   │   ├── figures/                   # PNG + PDF figures
│   │   └── *.csv                      # All metrics, predictions, importance
│   └── 00_setup_splits.ipynb          # Creates frozen splits (seed 42)
│
└── README.md                          # This file
```

---

## Code Availability

- Phase 1: `Phase 1/main_all_models.ipynb` (single notebook, no external model libraries)
- Phase 2: `Phase 2/merged.ipynb` (single notebook)
- Paper: https://github.com/Hajira-Gul/GWRFS-Approach-to-Predict-Corn-Yield-in-the-US-Corn-Belt

---

## Limitations (Summary)

- Single seed/split; no confidence intervals. Small differences (<0.03 MT/ha) not significant.
- Future test period is only 4 years (2017–2020), includes 2019 flood.
- Mixed implementations: spatial study uses scikit-learn; forecasting uses from-scratch NumPy.
- Ablation uses cheaper forests (60 trees) and runs only on future-year regime.
- Bandwidth tuning hit grid edge (k=30) and was done before detrending.
- Baseline RFR and GWRFR have identical future-year scores to 3 decimals (unexplained).
- Detrending applied in conformal/XAI but raw GBDT is more accurate at harvest.
- Leave-one-state-out split created but not used in experiments.
- Conformal calibration on whole years violates exchangeability assumption.

---

## References

1. Khan et al. (2022) — Base GWRFR paper
2. Roberts et al. (2017) — Cross-validation for spatial/temporal data
3. Vovk et al. (2005), Lei et al. (2018) — Conformal prediction
4. Breiman (2001) — Random forests
5. Friedman (2001) — Gradient boosting
6. Brunsdon et al. (1996) — Geographically weighted regression
7. Georganos et al. (2021) — Geographical random forests

Full bibliography in `Phase 2/research_paper.tex` and `Phase 1/report.tex`.