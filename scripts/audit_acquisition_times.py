import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month
df["acq_time"] = pd.to_numeric(df["acq_time"], errors="coerce")

april_may = df[df["month"].isin([4, 5])].copy()

print("===== ACQUISITION TIME DISTRIBUTION =====")

print(pd.crosstab(
    [april_may["year"], april_may["month"]],
    april_may["acq_time"],
    margins=True
).to_string())

print("\n===== DAY/NIGHT BY ACQUISITION TIME =====")

print(pd.crosstab(
    [april_may["year"], april_may["month"]],
    [april_may["acq_time"], april_may["daynight"]]
).to_string())

print("\n===== ACQUISITION TIME ANALYSIS COMPLETED =====")
