
from pathlib import Path

import pandas as pd
import geopandas as gpd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

FIRMS_FILE = PROJECT_ROOT / "data/processed/firms_uttarakhand_clipped.csv"
GRID_FILE = PROJECT_ROOT / "data/processed/uttarakhand_10km_grid.geojson"

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data/processed/uttarakhand_daily_grid_dataset.csv"
)


def main():

    print("Loading datasets...")

    firms = pd.read_csv(FIRMS_FILE)
    grid = gpd.read_file(GRID_FILE)

    firms["acq_date"] = pd.to_datetime(
        firms["acq_date"],
        errors="coerce"
    )

    firms = firms.dropna(subset=["acq_date"])
    firms["date"] = firms["acq_date"].dt.normalize()

    # Our FIRMS download covers February-June only.
    # Create dates only inside those observation windows.
    last_observed_date = firms["date"].max()

    observed_dates = []

    for year in sorted(firms["date"].dt.year.unique()):

        period_start = pd.Timestamp(year=year, month=2, day=1)
        period_end = pd.Timestamp(year=year, month=6, day=30)

        if period_end > last_observed_date:
            period_end = last_observed_date

        observed_dates.extend(
            pd.date_range(
                start=period_start,
                end=period_end,
                freq="D"
            )
        )

    dates = pd.DatetimeIndex(observed_dates).unique().sort_values()

    print("Observation dates:", len(dates))
    print("Observation windows:")

    for year in sorted(set(dates.year)):
        year_dates = dates[dates.year == year]
        print(year, year_dates.min().date(), "to", year_dates.max().date())

    # Create every grid-date combination within observed windows
    date_df = pd.DataFrame({"date": dates})

    grid_df = grid[
        ["grid_id", "state_area_km2", "state_coverage_pct"]
    ].copy()

    date_df["key"] = 1
    grid_df["key"] = 1

    daily_grid = date_df.merge(
        grid_df,
        on="key"
    ).drop(columns=["key"])

    print("\nTotal date-grid combinations:", len(daily_grid))

    # Assign FIRMS points to grid cells
    fire_points = gpd.GeoDataFrame(
        firms.copy(),
        geometry=gpd.points_from_xy(
            firms["longitude"],
            firms["latitude"]
        ),
        crs="EPSG:4326"
    )

    grid = grid.to_crs("EPSG:4326")

    print("Assigning detections to grid cells...")

    joined = gpd.sjoin(
        fire_points,
        grid[["grid_id", "geometry"]],
        how="inner",
        predicate="within"
    )

    daily_fires = joined.groupby(
        ["date", "grid_id"]
    ).agg(
        fire_detections=("grid_id", "size"),
        mean_frp=("frp", "mean"),
        max_frp=("frp", "max"),
        high_confidence_count=(
            "confidence",
            lambda x: (
                x.astype(str).str.lower() == "h"
            ).sum()
        ),
        tree_cover_detections=(
            "tree_cover",
            lambda x: x.astype(str).str.lower().isin(
                ["true", "1"]
            ).sum()
        )
    ).reset_index()

    daily_grid = daily_grid.merge(
        daily_fires,
        on=["date", "grid_id"],
        how="left"
    )

    count_columns = [
        "fire_detections",
        "high_confidence_count",
        "tree_cover_detections"
    ]

    daily_grid[count_columns] = (
        daily_grid[count_columns].fillna(0).astype(int)
    )

    daily_grid["mean_frp"] = daily_grid["mean_frp"].fillna(0).round(3)
    daily_grid["max_frp"] = daily_grid["max_frp"].fillna(0).round(3)

    daily_grid["fire_detected"] = (
        daily_grid["fire_detections"] > 0
    ).astype(int)

    daily_grid = daily_grid.sort_values(
        ["date", "grid_id"]
    ).reset_index(drop=True)

    daily_grid.to_csv(OUTPUT_FILE, index=False)

    print("\n========== CORRECTED DAILY DATASET ==========")

    print("Total records:", len(daily_grid))
    print("Unique grid cells:", daily_grid["grid_id"].nunique())
    print("Unique observed dates:", daily_grid["date"].nunique())

    print("\nDetection label distribution:")
    print(daily_grid["fire_detected"].value_counts())

    print("\nPositive label percentage:")
    print(round(daily_grid["fire_detected"].mean() * 100, 3), "%")

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
