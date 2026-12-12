import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FILE = ROOT / "data/processed/firecast_training_dataset_2023_2025.csv"
OUTPUT = ROOT / "reports/feature_drift_by_year.csv"
PSI_OUTPUT = ROOT / "reports/feature_psi_2023_vs_2025.csv"

FEATURES = [
    "temp_mean_c",
    "temp_max_c",
    "temp_min_c",
    "dewpoint_mean_c",
    "wind_speed_mean_ms",
    "wind_speed_max_ms",
    "soil_moisture_mean",
    "precip_mm",
    "solar_radiation_mj_m2",
]

def calculate_psi(reference, comparison, bins=10):
    reference = np.asarray(reference, dtype=float)
    comparison = np.asarray(comparison, dtype=float)

    quantiles = np.linspace(0, 1, bins + 1)
    edges = np.unique(np.quantile(reference, quantiles))

    if len(edges) < 2:
        return 0.0

    edges[0] = -np.inf
    edges[-1] = np.inf

    ref_counts, _ = np.histogram(reference, bins=edges)
    comp_counts, _ = np.histogram(comparison, bins=edges)

    ref_pct = ref_counts / len(reference)
    comp_pct = comp_counts / len(comparison)

    epsilon = 1e-6
    ref_pct = np.clip(ref_pct, epsilon, None)
    comp_pct = np.clip(comp_pct, epsilon, None)

    return float(np.sum(
        (comp_pct - ref_pct) * np.log(comp_pct / ref_pct)
    ))

df = pd.read_csv(FILE)
df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year

print("===== WEATHER FEATURE DISTRIBUTION BY YEAR =====")

summary = df.groupby("year")[FEATURES].agg(
    ["mean", "std", "median"]
)

print(summary.round(3).to_string())
summary.to_csv(OUTPUT)

train = df[df["year"] == 2023]
test = df[df["year"] == 2025]

results = []

for feature in FEATURES:
    psi = calculate_psi(train[feature], test[feature])

    results.append({
        "feature": feature,
        "psi_2023_vs_2025": psi,
    })

psi_df = pd.DataFrame(results).sort_values(
    "psi_2023_vs_2025", ascending=False
)

def interpret_psi(value):
    if value < 0.1:
        return "Low distribution change"
    elif value < 0.25:
        return "Moderate distribution change"
    return "High distribution change"

psi_df["interpretation"] = psi_df["psi_2023_vs_2025"].apply(
    interpret_psi
)

print("\n===== PSI: 2023 TRAIN VS 2025 TEST =====")
print(psi_df.round(4).to_string(index=False))

psi_df.to_csv(PSI_OUTPUT, index=False)

print("\nSaved:", OUTPUT)
print("Saved:", PSI_OUTPUT)
print("\nFEATURE DRIFT ANALYSIS COMPLETED!")
