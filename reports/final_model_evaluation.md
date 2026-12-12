# Final ML Model Evaluation — 2025 Test Set

## Evaluation Methodology

- Training data: 2023
- Validation data: 2024
- Unseen test data: 2025
- Decision thresholds were selected using 2024 validation data.
- No threshold tuning was performed on the 2025 test set.

## Test Results

| Metric | Random Forest | Logistic Regression |
|---|---:|---:|
| Average Precision | 0.0700 | 0.0830 |
| ROC-AUC | 0.7871 | 0.7991 |
| Brier Score | 0.0244 | 0.1870 |
| Precision | 0.0700 | 0.0906 |
| Recall | 0.3588 | 0.4149 |
| F1 Score | 0.1171 | 0.1487 |

## Confusion Matrix Counts

| Metric | Random Forest | Logistic Regression |
|---|---:|---:|
| True Positives | 666 | 770 |
| False Positives | 8,852 | 7,728 |
| False Negatives | 1,190 | 1,086 |
| True Negatives | 78,936 | 80,060 |

## Model Selection

Logistic Regression is selected as the current experimental
classification model because it achieved better Average Precision,
ROC-AUC, precision, recall and F1 on the unseen 2025 test set.

Random Forest achieved a lower Brier Score, but neither model
demonstrated satisfactory probability calibration.

## Calibration Limitation

The 2025 test positive prevalence was approximately 2.07%.
A constant predictor using this prevalence gives a descriptive
Brier reference of approximately 0.0203.

Both models have higher Brier scores than this reference.
The constant predictor uses the observed test prevalence and
is not a deployable forecasting baseline.

Therefore, model outputs must be treated as uncalibrated
experimental scores, not actual fire probabilities.

## Important Limitations

- FIRMS thermal detections are not confirmed forest-fire incidents.
- The target represents next-day satellite detection at a grid cell.
- The 2024 target distribution contains a substantial unexplained
  April-May detection anomaly.
- Generalization across years remains a concern.
- Risk-category thresholds are provisional and require further
  validation before operational use.

## Conclusion

Logistic Regression is retained as the current experimental
classifier based on 2025 classification metrics.

Further work should focus on calibration, temporal generalization,
data quality, and independent validation before any operational
fire-risk claims are made.
