import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
FILE = BASE / "data/processed/firecast_training_dataset_2023_2025.csv"

FEATURES = [
    "temp_mean_c", "temp_max_c", "temp_min_c",
    "dewpoint_mean_c", "wind_speed_mean_ms",
    "wind_speed_max_ms", "soil_moisture_mean",
    "precip_mm", "solar_radiation_mj_m2",
]

FORBIDDEN = [
    "fire_detections", "mean_frp", "max_frp",
    "high_confidence_count", "tree_cover_detections",
    "total_detections", "unique_fire_days",
]


def main():
    df = pd.read_csv(FILE)
    df["date"] = pd.to_datetime(df["date"])
    df["target_date"] = pd.to_datetime(df["target_date"])

    print("===== FINAL DATASET AUDIT =====")
    print("Shape:", df.shape)

    assert len(df) == 273230, "Unexpected row count"
    assert df["grid_id"].nunique() == 614, "Grid count mismatch"
    assert not df.duplicated(["grid_id", "date"]).any(), "Duplicate records"
    assert df.isna().sum().sum() == 0, "Missing values found"
    assert (df["target_date"] == df["date"] + pd.Timedelta(days=1)).all(), "Date alignment error"
    assert set(df["target_fire_next_day"].unique()).issubset({0, 1}), "Invalid target"
    assert all(feature in df.columns for feature in FEATURES), "Missing weather feature"

    leakage = [c for c in FORBIDDEN if c in df.columns]
    assert not leakage, f"Potential leakage columns: {leakage}"

    assert df[FEATURES].select_dtypes(include="number").shape[1] == 9
    assert df[FEATURES].apply(lambda col: pd.to_numeric(col, errors="coerce").notna().all()).all().all()

    print("\nTarget distribution by year:")
    print(
        df.groupby(df["date"].dt.year)["target_fire_next_day"]
        .agg(["count", "sum", "mean"])
        .to_string()
    )

    print("\nChronological split:")
    for year, label in [(2023, "TRAIN"), (2024, "VALIDATION"), (2025, "TEST")]:
        part = df[df["date"].dt.year == year]
        print(f"{label}: {len(part)} rows | {part['date'].min().date()} to {part['date'].max().date()}")

    print("\nFeatures:", FEATURES)
    print("Leakage columns:", leakage)
    print("Missing values:", df.isna().sum().sum())
    print("\nALL AUDIT CHECKS PASSED!")


if __name__ == "__main__":
    main()
