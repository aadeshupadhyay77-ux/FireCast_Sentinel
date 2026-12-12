import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/processed/firecast_training_dataset_2023_2025.csv"

df = pd.read_csv(FILE)
df["date"] = pd.to_datetime(df["date"])

TARGET = "target_fire_next_day"

for period in ["2023-04", "2024-04", "2025-04"]:
    subset = df[df["date"].dt.to_period("M") == period]

    print(f"\n===== {period} =====")
    print("Total records:", len(subset))
    print("Positive detections:", int(subset[TARGET].sum()))
    print("Positive rate:", round(subset[TARGET].mean() * 100, 3), "%")

    grid_stats = subset.groupby("grid_id")[TARGET].agg(
        total_records="count",
        positive_detections="sum"
    )

    active = grid_stats[grid_stats["positive_detections"] > 0]

    print("Grid cells with detections:", len(active))
    print("Total grid cells:", subset["grid_id"].nunique())
    print("Top 10 grid cells:")
    print(active.sort_values(
        "positive_detections", ascending=False
    ).head(10).to_string())

