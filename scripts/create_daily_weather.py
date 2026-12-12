
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr


PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "external"
    / "era5_land"
    / "era5_land_2023_02.nc"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "era5_daily_weather_2023_02.csv"


def main():

    print("Loading February 2023 ERA5-Land data...")

    ds = xr.open_dataset(INPUT_FILE)

    # Convert temperature from Kelvin to Celsius.
    temperature = ds["t2m"] - 273.15
    dewpoint = ds["d2m"] - 273.15

    # Calculate wind speed from U and V components.
    wind_speed = np.hypot(ds["u10"], ds["v10"])

    # Prepare hourly weather variables.
    hourly = xr.Dataset({
        "temperature_c": temperature,
        "dewpoint_c": dewpoint,
        "wind_speed_ms": wind_speed,
        "soil_moisture": ds["swvl1"]
    })

    print("Calculating daily weather statistics...")

    # Daily temperature, dewpoint, wind and soil moisture.
    daily = xr.Dataset({

        "temp_mean_c":
            hourly["temperature_c"].resample(
                valid_time="1D"
            ).mean(),

        "temp_max_c":
            hourly["temperature_c"].resample(
                valid_time="1D"
            ).max(),

        "temp_min_c":
            hourly["temperature_c"].resample(
                valid_time="1D"
            ).min(),

        "dewpoint_mean_c":
            hourly["dewpoint_c"].resample(
                valid_time="1D"
            ).mean(),

        "wind_speed_mean_ms":
            hourly["wind_speed_ms"].resample(
                valid_time="1D"
            ).mean(),

        "wind_speed_max_ms":
            hourly["wind_speed_ms"].resample(
                valid_time="1D"
            ).max(),

        "soil_moisture_mean":
            hourly["soil_moisture"].resample(
                valid_time="1D"
            ).mean()
    })

    print("Processing accumulated precipitation and radiation...")

    # ERA5-Land accumulation at 00 UTC represents
    # the previous 24 hours.
    midnight = ds[["tp", "ssrd"]].where(
        ds.valid_time.dt.hour == 0,
        drop=True
    )

    # February 1 at 00 UTC represents January 31.
    # Remove it because we need February 1 onward.
    midnight = midnight.isel(valid_time=slice(1, None))

    # Relabel each midnight observation to the day
    # whose 24-hour accumulation it represents.
    previous_day = (
        midnight.valid_time.values
        - np.timedelta64(1, "D")
    )

    midnight = midnight.assign_coords(
        valid_time=previous_day
    )

    # Convert precipitation from metres to millimetres.
    daily["precip_mm"] = midnight["tp"] * 1000

    # Convert solar radiation from J/m² to MJ/m².
    daily["solar_radiation_mj_m2"] = (
        midnight["ssrd"] / 1_000_000
    )

    # February 28 is excluded because March 1 at 00 UTC
    # is not present in this download.
    # Keep only dates having complete daily precipitation data.
    valid_dates = midnight.valid_time

    daily = daily.sel(valid_time=valid_dates)

    print("Converting to CSV...")

    df = daily.to_dataframe().reset_index()

    df = df.rename(columns={
        "valid_time": "date"
    })

    df["date"] = pd.to_datetime(df["date"]).dt.date

    df.to_csv(OUTPUT_FILE, index=False)

    ds.close()

    print("\nDAILY WEATHER PROCESSING COMPLETE!")
    print("Output:", OUTPUT_FILE)
    print("Total records:", len(df))
    print("Unique dates:", df["date"].nunique())
    print("Weather grid points:",
          df[["latitude", "longitude"]].drop_duplicates().shape[0])

    print("\nSample records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())


if __name__ == "__main__":
    main()
