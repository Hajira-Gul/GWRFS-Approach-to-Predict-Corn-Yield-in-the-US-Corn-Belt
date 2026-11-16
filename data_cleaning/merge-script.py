import pandas as pd, glob

files = sorted(glob.glob("data/nass_states/*.csv"))
print(f"{len(files)} state files found")

frames = []
for f in files:
    d = pd.read_csv(f, dtype=str)          # read everything as text to keep ANSI codes intact
    d["source_file"] = f
    frames.append(d)
    print(f, "->", len(d), "rows")

df = pd.concat(frames, ignore_index=True)
print("total rows before filtering:", len(df))

# Keep only county-level, grain-corn yield rows
df = df[df["Geo Level"].str.upper() == "COUNTY"]
df = df[df["Data Item"].str.contains("CORN, GRAIN - YIELD", na=False)]
df = df[df["Period"].str.upper() == "YEAR"]

# Drop rows with no real county
df = df[df["County ANSI"].notna() & (df["County"] != "OTHER (COMBINED) COUNTIES")]

# Drop withheld or missing values, e.g. "(D)", "(NA)"
df["Value"] = pd.to_numeric(df["Value"].str.replace(",", ""), errors="coerce")
df = df.dropna(subset=["Value"])

# Years 2008-2020 (2008 is when CDL covers the full US)
df["Year"] = df["Year"].astype(int)
df = df[df["Year"].between(2006, 2020)]

# Duplicate check: one row per county-year
before = len(df)
df = df.drop_duplicates(subset=["State ANSI", "County ANSI", "Year"])
print("duplicates removed:", before - len(df))

print("final rows:", len(df))
print("states:", df["State"].nunique(), "| counties:", df.groupby(["State ANSI", "County ANSI"]).ngroups)
print(df["Value"].describe())             # bu/acre, expect roughly 60-250

df.to_csv("data/nass_yield.csv", index=False)