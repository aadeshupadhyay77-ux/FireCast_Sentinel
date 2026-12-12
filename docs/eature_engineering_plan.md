
# FireCast Sentinel - Feature Engineering Plan

## 1. Weather Features

- temperature_mean
- temperature_min
- temperature_max
- dewpoint_mean
- wind_speed_mean
- wind_speed_max
- soil_moisture_mean
- precip_mm
- solar_radiation_mj_m2

## 2. Temporal Features

- month
- day_of_year
- day_sin
- day_cos

Cyclic encoding:

day_sin = sin(2 * pi * day_of_year / 365.25)

day_cos = cos(2 * pi * day_of_year / 365.25)

This represents seasonal continuity.

## 3. Geographic Features

- state_coverage_pct
- elevation
- tree_cover_fraction
- shrub_fraction
- grassland_fraction
- cropland_fraction

## 4. Historical Fire Features

Potential future features:

- fire_activity_previous_1_day
- fire_activity_previous_3_days
- fire_activity_previous_7_days

All historical features must use observations
strictly before the prediction date.

## 5. Leakage Prevention

- Never use target-day fire observations as input.
- Never use future weather information.
- Fit preprocessing transformations only on training data.
- Perform chronological validation.

## 6. Model Candidates

1. Logistic Regression
2. Random Forest
3. XGBoost

## 7. Model Evaluation

- Precision
- Recall
- F1-score
- PR-AUC
- ROC-AUC
- Brier Score
