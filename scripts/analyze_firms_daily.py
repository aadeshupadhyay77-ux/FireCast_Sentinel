import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)
df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

april_may = df[
    (df["month"].isin([4, 5]))
].copy()

daily = april_may.groupby(
    ["year", "month", "acq_date"]
).size().reset_index(name="detections")

print("===== DAILY DETECTION STATISTICS =====")

print(
    daily.groupby(["year", "month"])["detections"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .round(2)
    .to_string()
)

print("\n===== TOP 15 DETECTION DAYS =====")

print(
    daily.sort_values("detections", ascending=False)
    .head(15)
    .to_string(index=False)
)

print("\n===== DAILY ANALYSIS COMPLETED =====")
