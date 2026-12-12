# FIRMS Detection Anomaly Investigation: April–May 2024

## Objective

Investigate the unusually high VIIRS FIRMS detection counts observed
in Uttarakhand during April and May 2024.

## Monthly Detection Counts

| Year | April | May |
|---|---:|---:|
| 2023 | 2,850 | 1,838 |
| 2024 | 14,812 | 9,670 |
| 2025 | 3,859 | 1,733 |

April and May 2024 recorded approximately five times as many detections
as the corresponding months in 2023.

## Daily Detection Analysis

| Year | Month | Observed dates | Mean daily detections | Median |
|---|---|---:|---:|---:|
| 2023 | April | 29 | 98.28 | 62 |
| 2024 | April | 30 | 493.73 | 442.5 |
| 2025 | April | 29 | 133.07 | 110 |
| 2023 | May | 27 | 68.07 | 52 |
| 2024 | May | 29 | 333.45 | 103 |
| 2025 | May | 30 | 57.77 | 26 |

## Acquisition Pass Analysis

Both morning and evening acquisition windows showed elevated detection
counts in 2024.

| Month | Year | Morning | Evening |
|---|---:|---:|---:|
| April | 2023 | 1,492 | 1,358 |
| April | 2024 | 6,704 | 8,108 |
| April | 2025 | 2,191 | 1,668 |
| May | 2023 | 1,199 | 639 |
| May | 2024 | 4,605 | 5,065 |
| May | 2025 | 1,400 | 333 |

The anomaly is not confined to a single acquisition window.

## Highest Detection Days in 2024

| Date | Morning | Evening | Total |
|---|---:|---:|---:|
| 2024-05-05 | 802 | 1,069 | 1,871 |
| 2024-05-01 | 739 | 823 | 1,562 |
| 2024-04-25 | 728 | 812 | 1,540 |
| 2024-05-04 | 572 | 918 | 1,490 |
| 2024-05-02 | 494 | 948 | 1,442 |

Elevated counts occurred across multiple dates and both acquisition windows.

## Investigation Findings

- The increase is present in the original raw FIRMS detection records.
- The increase is also visible across multiple approximate geographic
  locations, rather than only a few isolated coordinates.
- Satellite and instrument identifiers remained consistent in the
  inspected records.
- Scan and track distributions were broadly similar across years.
- FRP median and confidence distributions did not show an obvious
  change sufficient to explain the increase.
- Morning and evening acquisition windows both recorded higher counts.

## Limitations

- FIRMS detections are satellite-observed thermal anomalies, not
  independently confirmed forest-fire incidents.
- Detection counts alone cannot establish the actual number or severity
  of forest fires.
- Observed dates represent dates with records in the CSV, not verified
  satellite observation coverage.
- The exact environmental, operational, or data-source cause of the
  2024 anomaly has not been established.
- The anomaly may influence the target distribution and model
  generalization across years.

## Conclusion

April–May 2024 contains a substantial and unexplained increase in
raw FIRMS detections. The increase appears across both acquisition
windows and multiple dates.

This finding is documented as a source-level detection anomaly.
It should not be interpreted as proof that actual forest-fire
incidence increased by the same proportion.
