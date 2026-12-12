import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

WEATHER_FILE = BASE / "data/processed/uttarakhand_10km_daily_weather_2023_2025.csv"
FIRE_FILE = BASE / "data/processed/uttarakhand_daily_grid_dataset.csv"
OUTPUT_FILE = BASE / "data/processed/firecast_training_dataset_2023_2025.csv"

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

def main():
    print("Loading aligned weather data...")
    weather = pd.read_csv(WEATHER_FILE)
    weather["date"] = pd.to_datetime(weather["date"])

    print("Loading daily fire observations...")
    fire = pd.read_csv(FIRE_FILE)
    fire["date"] = pd.to_datetime(fire["date"])

    weather_columns = ["grid_id", "date", "state_coverage_pct"] + FEATURES
    weather = weather[weather_columns].copy()

    target = fire[["grid_id", "date", "fire_detected"]].copy()

    print("\nChecking source data...")
    if weather.duplicated(["grid_id", "date"]).any():
        raise ValueError("Duplicate weather grid-date records!")

    if target.duplicated(["grid_id", "date"]).any():
        raise ValueError("Duplicate fire grid-date records!")

    if weather[FEATURES].isna().any().any():
        raise ValueError("Weather features contain missing values!")

    if target["fire_detected"].isna().any():
        raise ValueError("Fire target contains missing values!")

    # Fire observed on date t+1 becomes the target for weather date t.
    target["target_date"] = target["date"]
    target["date"] = target["date"] - pd.Timedelta(days=1)
    target = target.rename(columns={"fire_detected": "target_fire_next_day"})

    print("Merging weather with next-day fire targets...")
    result = weather.merge(
        target[["grid_id", "date", "target_date", "target_fire_next_day"]],
        on=["grid_id", "date"],
        how="inner",
        validate="one_to_one",
    )

    result["target_fire_next_day"] = result["target_fire_next_day"].astype(int)

    result = result.sort_values(["date", "grid_id"]).reset_index(drop=True)

    # Keep dates in a consistent readable format.
    result["date"] = result["date"].dt.strftime("%Y-%m-%d")
    result["target_date"] = result["target_date"].dt.strftime("%Y-%m-%d")

    print("\n===== TRAINING DATASET AUDIT =====")
    print("Rows:", len(result))
    print("Columns:", len(result.columns))
    print("Grid cells:", result["grid_id"].nunique())
    print("Weather dates:", result["date"].nunique())
    print("Date range:", result["date"].min(), "to", result["date"].max())
    print("\nTarget distribution:")
    print(result["target_fire_next_day"].value_counts().sort_index())
    print(
        "Positive rate (%):",
        round(result["target_fire_next_day"].mean() * 100, 3),
    )
    print("Missing values:", result.isna().sum().sum())
    print(
        "Duplicate grid-date records:",
        result.duplicated(["grid_id", "date"]).sum(),
    )

    if not (result["target_date"] == (
        pd.to_datetime(result["date"]) + pd.Timedelta(days=1)
    ).dt.strftime("%Y-%m-%d")).all():
        raise ValueError("Next-day target alignment failed!")

    if result["grid_id"].nunique() != 614:
        raise ValueError("Expected exactly 614 grid cells!")

    if result[FEATURES].isna().any().any() or result.isna().any().any():
        raise ValueError("Training dataset contains missing values!")

    if not set(result["target_fire_next_day"].unique()).issubset({0, 1}):
        raise ValueError("Target must contain only 0 and 1!")

    if len(result) != 273230:
        raise ValueError(
            f"Unexpected training row count: {len(result)}. "
            "Inspect date coverage before proceeding."
        )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT_FILE, index=False)

    print("\nSUCCESS!")
    print("Saved:", OUTPUT_FILE)

if __name__ == "__main__":
    main()
