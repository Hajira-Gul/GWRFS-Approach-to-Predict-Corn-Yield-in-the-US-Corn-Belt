import pandas as pd
from pathlib import Path

RAW  = Path("data/raw")
PROC = Path("data/processed")

# ---------- Yield ----------
y = pd.read_csv(PROC / "nass_yield_clean.csv", dtype={"geoid": str})
print("yield rows:", len(y))

# ---------- GEE features (one CSV per year) ----------
files = sorted((RAW / "corn_gee").glob("corn_features_*.csv"))
print(len(files), "GEE files:", [f.stem[-4:] for f in files])
gee = pd.concat([pd.read_csv(f, dtype={"GEOID": str}) for f in files], ignore_index=True)
gee["geoid"] = gee["GEOID"].str.zfill(5)
gee["year"] = gee["year"].astype(int)
gee["lat"] = pd.to_numeric(gee["INTPTLAT"])
gee["lon"] = pd.to_numeric(gee["INTPTLON"])
prefixes = ("ndvi","evi","gpp","ppt","tmax","tmin","tmean","tdmean","vpdmin","vpdmax")
keep = ["geoid", "year", "lat", "lon"] + [c for c in gee.columns if c.split("_")[0] in prefixes]
gee = gee[keep]
print("GEE rows:", len(gee))

# ---------- Soil (one row per county) ----------
soil = pd.read_csv(RAW / "soil.csv", dtype={"GEOID": str})
soil["geoid"] = soil["GEOID"].str.zfill(5)
soil = soil[["geoid","clay","sand","phh2o","soc","bdod","cec","field_capacity"]].copy()

soil["clay"]  = soil["clay"] / 10      # g/kg -> %
soil["sand"]  = soil["sand"] / 10
soil["phh2o"] = soil["phh2o"] / 10     # pH x10 -> pH
soil["soc"]   = soil["soc"] / 10
soil["bdod"]  = soil["bdod"] / 100     # cg/cm3 -> g/cm3
soil["cec"]   = soil["cec"] / 10       # mmol(c)/kg -> meq/100 g
soil = soil.rename(columns={"phh2o": "ph", "bdod": "bulk_density"})
print(soil.describe().T[["min","mean","max"]])

# ---------- Merge ----------
df = y.merge(gee, on=["geoid", "year"], how="inner").merge(soil, on="geoid", how="left")
print("rows after merge:", len(df))

print(df.isna().sum().sort_values(ascending=False).head(10))   # where are the gaps?
n0 = len(df)
df = df.dropna()
print(f"dropped {n0 - len(df)} rows with missing values; final rows: {len(df)}")
print("counties:", df["geoid"].nunique(), "| years:", sorted(df["year"].unique()))
print("duplicate county-years:", df.duplicated(["geoid", "year"]).sum())

df.to_csv(PROC / "merged_data.csv", index=False)
print("Saved", PROC / "merged_data.csv")