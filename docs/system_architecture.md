
# FireCast Sentinel - System Architecture

## 1. Project Overview

FireCast Sentinel is a geospatial fire-risk
prioritization platform for Uttarakhand.

It combines satellite observations, weather data,
machine learning and interactive visualization.

## 2. Data Layer

Sources:
- NASA FIRMS VIIRS
- ERA5-Land
- ESA WorldCover
- Uttarakhand administrative boundary

## 3. Data Engineering Layer

Responsibilities:
- Data cleaning
- Spatial clipping
- 10 km grid generation
- Fire aggregation
- Weather interpolation
- Temporal feature engineering
- Leakage prevention

## 4. Machine Learning Layer

Candidate algorithms:
- Logistic Regression
- Random Forest
- XGBoost

Additional components:
- Class imbalance handling
- Probability calibration
- Threshold selection
- SHAP explainability

## 5. Backend Layer

Technology: FastAPI

Planned API endpoints:

GET /api/health
GET /api/grid
GET /api/risk-map
GET /api/summary
GET /api/grid/{grid_id}
POST /api/predict

## 6. Frontend Layer

Technologies:
- React
- TypeScript
- Vite
- MapLibre GL JS
- Recharts

Dashboard modules:
- Overview
- Interactive Risk Map
- Grid Details
- Weather Analytics
- Model Insights
- About

## 7. Storage Layer

- CSV/Parquet: processed datasets
- NetCDF: raw weather data
- GeoJSON: geographical grid and boundaries
- SQLite: application metadata if required
- Model artifacts: trained models and preprocessing

## 8. Important Design Principle

Predictions must be generated only using
features available at the prediction time.

The system communicates satellite-detection
risk, not confirmed fire occurrence.
