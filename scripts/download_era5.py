
from pathlib import Path
import cdsapi

PROJECT_ROOT = Path(__file__).resolve().parents[1]

OUTPUT_DIR = PROJECT_ROOT / "data" / "external" / "era5_land"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "era5_land_2023_02.nc"

dataset = "reanalysis-era5-land"

request = {
    "variable": [
        "2m_dewpoint_temperature",
        "2m_temperature",
        "volumetric_soil_water_layer_1",
        "surface_solar_radiation_downwards",
        "10m_u_component_of_wind",
        "10m_v_component_of_wind",
        "total_precipitation"
    ],
    "year": "2023",
    "month": "02",
    "day": [f"{d:02d}" for d in range(1, 29)],
    "time": [f"{h:02d}:00" for h in range(24)],
    "data_format": "netcdf",
    "download_format": "unarchived",
    "area": [31.5, 77.5, 28.7, 81.1]
}


def main():

    print("Requesting February 2023 ERA5-Land data...")

    client = cdsapi.Client()

    result = client.retrieve(dataset, request)

    print("Downloading NetCDF file...")

    result.download(str(OUTPUT_FILE))

    print("\nDownload complete!")
    print("File:", OUTPUT_FILE)
    print("Size (MB):", round(OUTPUT_FILE.stat().st_size / (1024 * 1024), 2))


if __name__ == "__main__":
    main()
