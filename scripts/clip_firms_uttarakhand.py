
from pathlib import Path

import pandas as pd
import geopandas as gpd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "firms_with_landcover.csv"
)

BOUNDARY_FILE = (
    PROJECT_ROOT
    / "data"
    / "external"
    / "boundaries"
    / "uttarakhand_boundary.geojson"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "firms_uttarakhand_clipped.csv"
)


def main():

    print("Loading FIRMS detections...")
    df = pd.read_csv(INPUT_FILE)

    print("Original detections:", len(df))

    print("\nLoading Uttarakhand boundary...")
    boundary = gpd.read_file(BOUNDARY_FILE)

    if boundary.crs is None:
        raise ValueError("Boundary CRS is missing.")

    boundary = boundary.to_crs("EPSG:4326")

    print("Boundary loaded successfully.")

    print("\nCreating geographic points...")

    points = gpd.GeoDataFrame(
        df.copy(),
        geometry=gpd.points_from_xy(
            df["longitude"],
            df["latitude"]
        ),
        crs="EPSG:4326"
    )

    print("\nFiltering detections inside Uttarakhand...")

    clipped = gpd.sjoin(
        points,
        boundary[["geometry"]],
        how="inner",
        predicate="within"
    )

    clipped = clipped.drop(
        columns=["geometry", "index_right"],
        errors="ignore"
    )

    clipped.to_csv(OUTPUT_FILE, index=False)

    print("\n========== SPATIAL FILTERING COMPLETE ==========")

    print("Original detections:", len(df))
    print("Inside Uttarakhand:", len(clipped))
    print("Outside boundary:", len(df) - len(clipped))

    print("\nLand-cover distribution:")
    print(
        clipped["worldcover_class"]
        .value_counts()
        .sort_index()
    )

    print("\nTree-cover-associated detections:")

    tree_count = int(clipped["tree_cover"].sum())

    print("Tree cover:", tree_count)
    print(
        "Percentage:",
        round(tree_count / len(clipped) * 100, 2)
        if len(clipped) else 0
    )

    print("\nDate range:")
    print(clipped["acq_date"].min(), "to", clipped["acq_date"].max())

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
