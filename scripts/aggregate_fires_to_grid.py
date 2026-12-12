
from pathlib import Path

import pandas as pd
import geopandas as gpd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

FIRMS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "firms_uttarakhand_clipped.csv"
)

GRID_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "uttarakhand_10km_grid.geojson"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

OUTPUT_FILE = OUTPUT_DIR / "uttarakhand_grid_fire_summary.csv"


def main():

    print("Loading FIRMS data...")
    firms = pd.read_csv(FIRMS_FILE)

    print("Loading 10 km grid...")
    grid = gpd.read_file(GRID_FILE)

    if firms.empty or grid.empty:
        raise ValueError("FIRMS data or grid is empty.")

    # Convert FIRMS detections into geographic points
    fire_points = gpd.GeoDataFrame(
        firms.copy(),
        geometry=gpd.points_from_xy(
            firms["longitude"],
            firms["latitude"]
        ),
        crs="EPSG:4326"
    )

    grid = grid.to_crs("EPSG:4326")

    print("\nAssigning fire detections to grid cells...")

    joined = gpd.sjoin(
        fire_points,
        grid[["grid_id", "geometry"]],
        how="inner",
        predicate="within"
    )

    print("Matched detections:", len(joined))

    print("\nAggregating grid-wise statistics...")

    summary = joined.groupby("grid_id").agg(
        total_detections=("grid_id", "size"),
        unique_fire_days=("acq_date", "nunique"),
        mean_frp=("frp", "mean"),
        max_frp=("frp", "max"),
        high_confidence_detections=(
            "confidence",
            lambda x: (x.astype(str).str.lower() == "h").sum()
        ),
        tree_cover_detections=(
            "tree_cover",
            lambda x: x.astype(str).str.lower().isin(
                ["true", "1"]
            ).sum()
        )
    ).reset_index()

    # Include grid cells with zero detections
    result = grid[["grid_id", "state_area_km2", "state_coverage_pct"]].merge(
        summary,
        on="grid_id",
        how="left"
    )

    count_columns = [
        "total_detections",
        "unique_fire_days",
        "high_confidence_detections",
        "tree_cover_detections"
    ]

    result[count_columns] = result[count_columns].fillna(0)

    result["mean_frp"] = result["mean_frp"].fillna(0)
    result["max_frp"] = result["max_frp"].fillna(0)

    result[count_columns] = result[count_columns].astype(int)

    result["mean_frp"] = result["mean_frp"].round(3)
    result["max_frp"] = result["max_frp"].round(3)

    result = result.sort_values(
        "total_detections",
        ascending=False
    )

    result.to_csv(OUTPUT_FILE, index=False)

    print("\n========== GRID FIRE ANALYSIS COMPLETE ==========")

    print("Total grid cells:", len(result))
    print("Grid cells with detections:", (result["total_detections"] > 0).sum())
    print("Grid cells without detections:", (result["total_detections"] == 0).sum())
    print("Total assigned detections:", result["total_detections"].sum())

    print("\nTop 10 grid cells:")
    print(result.head(10).to_string(index=False))

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
