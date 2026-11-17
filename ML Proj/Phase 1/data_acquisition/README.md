# Dataset sources and provenance

All required county tables are included. `main_all_models.ipynb` rebuilds the
modeling dataset directly from them, without authentication or other scripts.
Download scripts were removed after acquisition at the user's request. The links
and manifests below preserve source access information.

## Original sources

- NASS yields: https://quickstats.nass.usda.gov/ and the public bulk source at
  https://www.nass.usda.gov/datasets/index.php . The downloaded current source is
  recorded in `data/raw/nass_additional/source_manifest.json`, including SHA-256.
  The small Arkansas CSV contains 411 county-year yields / 39 counties. It is
  combined with original local yields in `nass_yield_extended.csv`.
- gSSURGO: https://www.nrcs.usda.gov/resources/data-and-reports/gridded-soil-survey-geographic-gssurgo-database .
  `gssurgo_sources.json` records the official USDA state archive identifiers.
  All 12 study states were downloaded. Original archives were removed after
  validation; `gssurgo_download_manifest.json` preserves their sizes and hashes.
  Derived per-state
  county CSVs, units, coverage and metadata are in `data/raw/gssurgo_county/`.
  The combined source has 1,046 counties and 11 nonmissing soil properties.
- County extraction geometry: Earth Engine `TIGER/2018/Counties`. The unused
  generalized Census boundary archive was removed.
- NDVI/EVI: `MODIS/006/MOD13Q1`, 250 m, 16 days.
- GPP: `MODIS/006/MOD17A2H`, 500 m, native 8 days, aggregated into declared windows.
- Climate: `OREGONSTATE/PRISM/AN81d`, daily, 4 km nominal; seven climate bands.
- Corn masking: `USDA/NASS/CDL`, same-year corn class 1, fractional coverage.

Official historical catalog references:
https://developers.google.com/earth-engine/datasets/catalog/MODIS_006_MOD13Q1
https://developers.google.com/earth-engine/datasets/catalog/MODIS_006_MOD17A2H
https://developers.google.com/earth-engine/datasets/catalog/OREGONSTATE_PRISM_AN81d
https://developers.google.com/earth-engine/datasets/catalog/USDA_NASS_CDL

The live access check verified the older historical assets. **The current 061
MOD17A2H collection returned zero images for 2006–2020**; changing only the
collection version would produce empty exports. Keep source IDs frozen or
explicitly validate/document an alternative. Current source releases and county
selection differ from the authors' original table.

## Included county tables

- `data/raw/nass_states/` plus `data/raw/nass_additional/Arkansas_crop.csv`: yield sources.
- `data/raw/environmental_features/`: 45 main-region environmental exports.
- `data/raw/environmental_arkansas/`: 45 Arkansas environmental exports.
- `data/raw/gssurgo_county/`: 12 per-state county soil tables, metadata and combined table.

Each environmental family has all 15 years, 2006–2020. The notebook checks that
inventory and unique county-year keys before joining. The final complete-case
cohort has 12,354 records, 983 counties and 131 predictors. Source manifests and
`results/data_acquisition_verification.json` preserve acquisition evidence.

## Extraction choices

The included CSVs are derived county measurements, not original rasters. Dynamic
features use 12 April–September windows, upstream MODIS QA/scales, precipitation
and GPP sums, and means for the other variables. Same-year corn fractions weight
native-grid measurements. Missing early coverage is not replaced with future masks.
Soils use 0–100 cm thickness, component percentage and county-overlap area weights.
SOC/AWS use official Valu1 stock fields. These are all-county soil means, not
corn-masked soil averages. Units and coverage are retained beside the tables.

To obtain new raw source data, use the official links above. New Earth Engine
extraction requires a registered project and authentication; access guidance is
https://developers.google.com/earth-engine/guides/access . The historical exports
are already included and need no live access. Current product releases may differ.
The notebook documents these upstream choices and does not claim to recreate the
raster extraction or the authors' exact processed table.
