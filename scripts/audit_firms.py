
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"
)

df = pd.read_csv(FILE_PATH)

print("\n========== FIRECAST SENTINEL: DATA AUDIT ==========")

# 1. Dataset dimensions
print("\n1. DATASET SHAPE")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

# 2. Column information
print("\n2. COLUMN DATA TYPES")
print(df.dtypes)

# 3. Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum())

# 4. Duplicate records
print("\n4. DUPLICATE RECORDS")
print(f"Duplicates: {df.duplicated().sum():,}")

# 5. Coordinate validation
print("\n5. COORDINATE VALIDATION")

invalid_coordinates = df[
    ~df["latitude"].between(-90, 90)
    | ~df["longitude"].between(-180, 180)
]

print(f"Invalid coordinates: {len(invalid_coordinates):,}")

# 6. Uttarakhand bounding-box check
print("\n6. BOUNDING BOX CHECK")

outside_bbox = df[
    ~df["latitude"].between(28.4, 31.5)
    | ~df["longitude"].between(77.5, 81.1)
]

print(f"Outside approximate bounding box: {len(outside_bbox):,}")

# 7. Date range
print("\n7. DATE INFORMATION")

df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")

print("Minimum date:", df["acq_date"].min())
print("Maximum date:", df["acq_date"].max())

# 8. Confidence distribution
print("\n8. CONFIDENCE DISTRIBUTION")
print(df["confidence"].value_counts(dropna=False))

# 9. Day/Night distribution
print("\n9. DAY/NIGHT DISTRIBUTION")
print(df["daynight"].value_counts(dropna=False))

# 10. FRP statistics
print("\n10. FIRE RADIATIVE POWER (FRP)")
print(df["frp"].describe())

# 11. Detection type distribution
print("\n11. DETECTION TYPE DISTRIBUTION")
print(df["type"].value_counts(dropna=False).sort_index())

# 12. Confidence vs detection type
print("\n12. CONFIDENCE BY TYPE")
print(pd.crosstab(df["type"], df["confidence"]))

# 13. Inspect record outside approximate bounding box
print("\n13. OUTSIDE BOUNDING BOX RECORD")

outside_bbox = df[
    ~df["latitude"].between(28.4, 31.5)
    | ~df["longitude"].between(77.5, 81.1)
]

print(outside_bbox.to_string(index=False))

print("\n========== AUDIT COMPLETED ==========")
