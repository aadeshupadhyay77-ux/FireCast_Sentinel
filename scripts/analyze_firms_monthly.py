import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

print("===== RAW FIRMS MONTHLY DETECTION COUNTS =====")

monthly = df.groupby(["year", "month"]).agg(
    total_detections=("acq_date", "size"),
    unique_coordinates=("latitude", "nunique"),
    active_days=("acq_date", "nunique")
)

print(monthly.to_string())

print("\n===== APRIL CONFIDENCE DISTRIBUTION =====")

april = df[df["month"] == 4]

print(pd.crosstab(
    april["year"],
    april["confidence"],
    margins=True
).to_string())

print("\n===== APRIL DETECTION TYPE DISTRIBUTION =====")

print(pd.crosstab(
    april["year"],
    april["type"],
    margins=True
).to_string())

OUTPUT = ROOT / "reports" / "raw_firms_monthly_analysis.csv"
monthly.to_csv(OUTPUT)

print("\nSaved:", OUTPUT)
print("\nRAW FIRMS MONTHLY ANALYSIS COMPLETED!")
