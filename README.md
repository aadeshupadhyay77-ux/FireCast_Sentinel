# FireCast Sentinel
### Experimental Geospatial Forest-Fire Risk Intelligence Platform

FireCast Sentinel is an experimental machine-learning and geospatial platform designed to analyze environmental conditions and prioritize areas for next-day satellite fire-detection risk assessment in Uttarakhand, India.

The platform combines satellite active-fire observations, environmental data, spatial grid analytics, a machine-learning baseline, and an interactive web dashboard.

> **Research prototype:** FireCast Sentinel is not an operational early-warning system. Its predictions are experimental and must not be treated as confirmed forest fires or used as the sole basis for emergency decisions.

---

## 1. Project Overview

Forest-fire monitoring involves analyzing multiple environmental and geographical factors. FireCast Sentinel explores how satellite observations and weather variables can be combined to estimate the relative likelihood of a next-day satellite fire detection.

The platform provides:

- Interactive geospatial fire-risk visualization.
- Environmental and weather analytics.
- Spatial grid-based fire statistics.
- Experimental machine-learning predictions.
- Model insights and analytics.
- User registration and authentication.
- Protected prediction API.

### Primary Objective

Develop an integrated platform for exploring historical fire observations and experimental next-day satellite detection risk across Uttarakhand.

---

## 2. Key Features

### Geospatial Intelligence
- Interactive map using MapLibre GL.
- Spatial grid-based visualization.
- Geographic exploration of fire observations.
- Fire-risk map interface.

### Fire Analytics
- Historical satellite fire-detection analysis.
- Grid-level fire statistics.
- Fire detection trends and environmental analytics.
- Forest-cover-related analysis.

### Machine Learning
- Logistic Regression baseline model.
- Nine environmental input features.
- Experimental next-day satellite detection score.
- Risk categories: LOW, MODERATE and HIGH.
- Model insights and prediction interface.

### Authentication and Security
- User registration and login.
- SQLite-based user database.
- Argon2 password hashing.
- JWT-based authentication.
- Protected frontend dashboard routes.
- Protected prediction API.
- Logout functionality.

### Dashboard
- Overview dashboard.
- Fire Risk Map.
- Weather Analytics.
- Grid Details.
- Model Insights.
- Live Prediction.

---

## 3. Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Styling | CSS |
| Maps | MapLibre GL |
| Icons | Lucide React |
| Backend | Python, FastAPI |
| API Server | Uvicorn |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Database | SQLite |
| Authentication | JWT, Argon2 |
| Satellite Data | NASA FIRMS VIIRS |
| Weather Data | ERA5 |
| Development | VS Code / PyCharm, PowerShell |

---

## 4. Data Sources

### NASA FIRMS

NASA Fire Information for Resource Management System (FIRMS) provides satellite-based active-fire and thermal-anomaly observations.

The project uses VIIRS active-fire observations as an input for historical fire-detection analysis.

NASA FIRMS:
https://firms.modaps.eosdis.nasa.gov/

### ERA5

ERA5 provides historical atmospheric and land-related environmental variables used in the project's weather analysis and feature engineering.

Copernicus Climate Data Store:
https://cds.climate.copernicus.eu/

### Data Processing

The project explores:
- Satellite observation processing.
- Geographic filtering for Uttarakhand.
- Spatial grid generation.
- Weather-data alignment.
- Environmental feature engineering.
- Next-day target generation.

The final model dataset is derived through preprocessing and alignment of the underlying data sources.

---

## 5. Machine Learning Approach

FireCast Sentinel currently uses a Logistic Regression baseline.

### Model Input Features

The prediction interface accepts nine environmental features:

| Feature | Unit |
|---|---|
| Mean Temperature | Â°C |
| Maximum Temperature | Â°C |
| Minimum Temperature | Â°C |
| Mean Dewpoint | Â°C |
| Mean Wind Speed | m/s |
| Maximum Wind Speed | m/s |
| Mean Soil Moisture | mÂ³/mÂ³ |
| Precipitation | mm |
| Solar Radiation | MJ/mÂ² |

### Prediction Output

The API returns:
- Experimental model score.
- Risk category.
- Score type.
- Scientific disclaimer.

The displayed score is an uncalibrated model score, not a calibrated probability of a forest fire.

Risk-category thresholds are provisional and have not been operationally validated.

### Target Interpretation

The modeling task concerns next-day satellite fire detection within a spatial grid.

A positive target represents a satellite detection under the project's labeling methodology. A negative target represents the absence of a recorded detection, not proof that no fire occurred.

--### Project Structure-

FireCast-Sentinel/
├── backend/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── database.py
│   └── main.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   └── pages/
│   ├── package.json
│   └── vite.config.ts
│
├── ml/
│   ├── models/
│   └── artifacts/
│
├── data/
├── docs/
│   ├── analysis/
│   └── screenshots/
│
├── notebooks/
├── reports/
├── scripts/
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md


## GitHub Repository

[FireCast Sentinel](https://github.com/aadeshupadhyay77-ux/FireCast_Sentinel)


## Application Preview

### Overview Dashboard

![FireCast Sentinel Overview](docs/screenshots/overview.png)


## Automated Testing

FireCast Sentinel includes automated API and authentication tests using Pytest.

### Run Tests

Run the following command from the project root:

    python -m pytest tests/ -v

### Test Coverage

| Test | Purpose |
|---|---|
| Root Endpoint | Verify API availability |
| Health Endpoint | Check API and ML model status |
| User Registration | Verify account creation |
| Invalid Login | Verify authentication failure |
| Protected User Route | Verify JWT authentication |
| Protected Prediction Route | Reject unauthenticated requests |
| Prediction Validation | Reject negative wind speed |

**Latest Test Result:** 7 passed.

### Feature Drift Analysis

To investigate the difference between validation and test performance, a
year-wise weather feature distribution analysis and Population Stability
Index (PSI) analysis were performed.

**Comparison:** 2023 training data vs 2025 test data.

| Feature | PSI | Interpretation |
|---|---:|---|
| Dewpoint Mean | 0.0622 | Low |
| Soil Moisture Mean | 0.0472 | Low |
| Solar Radiation | 0.0425 | Low |
| Minimum Temperature | 0.0331 | Low |
| Maximum Temperature | 0.0225 | Low |
| Mean Temperature | 0.0209 | Low |
| Precipitation | 0.0112 | Low |
| Maximum Wind Speed | 0.0090 | Low |
| Mean Wind Speed | 0.0037 | Low |

All nine features have PSI values below 0.1, indicating relatively low
distribution change under commonly used PSI heuristics.

**Key observation:** The decline in test performance cannot be explained
by substantial marginal weather-feature distribution changes alone.

The target positive rate also changed from approximately 6.20% in 2024
validation data to 2.07% in 2025 test data. Changes in target prevalence
or in the relationship between environmental features and satellite
detections may contribute to performance differences, but further
investigation is required.

PSI is a descriptive monitoring metric. Low PSI does not rule out
concept drift, changes in feature-target relationships, or changes in
satellite observation patterns. PSI thresholds are heuristics, not
universal statistical significance tests.

**Analysis artifacts:**
- `scripts/analyze_feature_drift.py`
- `reports/feature_drift_by_year.csv`
- `reports/feature_psi_2023_vs_2025.csv`

