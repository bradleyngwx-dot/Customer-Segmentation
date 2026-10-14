# Project progress

## Current milestone

Three cutoff-aware customer snapshots and rule-based RFM profiles are in the notebook. The data audit is still incomplete, so the valid-purchase filter is a working rule rather than a final cleaning policy.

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

## Next task

Reconcile customer 18102's July total and invoice count against all valid purchase lines in the July lookback. The notebook's current `history_df` uses the September cutoff, and its displayed `.head(20)` does not complete that check. Also move or remove the `profile_counts` reference that appears before its assignment so the notebook can run in order. Finish the remaining data audit and document the cleaning policy. Then try K-means as an optional comparison with the existing RFM groups, or move to simple purchase-prediction baselines trained on July and compared on September. Keep November outcomes out of model selection. The raw workbook is present locally in `data/raw/` and is ignored by Git; verify the active notebook kernel before rerunning from a fresh session.

## Not started

Remaining data audit (date parsing/coverage, missing descriptions, duplicate-looking lines, unusual entries), documented final cleaning decisions, SQL analysis, K-means clustering, model training, evaluation, and dashboard.
