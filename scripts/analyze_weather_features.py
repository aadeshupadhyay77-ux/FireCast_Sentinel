
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]

FILE = (
    ROOT / "data" / "processed"
    / "uttarakhand_10km_daily_weather_2023_02.csv"
)

OUTPUT_DIR = ROOT / "docs" / "analysis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(FILE)

features = [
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

print("DATASET SHAPE:", df.shape)

# Descriptive statistics
print("\nFEATURE STATISTICS:")
print(df[features].describe().round(3))

# Correlation matrix
correlation = df[features].corr()

print("\nCORRELATION MATRIX:")
print(correlation.round(2))

correlation.to_csv(
    OUTPUT_DIR / "weather_correlation.csv"
)

# Heatmap
plt.figure(figsize=(12, 9))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f"
)

plt.title("FireCast Sentinel - Weather Feature Correlation")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "weather_correlation.png",
    dpi=300
)

plt.close()

# Missing values
print("\nMISSING VALUES:")
print(df[features].isnull().sum())

# Negative values
print("\nNEGATIVE VALUES:")
for col in features:
    print(col, ":", (df[col] < 0).sum())

print("\nANALYSIS COMPLETED!")
print("Outputs saved in:", OUTPUT_DIR)
