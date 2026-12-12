
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

WEATHER_FILE = (
    ROOT / "data" / "processed"
    / "uttarakhand_10km_daily_weather_2023_02.csv"
)

FIRE_FILE = (
    ROOT / "data" / "processed"
    / "uttarakhand_daily_grid_dataset.csv"
)

OUTPUT_FILE = (
    ROOT / "data" / "processed"
    / "firecast_training_dataset_2023_02.csv"
)


def main():

    print("Loading weather dataset...")
    weather = pd.read_csv(WEATHER_FILE)

    print("Loading fire dataset...")
    fire = pd.read_csv(FIRE_FILE)

    # Parse dates.
    weather["date"] = pd.to_datetime(weather["date"])
    fire["date"] = pd.to_datetime(fire["date"])

    # Check uniqueness before merging.
    if weather.duplicated(["grid_id", "date"]).any():
        raise ValueError("Duplicate weather grid-date records found!")

    if fire.duplicated(["grid_id", "date"]).any():
        raise ValueError("Duplicate fire grid-date records found!")

    # Keep only the future outcome.
    # Do not expose same-day fire statistics as model features.
    target = fire[["grid_id", "date", "fire_detected"]].copy()

    # Move the target date back by one day.
    # This aligns fire on t+1 with weather on t.
    target["target_date"] = target["date"]

    target["date"] = (
        target["date"] - pd.Timedelta(days=1)
    )

    target = target.rename(
        columns={"fire_detected": "target_fire_next_day"}
    )

    print("\nMerging weather at date t with fire outcome at t+1...")

    dataset = weather.merge(
        target,
        on=["grid_id", "date"],
        how="inner",
        validate="one_to_one"
    )

    # Remove rows without a valid future target.
    dataset = dataset.dropna(
        subset=["target_fire_next_day"]
    )

    dataset["target_fire_next_day"] = (
        dataset["target_fire_next_day"].astype(int)
    )

    # Keep date columns readable.
    dataset["date"] = dataset["date"].dt.strftime("%Y-%m-%d")
    dataset["target_date"] = (
        dataset["target_date"].dt.strftime("%Y-%m-%d")
    )

    # Save.
    dataset.to_csv(OUTPUT_FILE, index=False)

    print("\nINTEGRATION COMPLETE!")

    print("Output:", OUTPUT_FILE)
    print("Total records:", len(dataset))
    print("Unique grid cells:", dataset["grid_id"].nunique())

    print(
        "Weather date range:",
        dataset["date"].min(),
        "to",
        dataset["date"].max()
    )

    print(
        "Target date range:",
        dataset["target_date"].min(),
        "to",
        dataset["target_date"].max()
    )

    print("\nTARGET DISTRIBUTION:")
    print(dataset["target_fire_next_day"].value_counts())

    print("\nPOSITIVE LABEL RATE:")
    print(
        round(
            dataset["target_fire_next_day"].mean() * 100,
            2
        ),
        "%"
    )

    print("\nMISSING VALUES:")
    print(dataset.isnull().sum())

    print("\nSAMPLE RECORDS:")
    print(dataset.head())


if __name__ == "__main__":
    main()
