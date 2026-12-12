import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/processed/firecast_training_dataset_2023_2025.csv"

df = pd.read_csv(FILE)
df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month

TARGET = "target_fire_next_day"

print("===== ANNUAL TARGET DISTRIBUTION =====")

annual = df.groupby("year")[TARGET].agg(
    total_records="count",
    positive_detections="sum",
    positive_rate="mean"
)

annual["negative_records"] = (
    annual["total_records"] - annual["positive_detections"]
)
annual["positive_rate"] *= 100

print(annual.round(3).to_string())

print("\n===== MONTHLY TARGET DISTRIBUTION =====")

monthly = df.groupby(["year", "month"])[TARGET].agg(
    total_records="count",
    positive_detections="sum",
    positive_rate="mean"
)

monthly["positive_rate"] *= 100
print(monthly.round(3).to_string())

OUTPUT = ROOT / "reports" / "target_distribution_by_year_month.csv"
monthly.to_csv(OUTPUT)

print("\nSaved:", OUTPUT)
print("\nTARGET DISTRIBUTION ANALYSIS COMPLETED!")
