import json
import joblib
import pandas as pd

from pathlib import Path
from sklearn.metrics import (
    average_precision_score,
    roc_auc_score,
    brier_score_loss,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

BASE = Path(__file__).resolve().parents[1]

DATA_FILE = BASE / "data/processed/firecast_training_dataset_2023_2025.csv"
MODEL_DIR = BASE / "ml/models"
REPORT_FILE = BASE / "reports/baseline_validation_metrics.json"
OUTPUT_FILE = BASE / "reports/final_test_metrics_2025.json"

FEATURES = [
    "temp_mean_c", "temp_max_c", "temp_min_c",
    "dewpoint_mean_c", "wind_speed_mean_ms",
    "wind_speed_max_ms", "soil_moisture_mean",
    "precip_mm", "solar_radiation_mj_m2",
]


def main():
    df = pd.read_csv(DATA_FILE)
    df["date"] = pd.to_datetime(df["date"])

    test = df[df["date"].dt.year == 2025].copy()
    X_test = test[FEATURES]
    y_test = test["target_fire_next_day"]

    with open(REPORT_FILE, "r", encoding="utf-8") as f:
        validation_results = json.load(f)

    results = []

    print("===== 2025 UNSEEN TEST SET =====")
    print("Rows:", len(test))
    print("Positive labels:", int(y_test.sum()))
    print("Positive rate:", round(y_test.mean() * 100, 3), "%")

    for item in validation_results:
        name = item["model"]
        threshold = item["best_validation_f1_threshold"]

        model_path = MODEL_DIR / f"{name.lower()}_baseline.joblib"
        model = joblib.load(model_path)

        probabilities = model.predict_proba(X_test)[:, 1]
        predictions = (probabilities >= threshold).astype(int)

        tn, fp, fn, tp = confusion_matrix(
            y_test, predictions, labels=[0, 1]
        ).ravel()

        metrics = {
            "model": name,
            "threshold_from_2024_validation": threshold,
            "test_average_precision": float(
                average_precision_score(y_test, probabilities)
            ),
            "test_roc_auc": float(roc_auc_score(y_test, probabilities)),
            "test_brier_score": float(
                brier_score_loss(y_test, probabilities)
            ),
            "test_precision": float(
                precision_score(y_test, predictions, zero_division=0)
            ),
            "test_recall": float(
                recall_score(y_test, predictions, zero_division=0)
            ),
            "test_f1": float(
                f1_score(y_test, predictions, zero_division=0)
            ),
            "true_positives": int(tp),
            "false_positives": int(fp),
            "false_negatives": int(fn),
            "true_negatives": int(tn),
        }

        results.append(metrics)

        print(f"\n{name}")
        print(json.dumps(metrics, indent=2))

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)

    print("\nSaved test report:", OUTPUT_FILE)
    print("\n2025 TEST EVALUATION COMPLETED!")


if __name__ == "__main__":
    main()
