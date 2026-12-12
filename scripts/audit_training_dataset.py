
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

FILE = (
    ROOT
    / "data"
    / "processed"
    / "firecast_training_dataset_2023_02.csv"
)

df = pd.read_csv(FILE)

print("\n========== FIRECAST DATASET AUDIT ==========")

# 1. Dataset size
print("\nDATASET SHAPE:", df.shape)

# 2. Date validation
df["date"] = pd.to_datetime(df["date"])
df["target_date"] = pd.to_datetime(df["target_date"])

print("\nWEATHER DATE RANGE:")
print(df["date"].min(), "to", df["date"].max())

print("\nTARGET DATE RANGE:")
print(df["target_date"].min(), "to", df["target_date"].max())

# 3. Target alignment
alignment = (
    df["target_date"] == df["date"] + pd.Timedelta(days=1)
)

print("\nTARGET ALIGNMENT:")
print("Correct:", alignment.sum())
print("Incorrect:", (~alignment).sum())

# 4. Duplicate validation
duplicates = df.duplicated(["grid_id", "date"]).sum()

print("\nDUPLICATE RECORDS:", duplicates)

# 5. Target distribution
print("\nTARGET DISTRIBUTION:")
print(df["target_fire_next_day"].value_counts())

print("\nPOSITIVE LABEL RATE:")
print(round(df["target_fire_next_day"].mean() * 100, 3), "%")

# 6. Check accidental leakage
leakage_columns = [
    "fire_detections",
    "mean_frp",
    "max_frp",
    "high_confidence_count",
    "tree_cover_detections",
    "fire_detected"
]

found_leakage = [
    col for col in leakage_columns
    if col in df.columns
]

print("\nPOTENTIAL LEAKAGE COLUMNS:")
print(found_leakage if found_leakage else "None found")

# 7. Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum().sum())

# 8. Grid and date counts
print("\nUNIQUE GRID CELLS:", df["grid_id"].nunique())
print("UNIQUE WEATHER DATES:", df["date"].nunique())

# 9. Final checks
assert alignment.all(), "Target alignment failed!"
assert duplicates == 0, "Duplicate records found!"
assert not found_leakage, "Potential leakage columns found!"
assert df.isnull().sum().sum() == 0, "Missing values found!"

print("\nALL AUDIT CHECKS PASSED!")
