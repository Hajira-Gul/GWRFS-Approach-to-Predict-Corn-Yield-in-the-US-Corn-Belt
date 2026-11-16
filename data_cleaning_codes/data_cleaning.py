import pandas as pd, glob, os

# ---------- 1. Load and stack all state files ----------
files = sorted(glob.glob("data/nass_states/*.csv"))
print(f"{len(files)} state files found")

frames = []
for f in files:
    d = pd.read_csv(f, dtype=str)      # keep ANSI codes as text
    frames.append(d)
    print(f, "->", len(d), "rows")

df = pd.concat(frames, ignore_index=True)
print("total rows before filtering:", len(df))

# ---------- 2. Keep county-level, grain-corn yield, annual rows ----------
df = df[df["Geo Level"].str.upper() == "COUNTY"]
df = df[df["Data Item"].str.contains("CORN, GRAIN - YIELD", na=False)]
df = df[df["Period"].str.upper() == "YEAR"]
print("after county / corn-grain-yield / annual filters:", len(df))

# ---------- 3. Drop blank counties and combined-county rows ----------
df = df[df["County ANSI"].notna() & (df["County ANSI"].str.strip() != "")]
df = df[~df["County"].str.upper().str.contains("OTHER", na=False)]
print("after dropping blank/combined counties:", len(df))

# ---------- 4. Years 2006-2020 ----------
df["Year"] = df["Year"].astype(int)
df = df[df["Year"].between(2006, 2020)]

# ---------- 5. Values: drop withheld/missing, convert units ----------
df["yield_bu_ac"] = pd.to_numeric(df["Value"].str.replace(",", ""), errors="coerce")
df = df.dropna(subset=["yield_bu_ac"])
df["yield_mt_ha"] = df["yield_bu_ac"] * 0.0628      # bu/acre -> MT/ha (corn)

# ---------- 6. Build geoid join key ----------
df["geoid"] = (df["State ANSI"].str.strip().str.zfill(2) +
               df["County ANSI"].str.strip().str.zfill(3))
assert (df["geoid"].str.len() == 5).all(), "some geoids are not 5 characters"

# ---------- 7. Tidy columns and remove duplicates ----------
df = df.rename(columns={"Year": "year", "State": "state", "County": "county"})
out = df[["geoid", "state", "county", "year", "yield_mt_ha"]]

before = len(out)
out = out.drop_duplicates(subset=["geoid", "year"])
print("duplicate county-years removed:", before - len(out))

# ---------- 8. Sanity checks ----------
print("\nFINAL rows:", len(out))
print("states:", out["state"].nunique(), "| counties:", out["geoid"].nunique(),
      "| years:", out["year"].min(), "-", out["year"].max())
print(out["yield_mt_ha"].describe())
print("\nrows per state:\n", out.groupby("state").size())

os.makedirs("data", exist_ok=True)
out.to_csv("data/nass_yield_clean.csv", index=False)
print("\nSaved data/nass_yield_clean.csv")