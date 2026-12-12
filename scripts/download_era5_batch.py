
from pathlib import Path
import calendar
import cdsapi

ROOT = Path(__file__).resolve().parents[1]

OUTPUT_DIR = ROOT / "data" / "external" / "era5_land"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DATASET = "reanalysis-era5-land"

VARIABLES = [
    "2m_dewpoint_temperature",
    "2m_temperature",
    "volumetric_soil_water_layer_1",
    "surface_solar_radiation_downwards",
    "10m_u_component_of_wind",
    "10m_v_component_of_wind",
    "total_precipitation",
]

TIMES = [f"{hour:02d}:00" for hour in range(24)]

AREA = [31.5, 77.5, 28.7, 81.1]


def download_month(client, year, month):

    output_file = (
        OUTPUT_DIR
        / f"era5_land_{year}_{month:02d}.nc"
    )

    if output_file.exists():
        print(f"\nAlready exists, skipping: {output_file.name}")
        return

    days = [
        f"{day:02d}"
        for day in range(
            1,
            calendar.monthrange(year, month)[1] + 1
        )
    ]

    request = {
        "variable": VARIABLES,
        "year": str(year),
        "month": f"{month:02d}",
        "day": days,
        "time": TIMES,
        "area": AREA,
        "data_format": "netcdf",
        "download_format": "unarchived",
    }

    print(f"\nRequesting {year}-{month:02d} ERA5-Land data...")

    client.retrieve(
        DATASET,
        request
    ).download(str(output_file))

    print("Downloaded:", output_file.name)


def download_july_buffer(client, year):

    output_file = (
        OUTPUT_DIR
        / f"era5_land_{year}_07_01_buffer.nc"
    )

    if output_file.exists():
        print(f"\nBuffer already exists: {output_file.name}")
        return

    request = {
        "variable": VARIABLES,
        "year": str(year),
        "month": "07",
        "day": ["01"],
        "time": ["00:00"],
        "area": AREA,
        "data_format": "netcdf",
        "download_format": "unarchived",
    }

    print(f"\nRequesting July 1 buffer for {year}...")

    client.retrieve(
        DATASET,
        request
    ).download(str(output_file))

    print("Downloaded:", output_file.name)


def main():

    client = cdsapi.Client()

    print("========== FIRECAST ERA5 BATCH DOWNLOAD ==========")

    for year in [2023, 2024, 2025]:

        for month in range(2, 7):
            download_month(client, year, month)

        download_july_buffer(client, year)

    print("\nALL ERA5 DOWNLOAD REQUESTS COMPLETED!")


if __name__ == "__main__":
    main()
