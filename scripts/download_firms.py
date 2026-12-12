"""
Download historical VIIRS active-fire detections for the Uttarakhand pilot area.

Source: NASA FIRMS Area API
Default sensor: VIIRS_SNPP_SP (standard processing)
Default period: February-June, 2023-2025

This downloads satellite detections, NOT confirmed forest-fire incident records.
A later pipeline will intersect detections with forest cover and generate labels.
"""
from __future__ import annotations

import os
import sys
import time
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv
from tqdm import tqdm

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Approximate Uttarakhand bounding box: west, south, east, north.
# We will later clip points against an official state boundary.
AREA = "77.5,28.4,81.1,31.5"
SOURCE = "VIIRS_SNPP_SP"
START_YEAR = 2023
END_YEAR = 2025
START_MONTH = 2
END_MONTH = 6
DAYS_PER_REQUEST = 5

BASE_URL = "https://firms.modaps.eosdis.nasa.gov/api/area/csv"


def date_chunks(start: date, end: date, chunk_days: int):
    current = start
    while current <= end:
        yield current, min(current + timedelta(days=chunk_days - 1), end)
        current += timedelta(days=chunk_days)


def download_chunk(session: requests.Session, map_key: str, chunk_start: date):
    url = (
        f"{BASE_URL}/{map_key}/{SOURCE}/{AREA}/"
        f"{DAYS_PER_REQUEST}/{chunk_start.isoformat()}"
    )
    response = session.get(url, timeout=90)
    response.raise_for_status()

    # NASA may return a plain-text error instead of CSV.
    content_type = response.headers.get("Content-Type", "").lower()
    body_start = response.text[:300].lower()
    if "html" in content_type or "error" in body_start or "invalid" in body_start:
        raise RuntimeError(
            "NASA FIRMS returned a non-CSV response. Check your MAP_KEY, "
            f"source and requested date. Response: {response.text[:300]}"
        )

    from io import StringIO
    try:
        return pd.read_csv(StringIO(response.text))
    except Exception as exc:
        raise RuntimeError(
            f"Could not parse FIRMS CSV for {chunk_start}: {response.text[:300]}"
        ) from exc


def main():
    load_dotenv(PROJECT_ROOT / ".env")
    map_key = os.getenv("FIRMS_MAP_KEY", "").strip()

    if not map_key or map_key == "PASTE_YOUR_KEY_HERE":
        print("\nFIRMS_MAP_KEY missing.")
        print("1) Request a free key: https://firms.modaps.eosdis.nasa.gov/api/map_key/")
        print("2) Copy .env.example to .env")
        print("3) Paste your key after FIRMS_MAP_KEY=")
        sys.exit(1)

    all_frames = []
    total_requests = 0

    with requests.Session() as session:
        session.headers.update({"User-Agent": "FireCast-Sentinel-Student-Project/1.0"})

        for year in range(START_YEAR, END_YEAR + 1):
            period_start = date(year, START_MONTH, 1)
            # End of June; using date boundaries keeps the collection reproducible.
            period_end = date(year, END_MONTH, 30)
            chunks = list(date_chunks(period_start, period_end, DAYS_PER_REQUEST))

            print(f"\nDownloading {year}: {period_start} to {period_end}")
            for chunk_start, chunk_end in tqdm(chunks, desc=f"{year}"):
                try:
                    frame = download_chunk(session, map_key, chunk_start)
                    if not frame.empty:
                        frame["acq_date"] = pd.to_datetime(
                            frame["acq_date"], errors="coerce"
                        ).dt.date
                        frame = frame[
                            (frame["acq_date"] >= chunk_start)
                            & (frame["acq_date"] <= chunk_end)
                        ]
                        all_frames.append(frame)
                    total_requests += 1
                except Exception as exc:
                    print(f"\nWARNING: {chunk_start} failed: {exc}")
                time.sleep(0.25)

    if not all_frames:
        print("\nNo rows downloaded. Check key, internet connection and date availability.")
        sys.exit(2)

    result = pd.concat(all_frames, ignore_index=True)
    result = result.drop_duplicates(
        subset=["latitude", "longitude", "acq_date", "acq_time", "satellite"],
        keep="last",
    )
    result = result.sort_values(["acq_date", "latitude", "longitude"])

    output = RAW_DIR / "firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"
    result.to_csv(output, index=False)

    print("\nDOWNLOAD COMPLETE")
    print(f"Rows: {len(result):,}")
    print(f"Date range: {result['acq_date'].min()} to {result['acq_date'].max()}")
    print(f"Columns: {', '.join(result.columns)}")
    print(f"Saved: {output}")
    print(
        "\nReminder: FIRMS points are satellite active-fire detections. "
        "They are not automatically confirmed forest-fire incidents."
    )


if __name__ == "__main__":
    main()
