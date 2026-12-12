import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

time = pd.to_numeric(df["acq_time"], errors="coerce")
df["hour"] = (time // 100).astype("Int64")

df["pass"] = df["hour"].apply(
    lambda h: "Morning" if 6 <= h <= 8
    else "Evening" if 19 <= h <= 21
    else "Other"
)

df = df[df["month"].isin([4, 5])]

daily = df.groupby(
    ["year", "month", "acq_date", "pass"]
).size().unstack(fill_value=0)

daily["total"] = daily.sum(axis=1)

print("===== DAILY COVERAGE SUMMARY =====")

print(
    daily.groupby(level=["year", "month"])
    .agg(
        observed_days=("total", "count"),
        average_detections=("total", "mean"),
        median_detections=("total", "median"),
        min_detections=("total", "min"),
        max_detections=("total", "max")
    )
    .round(2)
    .to_string()
)

print("\n===== DAYS WITH NO MORNING OR EVENING RECORDS =====")

for col in ["Morning", "Evening"]:
    if col in daily.columns:
        print(f"\n{col}:")
        print(daily[daily[col] == 0].groupby(level=["year", "month"]).size())

print("\n===== COVERAGE ANALYSIS COMPLETED =====")
