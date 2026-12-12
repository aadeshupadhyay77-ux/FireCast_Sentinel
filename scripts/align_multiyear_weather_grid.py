import pandas as pd
import geopandas as gpd
import xarray as xr
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

WEATHER_FILE = BASE / "data/processed/era5_daily_weather_2023_2025.csv"
GRID_FILE = BASE / "data/processed/uttarakhand_10km_grid.geojson"
OUTPUT_FILE = BASE / "data/processed/uttarakhand_10km_daily_weather_2023_2025.csv"

AEQD_CRS = "+proj=aeqd +lat_0=30 +lon_0=79 +datum=WGS84 +units=m +no_defs"

FEATURES = [
    "temp_mean_c",
    "temp_max_c",
    "temp_min_c",
    "dewpoint_mean_c",
    "wind_speed_mean_ms",
    "wind_speed_max_ms",
    "soil_moisture_mean",
    "precip_mm",
    "solar_radiation_mj_m2",
]


def main():
    print("Loading weather data...")
    weather = pd.read_csv(WEATHER_FILE)
    weather["date"] = pd.to_datetime(weather["date"])

    print("Loading Uttarakhand grid...")
    grid = gpd.read_file(GRID_FILE)

    centroids = grid.to_crs(AEQD_CRS).copy()
    centroids["geometry"] = centroids.geometry.centroid
    centroids = centroids.to_crs("EPSG:4326")

    print("Preparing ERA5 interpolation...")
    weather_xr = (
        weather.set_index(["date", "latitude", "longitude"])[FEATURES]
        .to_xarray()
        .sortby("latitude")
        .sortby("longitude")
    )

    target_points = xr.Dataset({
        "latitude": ("grid_id", centroids.geometry.y.values),
        "longitude": ("grid_id", centroids.geometry.x.values),
    })

    print("Interpolating weather to 614 grid centroids...")
    interpolated = weather_xr.interp(
        latitude=target_points["latitude"],
        longitude=target_points["longitude"],
        method="linear",
    )

    result = interpolated.to_dataframe().reset_index()

    result["grid_id"] = grid["grid_id"].astype(str).values[result["grid_id"].astype(int).values]
    result = result.merge(
        grid[["grid_id", "state_coverage_pct"]],
        on="grid_id",
        how="left",
        validate="many_to_one",
    )

    result["date"] = pd.to_datetime(result["date"]).dt.strftime("%Y-%m-%d")

    expected_rows = len(grid) * weather["date"].nunique()

    print("\n===== ALIGNMENT AUDIT =====")
    print("Rows:", len(result))
    print("Expected rows:", expected_rows)
    print("Grid cells:", result["grid_id"].nunique())
    print("Unique dates:", result["date"].nunique())
    print("Missing values:", result.isna().sum().sum())
    print("Duplicate grid-date records:", result.duplicated(["grid_id", "date"]).sum())

    if len(result) != expected_rows:
        raise ValueError("Unexpected row count!")

    if result.duplicated(["grid_id", "date"]).any():
        raise ValueError("Duplicate grid-date records found!")

    if result[FEATURES].isna().any().any():
        raise ValueError("Missing interpolated weather values!")

    if result["state_coverage_pct"].isna().any():
        raise ValueError("Missing grid coverage values!")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT_FILE, index=False)

    print("\nSUCCESS!")
    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()

