import json
import joblib
import numpy as np
import pandas as pd

from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    average_precision_score,
    roc_auc_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    f1_score,
)

BASE = Path(__file__).resolve().parents[1]

DATA_FILE = BASE / "data/processed/firecast_training_dataset_2023_2025.csv"
MODEL_DIR = BASE / "ml/models"
REPORT_DIR = BASE / "reports"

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

TARGET = "target_fire_next_day"


def evaluate_model(name, model, X_train, y_train, X_val, y_val):
    print(f"\nTraining {name}...")

    model.fit(X_train, y_train)

    probabilities = model.predict_proba(X_val)[:, 1]
    predictions = (probabilities >= 0.5).astype(int)

    precision, recall, thresholds = precision_recall_curve(y_val, probabilities)

    f1_values = (
        2 * precision[:-1] * recall[:-1]
        / (precision[:-1] + recall[:-1] + 1e-12)
    )

    best_index = int(np.argmax(f1_values))
    best_threshold = float(thresholds[best_index])

    best_predictions = (probabilities >= best_threshold).astype(int)

    metrics = {
        "model": name,
        "validation_average_precision": float(
            average_precision_score(y_val, probabilities)
        ),
        "validation_roc_auc": float(roc_auc_score(y_val, probabilities)),
        "precision_at_0.5": float(precision_score(y_val, predictions, zero_division=0)),
        "recall_at_0.5": float(recall_score(y_val, predictions, zero_division=0)),
        "f1_at_0.5": float(f1_score(y_val, predictions, zero_division=0)),
        "best_validation_f1_threshold": best_threshold,
        "best_validation_precision": float(
            precision_score(y_val, best_predictions, zero_division=0)
        ),
        "best_validation_recall": float(
            recall_score(y_val, best_predictions, zero_division=0)
        ),
        "best_validation_f1": float(
            f1_score(y_val, best_predictions, zero_division=0)
        ),
    }

    print(json.dumps(metrics, indent=2))

    joblib.dump(model, MODEL_DIR / f"{name.lower()}_baseline.joblib")

    return metrics


def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading audited training dataset...")
    df = pd.read_csv(DATA_FILE)
    df["date"] = pd.to_datetime(df["date"])

    train = df[df["date"].dt.year == 2023]
    validation = df[df["date"].dt.year == 2024]

    X_train = train[FEATURES]
    y_train = train[TARGET]

    X_val = validation[FEATURES]
    y_val = validation[TARGET]

    print("\n===== TEMPORAL SPLIT =====")
    print("Training rows:", len(train))
    print("Validation rows:", len(validation))
    print("2025 test rows: RESERVED - NOT USED")
    print("Training positives:", int(y_train.sum()))
    print("Validation positives:", int(y_val.sum()))

    models = {
        "LogisticRegression": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(
                class_weight="balanced",
                max_iter=1000,
                random_state=42,
            )),
        ]),
        "RandomForest": RandomForestClassifier(
            n_estimators=150,
            max_features="sqrt",
            min_samples_leaf=5,
            class_weight="balanced_subsample",
            n_jobs=-1,
            random_state=42,
        ),
    }

    results = []

    for name, model in models.items():
        metrics = evaluate_model(
            name, model, X_train, y_train, X_val, y_val
        )
        results.append(metrics)

    results = sorted(
        results,
        key=lambda item: item["validation_average_precision"],
        reverse=True,
    )

    report_file = REPORT_DIR / "baseline_validation_metrics.json"

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\n===== MODEL COMPARISON =====")
    for result in results:
        print(
            result["model"],
            "| PR-AUC:",
            round(result["validation_average_precision"], 4),
            "| F1:",
            round(result["best_validation_f1"], 4),
        )

    print("\nBest validation model:", results[0]["model"])
    print("Saved models:", MODEL_DIR)
    print("Saved metrics:", report_file)
    print("\nBASELINE TRAINING COMPLETED!")


if __name__ == "__main__":
    main()
