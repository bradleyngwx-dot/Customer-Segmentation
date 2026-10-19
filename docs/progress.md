# Project progress

## Current milestone

Three cutoff-aware customer snapshots, rule-based RFM profiles, and a K=3 K-means experiment are in the notebook. July-fitted preprocessing and cluster centres have been applied to September, with similar customer profiles and repurchase-rate ordering. Original customer snapshots have been exported to local CSVs. The next stage is supervised repurchase prediction; the data audit and final cleaning policy remain incomplete. See [the current handoff](handoff.md) for results, learning preferences, and open issues.

## Completed

- Inspected the initially empty project folder.
- Confirmed Python project experience, IDE familiarity, and 4-6 hours of weekly availability.
- Explained past features versus future labels using a small purchase-date example.
- Reviewed the learner's first business statement and saved a refined version in README.md.
- Recorded the starting customer-row definition and feature/label windows.
- Added a minimal ignore file for the environment and generated assets.
- Located and verified the installed Python interpreter: Python 3.12.5. It is not currently on the shell PATH.
- Prepared manual environment commands, verification steps, and official UCI download instructions in docs/setup.md.
- Added a first-loading notebook with an empty learner inspection cell.
- Recorded the official source citation and license.
- The project `.venv` now exists and the first-stage libraries are present.
- The learner placed the original workbook in data/raw/, loaded it, and reported 541,909 rows and 8 columns.
- Verified the local workbook SHA-256 and recorded it in README.md.
- Identified raw rows as order item lines using the repeated invoice number in the first five rows.
- Corrected requirements.txt to match the direct first-stage packages present in `.venv`; a full install check remains to be run in the learner's terminal.
- In the notebook, counted missing customer IDs, cancellation lines, non-positive quantities and non-positive prices; applied the provisional valid-purchase conditions.
- Set a 1 September 2011 cutoff and filtered valid purchases to the preceding 90 days.
- Aggregated each customer's history into latest purchase date, distinct invoice count, and total positive purchase value; converted latest purchase date to recency in calendar days.
- Built a reusable snapshot function with past-only 90-day features and a separate 30-day binary outcome window.
- Created July training, September validation, and November final-test snapshots. Saved notebook checks show unique customer rows, recency ranges of 1-90 days, and both label classes in all three periods.
- Saved cohort sizes and positive-label counts: July 1,969 / 617; September 1,923 / 728; November 2,461 / 1,056. Final-test labels have not been used to select a model.
- Checked customer 12362's September snapshot against source invoice numbers and inspected its feature values and label.
- Created July recency, order-frequency, and monetary score groups using July boundaries; checked score coverage and profile counts.
- Applied the same score boundaries to September and compared profile sizes and 30-day repurchase rates. The recent, frequent, high-spending profile (`333`) was above the overall rate in both snapshots.
- Identified customer 18102 as July's highest spender (61,322.14 across 12 invoices) and inspected some of that customer's purchase lines.
- Applied log1p to frequency and spending, standardised July's three RFM measurements, plotted an elbow curve, and fitted an initial K=3 K-means model.
- Applied July's scaler and cluster centres to September; corrected a preprocessing mismatch that had incorrectly logged September recency.
- Compared original RFM profiles and observed 30-day repurchase rates across July and September. The recent repeat, higher-spending group remained above each month's overall rate.
- Checked local original-value CSV exports: July 1,969 rows, September 1,923 rows, and November 2,461 rows, each with the intended five-column schema.

## Next task

Save the executed CSV export code in the source notebook, then checkpoint the segmentation work. Initialise the currently empty prediction notebook as a valid notebook, load July and September snapshots, and establish a supervised prediction baseline before logistic regression. Keep November outcomes out of model selection. Before finalising the project, fix the early `profile_counts` reference, correct the final interpretation's cluster-3 typo to cluster 2, complete the remaining data audit and customer 18102 reconciliation, and document the final cleaning policy. The raw workbook and processed CSVs are local and ignored by Git; preserve the generation code and verify the notebook kernel when rerunning. See [handoff](handoff.md) for details.

## Not started

Remaining data audit (date parsing/coverage, missing descriptions, duplicate-looking lines, unusual entries), documented final cleaning decisions, SQL analysis, supervised prediction models and final evaluation, and dashboard.
