import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

df = df[df["month"].isin([4, 5])]

print("===== SATELLITE DISTRIBUTION =====")
print(pd.crosstab(
    [df["year"], df["month"]],
    df["satellite"],
    margins=True
).to_string())

print("\n===== INSTRUMENT DISTRIBUTION =====")
print(pd.crosstab(
    [df["year"], df["month"]],
    df["instrument"],
    margins=True
).to_string())

print("\n===== DAY/NIGHT DISTRIBUTION =====")
print(pd.crosstab(
    [df["year"], df["month"]],
    df["daynight"],
    margins=True
).to_string())

print("\n===== SATELLITE AUDIT COMPLETED =====")
