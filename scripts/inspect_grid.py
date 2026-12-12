
from pathlib import Path
import geopandas as gpd

ROOT = Path(__file__).resolve().parents[1]

GRID_FILE = (
    ROOT
    / "data"
    / "processed"
    / "uttarakhand_10km_grid.geojson"
)

grid = gpd.read_file(GRID_FILE)

print("\nGRID INFORMATION")
print(grid.info())

print("\nCRS:")
print(grid.crs)

print("\nCOLUMNS:")
print(grid.columns.tolist())

print("\nTOTAL GRID CELLS:")
print(len(grid))

print("\nFIRST FIVE ROWS:")
print(grid.head())

print("\nGEOMETRY TYPES:")
print(grid.geometry.geom_type.value_counts())
