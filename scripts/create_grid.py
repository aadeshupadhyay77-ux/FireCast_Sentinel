
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.geometry import box


PROJECT_ROOT = Path(__file__).resolve().parents[1]

BOUNDARY_FILE = (
    PROJECT_ROOT
    / "data"
    / "external"
    / "boundaries"
    / "uttarakhand_boundary.geojson"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "uttarakhand_10km_grid.geojson"

# Local metric projection centered near Uttarakhand.
# Suitable for creating a consistent 10 km grid.
LOCAL_CRS = (
    "+proj=aeqd +lat_0=30 +lon_0=79 "
    "+datum=WGS84 +units=m +no_defs"
)

GRID_SIZE = 10_000  # 10 kilometres


def main():

    print("Loading Uttarakhand boundary...")

    boundary = gpd.read_file(BOUNDARY_FILE)

    if boundary.crs is None:
        raise ValueError("Boundary CRS is missing.")

    boundary = boundary.to_crs(LOCAL_CRS)

    min_x, min_y, max_x, max_y = boundary.total_bounds

    print("Generating 10 km grid...")

    grid_cells = []

    cell_id = 1

    x = min_x

    while x < max_x:

        y = min_y

        while y < max_y:

            cell = box(
                x,
                y,
                x + GRID_SIZE,
                y + GRID_SIZE
            )

            # Keep only cells that intersect Uttarakhand
            if boundary.geometry.intersects(cell).any():

                grid_cells.append({
                    "grid_id": f"UK_{cell_id:04d}",
                    "geometry": cell
                })

                cell_id += 1

            y += GRID_SIZE

        x += GRID_SIZE

    grid = gpd.GeoDataFrame(
        grid_cells,
        geometry="geometry",
        crs=LOCAL_CRS
    )

    print("Total intersecting grid cells:", len(grid))

    # Calculate actual state area covered by each cell
    boundary_union = boundary.geometry.union_all()

    grid["state_area_km2"] = grid.geometry.apply(
        lambda geom: geom.intersection(boundary_union).area / 1_000_000
    )

    grid["cell_area_km2"] = GRID_SIZE * GRID_SIZE / 1_000_000

    grid["state_coverage_pct"] = (
        grid["state_area_km2"] / grid["cell_area_km2"] * 100
    ).round(2)

    # Store grid in geographic CRS for maps and later spatial joins
    grid = grid.to_crs("EPSG:4326")

    grid.to_file(
        OUTPUT_FILE,
        driver="GeoJSON"
    )

    print("\n========== GRID GENERATION COMPLETE ==========")

    print("Total grid cells:", len(grid))

    print(
        "Total covered area (km2):",
        round(grid["state_area_km2"].sum(), 2)
    )

    print("\nSample grid cells:")
    print(
        grid[
            ["grid_id", "state_area_km2", "state_coverage_pct"]
        ].head(10)
    )

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
