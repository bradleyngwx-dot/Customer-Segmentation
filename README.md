# Customer Insights: Segmentation and Repeat-Purchase Prediction

## Problem statement

An online retailer wants to understand customer purchasing patterns and which existing customers are likely to purchase again within the next 30 days. We will use each eligible customer's purchases from the preceding 90 days to estimate that customer's likelihood of making a purchase during the following 30 days. Customer segments and purchase rankings can support marketing planning, but establishing whether a campaign increases sales requires an experiment or suitable causal data.

The prediction target is purchase within 30 days. A customer who does not purchase in that period has not necessarily left the business permanently.

## Starting prediction design

- One model row represents one eligible customer at one historical prediction cutoff.
- Eligible customers have at least one valid purchase during the preceding 90 days.
- Features use only purchases in the 90 days before the cutoff.
- The label is `1` if the customer purchases in the next 30 days and `0` otherwise, provided the full outcome window is observed.
- Customer identifiers identify rows and are excluded from model inputs.

## Planned scope

A local Python analysis and ML pipeline, a small SQLite learning component, and a Streamlit dashboard using UCI Online Retail data. Work will progress through framing and setup, data audit, EDA and SQL, customer snapshots and segmentation, prediction models, final evaluation, dashboard, and portfolio packaging.

## Raw data and modelling unit

The raw workbook contains transaction line items. Rows with the same invoice number can describe different products in one order. A customer can have multiple orders. Later, the modelling table will aggregate eligible line items into one customer row per prediction cutoff.

## Current status

The notebook builds one customer snapshot for each of three cutoffs: 1 July (training), 1 September (validation), and 1 November 2011 (final test). Each snapshot uses the previous 90 days for purchase features and the next 30 days for its binary purchase label. Its saved checks show 1,969 July customers (617 positive labels), 1,923 September customers (728 positive labels), and 2,461 November customers (1,056 positive labels). It creates rule-based RFM groups and an initial K=3 K-means segmentation. July-fitted preprocessing and cluster centres are applied to September, where the recent repeat, higher-spending group also has an above-average repurchase rate. Original customer snapshots have been exported to local CSVs for the prediction stage. The data audit and final cleaning policy remain incomplete; no supervised prediction model has been trained. See [the current handoff](docs/handoff.md), [progress](docs/progress.md), and [the setup guide](docs/setup.md).


## Testing

After obtaining the models, and the findings, how can I verify the results? Before moving onto evaluating the models, I made sure to first verify that the data used to train the models have no temporal leakages.

Tests for temporal leakage include:
Mutation testing: After the first run of mutation testings, where I included leaked historical boundaries, outcome boundaries and future spending, the test cases were able to detect the temporal leakage. After removing the leaked features, the mutation tests were run again and all tests passed.

Future-data removal invariance: Verified that removing all transactions on or after the prediction cutoff left historical RFM features and customer eligibility unchanged, while repurchase labels changed as expected. Validated the automated pytest test through mutation testing, successfully detecting all three deliberately introduced leakage scenarios involving recency, frequency and monetary value.

## Data source and attribution

- Dataset: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail).
- Source file: the original `Online Retail.xlsx`, kept unchanged in `data/raw/`.
- Attribution: Chen, D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33.
- License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/), as listed by UCI.
- Local download/extraction date: 11 October 2026.
- Workbook SHA-256 checksum: `43465A06F2CCF7C8B5BD2892BC7DEFB52F97487934FE93B16AE4C3936424676D`.
- Published dataset metadata is a starting reference. The learner confirmed the loaded shape and first five rows; the full data-quality audit is next.

See [progress](docs/progress.md), [learning notes](docs/learning_log.md), and [initial design decisions](docs/decisions.md).
