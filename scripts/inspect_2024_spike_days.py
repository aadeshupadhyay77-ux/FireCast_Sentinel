import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"

df = pd.read_csv(FILE)
df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")
df = df.dropna(subset=["acq_date"])

time = pd.to_numeric(df["acq_time"], errors="coerce")
hour = (time // 100).astype("Int64")

df["pass"] = hour.apply(
    lambda h: "Morning" if 6 <= h <= 8
    else "Evening" if 19 <= h <= 21
    else "Other"
)

df["year"] = df["acq_date"].dt.year
df["month"] = df["acq_date"].dt.month

df = df[
    (df["year"] == 2024) &
    (df["month"].isin([4, 5]))
]

daily = df.groupby(
    ["acq_date", "pass"]
).size().unstack(fill_value=0)

daily["total"] = daily.sum(axis=1)

print("===== TOP 15 DETECTION DAYS IN 2024 =====")
print(
    daily.sort_values("total", ascending=False)
    .head(15)
    .to_string()
)

print("\n===== ANALYSIS COMPLETED =====")
