
from pathlib import Path

import geopandas as gpd
import pandas as pd
import xarray as xr


ROOT = Path(__file__).resolve().parents[1]

WEATHER_FILE = (
    ROOT
    / "data"
    / "processed"
    / "era5_daily_weather_2023_02.csv"
)

GRID_FILE = (
    ROOT
    / "data"
    / "processed"
    / "uttarakhand_10km_grid.geojson"
)

OUTPUT_DIR = ROOT / "data" / "processed"

OUTPUT_FILE = (
    OUTPUT_DIR
    / "uttarakhand_10km_daily_weather_2023_02.csv"
)

# Same projection used while creating our 10 km grid.
AEQD_CRS = (
    "+proj=aeqd +lat_0=30 +lon_0=79 "
    "+datum=WGS84 +units=m +no_defs"
)

FEATURES = [
    "temp_mean_c",
    "temp_max_c",
    "temp_min_c",
    "dewpoint_mean_c",
    "wind_speed_mean_ms",
    "wind_speed_max_ms",
    "soil_moisture_mean",
    "precip_mm",
    "solar_radiation_mj_m2"
]


def main():

    print("Loading Uttarakhand grid...")

    grid = gpd.read_file(GRID_FILE)

    print("Total grid cells:", len(grid))

    # Calculate cell centres in projected coordinates.
    grid_projected = grid.to_crs(AEQD_CRS)

    centroids_projected = grid_projected.geometry.centroid

    centroids = gpd.GeoSeries(
        centroids_projected,
        crs=AEQD_CRS
    ).to_crs("EPSG:4326")

    grid_points = pd.DataFrame({
        "grid_id": grid["grid_id"].values,
        "latitude": centroids.y.values,
        "longitude": centroids.x.values,
        "state_coverage_pct": grid["state_coverage_pct"].values
    })

    print("Grid centres calculated.")

    print("\nLoading daily weather data...")

    weather = pd.read_csv(WEATHER_FILE)

    weather["date"] = pd.to_datetime(weather["date"])

    # Remove unnecessary metadata columns.
    weather = weather[
        ["date", "latitude", "longitude"] + FEATURES
    ]

    # Convert regular weather grid into an xarray dataset.
    weather_xr = (
        weather
        .set_index(["date", "latitude", "longitude"])
        .to_xarray()
    )

    # Ensure coordinates are sorted for interpolation.
    weather_xr = weather_xr.sortby("latitude")
    weather_xr = weather_xr.sortby("longitude")

    print("Weather dataset loaded.")

    print("\nPerforming bilinear interpolation...")

    target_lat = xr.DataArray(
        grid_points["latitude"].values,
        dims="grid_id",
        coords={"grid_id": grid_points["grid_id"].values}
    )

    target_lon = xr.DataArray(
        grid_points["longitude"].values,
        dims="grid_id",
        coords={"grid_id": grid_points["grid_id"].values}
    )

    interpolated = weather_xr.interp(
        latitude=target_lat,
        longitude=target_lon,
        method="linear"
    )

    result = interpolated.to_dataframe().reset_index()

    print("Interpolation completed.")

    # Attach grid metadata.
    result = result.merge(
        grid_points[["grid_id", "state_coverage_pct"]],
        on="grid_id",
        how="left"
    )

    # Arrange columns.
    result = result[
        [
            "grid_id",
            "date",
            "state_coverage_pct"
        ] + FEATURES
    ]

    result["date"] = result["date"].dt.strftime("%Y-%m-%d")

    print("\nValidating output...")

    expected_rows = len(grid) * weather["date"].nunique()

    print("Expected rows:", expected_rows)
    print("Actual rows:", len(result))

    print("Unique grid cells:", result["grid_id"].nunique())
    print("Unique dates:", result["date"].nunique())

    print("\nMissing values:")
    print(result.isnull().sum())

    if len(result) != expected_rows:
        raise ValueError("Unexpected number of output records!")

    if result[FEATURES].isnull().any().any():
        raise ValueError(
            "Missing weather values found. Check grid boundaries."
        )

    result.to_csv(OUTPUT_FILE, index=False)

    print("\nSUCCESS!")
    print("Output:", OUTPUT_FILE)
    print("Total records:", len(result))

    print("\nSample:")
    print(result.head())


if __name__ == "__main__":
    main()
