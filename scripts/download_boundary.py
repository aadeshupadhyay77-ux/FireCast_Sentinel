
from pathlib import Path
import requests
import geopandas as gpd
import json
import time

PROJECT_ROOT = Path(__file__).resolve().parents[1]

OUTPUT_DIR = PROJECT_ROOT / "data" / "external" / "boundaries"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DOWNLOAD_URL = (
    "https://media.githubusercontent.com/media/"
    "wmgeolab/geoBoundaries/main/releaseData/gbOpen/IND/ADM1/"
    "geoBoundaries-IND-ADM1_simplified.geojson"
)

OUTPUT_FILE = OUTPUT_DIR / "india_adm1.geojson"
UTTARAKHAND_FILE = OUTPUT_DIR / "uttarakhand_boundary.geojson"


def download_file():
    headers = {
        "User-Agent": "FireCast-Sentinel/1.0"
    }

    for attempt in range(1, 4):
        try:
            print(f"Downloading boundary file (attempt {attempt}/3)...")

            response = requests.get(
                DOWNLOAD_URL,
                headers=headers,
                timeout=(30, 180)
            )
            response.raise_for_status()

            content = response.content

            if len(content) < 100_000:
                raise ValueError(
                    f"Downloaded file too small: {len(content)} bytes"
                )

            # Validate JSON before saving
            json.loads(content.decode("utf-8"))

            OUTPUT_FILE.write_bytes(content)

            print(f"Download successful: {len(content):,} bytes")
            return

        except Exception as error:
            print("Download failed:", error)
            time.sleep(3)

    raise RuntimeError("Could not download a valid boundary file.")


def main():
    download_file()

    print("\nReading India state boundaries...")

    states = gpd.read_file(OUTPUT_FILE)

    print("Total boundary records:", len(states))
    print("Available columns:", states.columns.tolist())

    # Use state ISO code instead of relying on spelling
    uttarakhand = states[
        states["shapeISO"].astype(str).str.upper() == "IN-UT"
    ].copy()

    if uttarakhand.empty:
        raise ValueError("Uttarakhand (IN-UT) boundary not found.")

    uttarakhand = uttarakhand.to_crs("EPSG:4326")

    uttarakhand.to_file(
        UTTARAKHAND_FILE,
        driver="GeoJSON"
    )

    print("\n========== BOUNDARY DOWNLOAD COMPLETE ==========")
    print("State:", uttarakhand.iloc[0]["shapeName"])
    print("CRS:", uttarakhand.crs)
    print("Geometry:", uttarakhand.geometry.iloc[0].geom_type)
    print("Bounds:", uttarakhand.total_bounds)
    print("Saved:", UTTARAKHAND_FILE)


if __name__ == "__main__":
    main()
