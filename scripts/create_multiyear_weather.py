from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr


ROOT = Path(__file__).resolve().parents[1]

INPUT_DIR = ROOT / "data" / "external" / "era5_land"
OUTPUT_DIR = ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "era5_daily_weather_2023_2025.csv"

YEARS = [2023, 2024, 2025]
MONTHS = [2, 3, 4, 5, 6]


def process_year(year):

    print(f"\n{'=' * 55}")
    print(f"PROCESSING ERA5-LAND: {year}")
    print(f"{'=' * 55}")

    files = [
        INPUT_DIR / f"era5_land_{year}_{month:02d}.nc"
        for month in MONTHS
    ]

    files.append(
        INPUT_DIR / f"era5_land_{year}_07_01_buffer.nc"
    )

    missing = [path for path in files if not path.exists()]

    if missing:
        raise FileNotFoundError(
            f"Missing ERA5 files for {year}: {missing}"
        )

    datasets = []

    try:
        for path in files:
            print("Opening:", path.name)
            datasets.append(xr.open_dataset(path))

        print("Combining monthly files...")

        ds = xr.concat(
            datasets,
            dim="valid_time",
            data_vars="minimal",
            coords="minimal",
            compat="override"
        ).sortby("valid_time")

        timestamps = pd.DatetimeIndex(ds.valid_time.values)

        if timestamps.has_duplicates:
            raise ValueError(
                f"Duplicate timestamps found in {year}!"
            )

        expected = pd.date_range(
            start=f"{year}-02-01 00:00:00",
            end=f"{year}-07-01 00:00:00",
            freq="h"
        )

        if not timestamps.equals(expected):
            raise ValueError(
                f"Missing or unexpected hourly timestamps in {year}!"
            )

        print("Hourly timestamps verified:", len(timestamps))

        print("Calculating weather statistics...")

        temperature = ds["t2m"] - 273.15
        dewpoint = ds["d2m"] - 273.15
        wind_speed = np.hypot(ds["u10"], ds["v10"])

        hourly = xr.Dataset({
            "temperature_c": temperature,
            "dewpoint_c": dewpoint,
            "wind_speed_ms": wind_speed,
            "soil_moisture": ds["swvl1"]
        })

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

        print("Aligning accumulated variables...")

        midnight = ds[["tp", "ssrd"]].where(
            ds.valid_time.dt.hour == 0,
            drop=True
        )

        previous_day = (
            midnight.valid_time.values
            - np.timedelta64(1, "D")
        )

        midnight = midnight.assign_coords(
            valid_time=previous_day
        )

        # Keep February 1 through June 30 only.
        start_date = np.datetime64(f"{year}-02-01")
        end_date = np.datetime64(f"{year}-06-30")

        midnight = midnight.where(
            (midnight.valid_time >= start_date)
            & (midnight.valid_time <= end_date),
            drop=True
        )

        daily["precip_mm"] = midnight["tp"] * 1000

        daily["solar_radiation_mj_m2"] = (
            midnight["ssrd"] / 1_000_000
        )

        valid_dates = midnight.valid_time.values

        daily = daily.sel(valid_time=valid_dates)

        df = daily.to_dataframe().reset_index()

        df = df.rename(columns={
            "valid_time": "date"
        })

        df["date"] = pd.to_datetime(df["date"]).dt.strftime(
            "%Y-%m-%d"
        )

        expected_days = len(
            pd.date_range(
                f"{year}-02-01",
                f"{year}-06-30",
                freq="D"
            )
        )

        actual_days = df["date"].nunique()

        if actual_days != expected_days:
            raise ValueError(
                f"{year}: Expected {expected_days} days, "
                f"found {actual_days}"
            )

        if df.isnull().any().any():
            raise ValueError(
                f"Missing values found in weather data for {year}"
            )

        print("Daily weather records:", len(df))
        print("Unique dates:", actual_days)
        print("Weather grid points:",
              df[["latitude", "longitude"]]
              .drop_duplicates().shape[0])

        return df

    finally:
        for dataset in datasets:
            dataset.close()


def main():

    yearly_data = []

    for year in YEARS:
        yearly_data.append(process_year(year))

    print("\nCombining all years...")

    result = pd.concat(
        yearly_data,
        ignore_index=True
    )

    result["date"] = pd.to_datetime(result["date"])

    result = result.sort_values(
        ["date", "latitude", "longitude"]
    ).reset_index(drop=True)

    if result.duplicated(
        ["date", "latitude", "longitude"]
    ).any():
        raise ValueError("Duplicate daily weather records found!")

    result["date"] = result["date"].dt.strftime("%Y-%m-%d")

    result.to_csv(OUTPUT_FILE, index=False)

    print("\n" + "=" * 55)
    print("MULTI-YEAR WEATHER PROCESSING COMPLETE")
    print("=" * 55)

    print("Output:", OUTPUT_FILE)
    print("Total records:", len(result))
    print("Date range:", result["date"].min(), "to", result["date"].max())
    print("Unique dates:", result["date"].nunique())
    print("Grid points:", result[["latitude", "longitude"]]
          .drop_duplicates().shape[0])

    print("\nRecords by year:")
    print(
        result.groupby(
            pd.to_datetime(result["date"]).dt.year
        )["date"].nunique()
    )

    print("\nMissing values:")
    print(result.isnull().sum())


if __name__ == "__main__":
    main()
