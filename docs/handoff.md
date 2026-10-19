# Handoff: segmentation to repurchase prediction

Updated 19 October 2026. Current working branch: `k-clustering`.

## Learning preference

The user is new to the data science workflow and wants to understand decisions rather than follow unexplained instructions. Explain the question an experiment answers, why it is the next useful test, and how its possible results affect the next decision. Work in small steps and explain unfamiliar code. Preserve the learner's work.

## Project design

- UCI Online Retail transaction data; one snapshot row per eligible customer at a cutoff.
- Features use valid purchases in the preceding 90 days; `label` records a valid purchase in the following 30 days.
- July 2011 is training, September validation, and November final test. Keep November outcomes out of model selection.
- Repeated customers across dates are allowed by this existing-customer design. CustomerID is an identifier, not an input feature.
- Observed repurchase rates do not establish the additional purchases a marketing campaign would cause.

## Completed segmentation experiment

Source: `notebooks/01_data_loading.ipynb`.

- Original features: `daysSinceLastPurchase`, `numPurchases`, `totalValue`.
- Rule-based RFM bins fitted from July and applied to September.
- K-means experiment: log1p frequency and spending only, then standardise all three features using July. Recency is not logged.
- July K-means uses K=3, random_state=42, n_init=20. An elbow curve was plotted; K=3 remains an initial choice rather than a proven optimum.
- September uses the same log transformation, July scaler.transform, and July kmeans_model.predict. A bug that logged September recency was corrected and the corrected pipeline was independently rerun against the original workbook.
- Profile summaries use original RFM values and medians; K-means centres themselves use means in transformed space.

| Cluster | Description | July customers | July repurchase | September customers | September repurchase |
|---|---|---:|---:|---:|---:|
| 0 | Recent, low frequency | 907 | 25.69% | 802 | 31.55% |
| 1 | Less recent, low frequency | 699 | 22.89% | 743 | 28.26% |
| 2 | Recent repeat, higher spending | 363 | 61.71% | 378 | 70.11% |

Overall repurchase rates are 31.34% in July and 37.86% in September. The profile and rate ordering carries over to September; this does not establish campaign effectiveness or stability in every future month.

## Data transfer to the next notebook

The following local files were checked for their row counts and expected five-column schema:

- `data/processed/train_jul_2011.csv`: 1,969 rows.
- `data/processed/validation_sep_2011.csv`: 1,923 rows.
- `data/processed/test_nov_2011.csv`: 2,461 rows.

Columns: CustomerID, daysSinceLastPurchase, numPurchases, totalValue, label. These are original values, not logged/scaled values. Load CustomerID as a string. Raw and processed data are ignored by Git; a Git checkout on another machine needs the original workbook and regenerated exports.

The CSV export code was not visible in the saved source notebook during the handoff check. Ask the learner to save the executed export cell so the exports can be reproduced. `notebooks/02_repurchase_prediction.ipynb` currently exists as a zero-byte placeholder; save a valid notebook before using it or including it in a finished notebook commit.

## Next work

1. Save the export code and checkpoint the segmentation work. No commit or push was made during this handoff.
2. Initialise the prediction notebook and load July and September CSVs independently of the previous notebook's Python session.
3. Explain the distinction between unsupervised segmentation and supervised purchase prediction. Establish a baseline using July's overall purchase probability, then try logistic regression with past RFM features and the future label.
4. Choose evaluation measures according to the intended prediction use before comparing results. Train on July, compare on September, and keep November for final evaluation. After choices are fixed, a final refit can use July plus September, including refitting preprocessing on that combined training data.

## Open issues before finalising the project

- The source notebook still references profile_counts before its assignment, with a saved NameError. Fix the cell order before claiming it runs from a fresh kernel.
- The final September interpretation mistakenly says cluster 3 has the highest repurchase rate; the correct label is cluster 2.
- A statement suggesting that the lower-rate segment has greater marketing growth potential is a hypothesis, not a demonstrated result.
- The data audit and final cleaning policy remain incomplete, including the previously noted reconciliation of customer 18102's July history.
- requirements.txt still lists only the initial loading dependencies; scikit-learn and matplotlib need to be recorded when preparing the reproducible modelling environment.
