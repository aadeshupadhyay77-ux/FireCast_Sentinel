
from pathlib import Path

import numpy as np
import pandas as pd
import rasterio

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FIRMS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "firms_vegetation_detections.csv"
)

WORLD_COVER_DIR = (
    PROJECT_ROOT
    / "data"
    / "external"
    / "worldcover"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

ENRICHED_FILE = OUTPUT_DIR / "firms_with_landcover.csv"
TREE_COVER_FILE = OUTPUT_DIR / "firms_tree_cover_detections.csv"


def main():

    print("\n========== WORLD COVER SPATIAL ANALYSIS ==========")

    # Load cleaned FIRMS data
    df = pd.read_csv(FIRMS_FILE)

    print(f"FIRMS detections loaded: {len(df):,}")

    # Find WorldCover tiles
    tiles = sorted(WORLD_COVER_DIR.glob("*Map.tif"))

    if not tiles:
        raise FileNotFoundError("No WorldCover TIFF tiles found.")

    # Initialize class values.
    # Zero represents unclassified / NoData.
    landcover_values = np.zeros(len(df), dtype=np.uint8)

    # Match FIRMS coordinates with individual raster tiles.
    for tile in tiles:

        print(f"\nProcessing tile: {tile.name}")

        with rasterio.open(tile) as src:

            bounds = src.bounds

            # Identify FIRMS points covered by this tile.
            mask = (
                (df["longitude"] >= bounds.left)
                & (df["longitude"] < bounds.right)
                & (df["latitude"] >= bounds.bottom)
                & (df["latitude"] < bounds.top)
            )

            positions = np.flatnonzero(mask.to_numpy())

            if len(positions) == 0:
                print("No FIRMS detections in this tile.")
                continue

            coordinates = zip(
                df.iloc[positions]["longitude"],
                df.iloc[positions]["latitude"]
            )

            # Sample raster values at FIRMS locations.
            sampled_values = [
                int(value[0])
                for value in src.sample(coordinates)
            ]

            landcover_values[positions] = sampled_values

            print(f"Matched detections: {len(positions):,}")

    # Add land-cover classification.
    df["worldcover_class"] = landcover_values

    # ESA WorldCover class 10 = Tree cover.
    df["tree_cover"] = df["worldcover_class"] == 10

    # Save complete enriched dataset.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(ENRICHED_FILE, index=False)

    # Create separate tree-cover detections dataset.
    tree_df = df[df["tree_cover"]].copy()

    tree_df.to_csv(TREE_COVER_FILE, index=False)

    # Report results.
    print("\n========== SPATIAL ANALYSIS RESULTS ==========")

    print(f"Total detections: {len(df):,}")

    print("\nWorldCover class distribution:")
    print(df["worldcover_class"].value_counts().sort_index())

    print("\nTree-cover analysis:")
    print(f"Tree-cover detections: {len(tree_df):,}")
    print(
        f"Non-tree-cover / unclassified detections: "
        f"{len(df) - len(tree_df):,}"
    )

    print("\nSaved files:")
    print(ENRICHED_FILE)
    print(TREE_COVER_FILE)

    print("\n========== PROCESSING COMPLETE ==========")


if __name__ == "__main__":
    main()
