import joblib
import pandas as pd

from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE / "ml/models/logisticregression_baseline.joblib"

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

_model = None


def get_model():
    global _model

    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

        _model = joblib.load(MODEL_PATH)

    return _model


def predict_fire_risk(features: dict) -> dict:
    missing = [name for name in FEATURES if name not in features]

    if missing:
        raise ValueError(f"Missing features: {missing}")

    values = pd.DataFrame(
        [[float(features[name]) for name in FEATURES]],
        columns=FEATURES,
    )

    score = float(get_model().predict_proba(values)[0, 1])

    if score >= 0.7:
        category = "HIGH"
    elif score >= 0.4:
        category = "MODERATE"
    else:
        category = "LOW"

    return {
        "experimental_score": round(score * 100, 2),
        "risk_category": category,
        "score_type": "uncalibrated_model_score",
        "disclaimer": (
            "Experimental next-day model score, not a calibrated "
            "fire probability or confirmed fire prediction."
        ),
    }
