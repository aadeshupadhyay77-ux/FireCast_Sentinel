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

def classify_pass(hour):
    if 6 <= hour <= 8:
        return "Morning"
    elif 19 <= hour <= 21:
        return "Evening"
    return "Other"

df["pass"] = df["hour"].apply(classify_pass)

df = df[df["month"].isin([4, 5])]

counts = pd.crosstab(
    [df["year"], df["month"]],
    df["pass"]
)

print("===== DETECTIONS BY ACQUISITION PASS =====")
print(counts.to_string())

print("\n===== PASS PERCENTAGES =====")
print((counts.div(counts.sum(axis=1), axis=0) * 100).round(2).to_string())

print("\n===== PASS ANALYSIS COMPLETED =====")
