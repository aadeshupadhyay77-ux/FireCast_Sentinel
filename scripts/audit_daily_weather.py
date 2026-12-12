
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

FILE = (
    ROOT
    / "data"
    / "processed"
    / "era5_daily_weather_2023_02.csv"
)

df = pd.read_csv(FILE)

print("\nDATASET SHAPE")
print(df.shape)

print("\nDATE RANGE")
print(df["date"].min(), "to", df["date"].max())

print("\nWEATHER FEATURE STATISTICS")
columns = [
    "temp_mean_c",
    "temp_max_c",
    "temp_min_c",
    "dewpoint_mean_c",
    "wind_speed_mean_ms",
    "wind_speed_max_ms",
    "soil_moisture_mean",
    "precip_mm",
    "solar_radiation_mj_m2"
]

print(df[columns].describe().round(4))

print("\nNEGATIVE PRECIPITATION VALUES")
print((df["precip_mm"] < 0).sum())

print("\nNEGATIVE SOLAR RADIATION VALUES")
print((df["solar_radiation_mj_m2"] < 0).sum())

print("\nUNIQUE DATES:", df["date"].nunique())
print("UNIQUE GRID POINTS:",
      df[["latitude", "longitude"]].drop_duplicates().shape[0])
