import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

april = df[df["month"] == 4].copy()

# Approximate 10 km spatial cells
april["lat_cell"] = (april["latitude"] * 10).round().astype(int)
april["lon_cell"] = (april["longitude"] * 10).round().astype(int)

spatial = april.groupby(["year", "lat_cell", "lon_cell"]).size().reset_index(name="detections")

print("===== APRIL SPATIAL DISTRIBUTION =====")

print(
    spatial.groupby("year")["detections"]
    .agg(
        total_detections="sum",
        active_cells="count",
        mean_per_cell="mean",
        median_per_cell="median",
        max_per_cell="max"
    )
    .round(2)
    .to_string()
)

print("\n===== TOP 15 SPATIAL CELLS BY YEAR =====")

for year in sorted(spatial["year"].unique()):
    print(f"\n--- {year} ---")
    print(
        spatial[spatial["year"] == year]
        .nlargest(15, "detections")
        .to_string(index=False)
    )

print("\n===== SPATIAL ANALYSIS COMPLETED =====")
