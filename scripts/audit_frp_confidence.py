import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])
df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

df = df[df["month"].isin([4, 5])].copy()

print("===== FRP DISTRIBUTION BY YEAR AND MONTH =====")

print(
    df.groupby(["year", "month"])["frp"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .round(3)
    .to_string()
)

print("\n===== CONFIDENCE PERCENTAGES =====")

confidence = pd.crosstab(
    [df["year"], df["month"]],
    df["confidence"],
    normalize="index"
) * 100

print(confidence.round(2).to_string())

print("\n===== FRP AUDIT COMPLETED =====")
