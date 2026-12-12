
from pathlib import Path
import rasterio

PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORLD_COVER_DIR = PROJECT_ROOT / "data" / "external" / "worldcover"

tiles = list(WORLD_COVER_DIR.glob("*.tif"))

print("\n========== WORLD COVER VERIFICATION ==========")
print("Total TIFF tiles:", len(tiles))

if not tiles:
    print("ERROR: No TIFF files found!")
    raise SystemExit(1)

for tile in tiles:
    print(f"\nTile: {tile.name}")
    print(f"Size: {tile.stat().st_size / (1024 * 1024):.2f} MB")

    with rasterio.open(tile) as src:
        print("CRS:", src.crs)
        print("Resolution:", src.res)
        print("Width:", src.width)
        print("Height:", src.height)
        print("Bounds:", src.bounds)
        print("Data type:", src.dtypes)
        print("NoData:", src.nodata)

print("\n========== VERIFICATION COMPLETE ==========")
