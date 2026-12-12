
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

FILE = (
    ROOT
    / "data"
    / "processed"
    / "uttarakhand_daily_grid_dataset.csv"
)

df = pd.read_csv(FILE)

print("\nFIRE DATASET INFORMATION")
print(df.info())

print("\nSHAPE:")
print(df.shape)

print("\nCOLUMNS:")
print(df.columns.tolist())

print("\nSAMPLE RECORDS:")
print(df.head())

print("\nDATE RANGE:")
print(df["date"].min(), "to", df["date"].max())

print("\nUNIQUE GRID CELLS:")
print(df["grid_id"].nunique())

print("\nFIRE DETECTION DISTRIBUTION:")
print(df["fire_detected"].value_counts())

print("\nMISSING VALUES:")
print(df.isnull().sum())
