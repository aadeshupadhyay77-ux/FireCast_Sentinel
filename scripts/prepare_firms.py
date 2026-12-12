
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "firms_viirs_snpp_uttarakhand_2023_2025_feb_jun.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "firms_vegetation_detections.csv"
)


def main():
    print("Loading raw FIRMS dataset...")

    df = pd.read_csv(INPUT_FILE)

    original_count = len(df)

    # Convert date into datetime format.
    df["acq_date"] = pd.to_datetime(
        df["acq_date"],
        errors="coerce"
    )

    # Retain presumed vegetation-fire detections.
    df = df[df["type"] == 0].copy()

    # Remove records with invalid coordinates or dates.
    df = df.dropna(
        subset=["latitude", "longitude", "acq_date"]
    )

    df = df[
        df["latitude"].between(-90, 90)
        & df["longitude"].between(-180, 180)
    ]

    # Preserve all confidence categories.
    df = df.sort_values(
        ["acq_date", "latitude", "longitude"]
    )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\n========== PREPARATION COMPLETE ==========")
    print(f"Original records: {original_count:,}")
    print(f"Retained records: {len(df):,}")
    print(f"Excluded records: {original_count - len(df):,}")

    print("\nConfidence distribution:")
    print(df["confidence"].value_counts())

    print("\nDate range:")
    print(df["acq_date"].min())
    print(df["acq_date"].max())

    print("\nSaved file:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()
