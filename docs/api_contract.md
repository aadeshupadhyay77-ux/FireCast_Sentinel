
# FireCast Sentinel - API Contract

## 1. Health Check

GET /api/health

Example response:

{
  "status": "healthy",
  "project": "FireCast Sentinel",
  "model_loaded": true
}

## 2. Risk Map

GET /api/risk-map

Example response:

{
  "prediction_date": "2026-12-12",
  "target_date": "2026-12-13",
  "unit": "10km_grid",
  "risk_type": "next_day_satellite_detection_probability",
  "cells": [
    {
      "grid_id": "UK_001",
      "risk_probability": 0.78,
      "risk_category": "high"
    }
  ]
}

## 3. Grid Details

GET /api/grid/{grid_id}

Example response:

{
  "grid_id": "UK_001",
  "risk_probability": 0.78,
  "risk_category": "high",
  "weather": {
    "temperature_mean_c": 18.5,
    "wind_speed_mean_ms": 2.4,
    "soil_moisture_mean": 0.21,
    "precip_mm": 0.0
  }
}

## 4. Dashboard Summary

GET /api/summary

Example response:

{
  "total_grid_cells": 614,
  "high_risk_cells": 45,
  "medium_risk_cells": 120,
  "low_risk_cells": 449,
  "prediction_target": "next_day_satellite_detection"
}

## 5. Prediction Endpoint

POST /api/predict

Input:
- Weather features
- Geographic features
- Prediction date

Output:
- Risk probability
- Risk category
- Model version

## 6. Risk Categories

Initial display thresholds:

- Low: probability below 0.30
- Medium: 0.30 to below 0.60
- High: 0.60 and above

IMPORTANT:
These are provisional UI thresholds only.
Final operational thresholds must be selected
using validation data and alert-capacity analysis.

## 7. Important Semantics

Risk probability refers to the model-estimated
probability of a qualifying FIRMS satellite
detection on the next UTC calendar day.

It is not a confirmed fire probability.
