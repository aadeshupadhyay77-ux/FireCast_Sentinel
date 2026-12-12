
# FireCast Sentinel - Model Experiment Plan

## 1. Prediction Objective

Predict whether a 10 km grid cell will have
at least one qualifying FIRMS satellite detection
on the next UTC calendar day.

## 2. Candidate Models

### Model 1: Logistic Regression
Purpose:
- Baseline classification model.
- Establish a simple performance benchmark.
- Use class_weight="balanced" as an experiment.

### Model 2: Random Forest
Purpose:
- Capture nonlinear relationships.
- Understand feature interactions.
- Evaluate class imbalance handling.

### Model 3: XGBoost
Purpose:
- Gradient boosting for structured data.
- Capture complex feature interactions.
- Compare performance with baseline models.

## 3. Validation Strategy

Use chronological validation.

- Training: earliest available dates.
- Validation: subsequent unseen dates.
- Testing: latest unseen dates.

Do not randomly split grid-day records.

## 4. Evaluation Metrics

Primary:
- PR-AUC
- Recall
- Precision
- F1-score

Additional:
- ROC-AUC
- Brier score
- Confusion matrix

## 5. Class Imbalance

Positive labels are relatively rare.

Experiments:
- Class weighting
- Threshold tuning
- Precision-recall analysis

Do not rely on accuracy alone.

## 6. Model Explainability

Use SHAP to investigate:
- Important weather features.
- Feature contributions.
- Model behaviour across grid cells.

## 7. Experiment Tracking

For every experiment record:
- Dataset version
- Model configuration
- Training period
- Validation period
- PR-AUC
- Recall
- Precision
- F1-score
- Brier score

## 8. Final Model Selection

Select the model based on:
- Generalization to unseen dates.
- Useful precision and recall.
- Calibration quality.
- Operational alert capacity.

Do not select a model using training performance alone.

## 9. Current Limitation

The February 2023 prototype is insufficient
for final model selection or reliable generalization.
Multi-year weather and fire data are required.
