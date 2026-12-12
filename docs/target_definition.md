
# FireCast Sentinel - ML Target Definition

## 1. Problem Statement

FireCast Sentinel aims to identify geographical grid cells
with an increased likelihood of satellite-detected fire activity
on the following UTC calendar day.

The initial study area is Uttarakhand, India.

## 2. Prediction Unit

- Geographic unit: 10 km grid cell
- Temporal unit: Daily
- Study period: February to June
- Prediction horizon: Next UTC calendar day

## 3. Target Variable

Target column:

target_fire_next_day

Binary classification:

- 1 = At least one qualifying FIRMS satellite detection
      recorded in the grid cell on the next UTC day.
- 0 = No qualifying FIRMS satellite detection recorded
      in the available dataset on the next UTC day.

## 4. Input Features

The model will use weather information available
for the current date (t).

Planned features:

- Daily mean, minimum and maximum temperature
- Mean dewpoint temperature
- Mean and maximum wind speed
- Soil moisture
- Previous 24-hour precipitation
- Previous 24-hour solar radiation
- Static geographical information

## 5. Leakage Prevention

The model must not use:

- Fire detections from the target date
- Future weather observations
- Same-day fire statistics as prediction features
- Any information unavailable at prediction time

## 6. Model Evaluation

Because positive labels are relatively rare,
accuracy alone is not sufficient.

Evaluation metrics:

- Precision
- Recall
- F1-score
- PR-AUC
- ROC-AUC
- Brier score

Use chronological, time-based validation
instead of random splitting.

## 7. Important Limitations

1. FIRMS detections are satellite active-fire observations,
   not confirmed forest-fire incidents.

2. Zero detections do not prove that no fire occurred.

3. Satellite observations can be affected by cloud cover,
   overpass timing and detection limitations.

4. The next-day label is a UTC calendar-day approximation,
   not an exact rolling 24-hour forecast.

5. The initial February 2023 dataset is a prototype,
   not sufficient for final model validation.

## 8. Intended Output

The system will eventually provide:

- Grid-wise fire-risk scores
- Risk-priority categories
- Geographical risk visualization
- Model confidence and explanation
- Information to support human-led monitoring decisions
