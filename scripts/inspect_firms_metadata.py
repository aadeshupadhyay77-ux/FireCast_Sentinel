import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

print("===== RAW FIRMS COLUMNS =====")
print(df.columns.tolist())

print("\n===== SAMPLE RECORDS =====")
print(df.head(5).to_string(index=False))

print("\n===== SCAN DISTRIBUTION =====")
if "scan" in df.columns:
    print(df.groupby(df["acq_date"].astype(str).str[:4])["scan"].describe().round(3))
else:
    print("scan column not available")

print("\n===== TRACK DISTRIBUTION =====")
if "track" in df.columns:
    print(df.groupby(df["acq_date"].astype(str).str[:4])["track"].describe().round(3))
else:
    print("track column not available")

print("\n===== VERSION DISTRIBUTION =====")
if "version" in df.columns:
    print(pd.crosstab(
        df["acq_date"].astype(str).str[:4],
        df["version"]
    ).to_string())
else:
    print("version column not available")

