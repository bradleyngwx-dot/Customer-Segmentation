# Project progress

## Current milestone

Stage 2 - Data audit and cleaning.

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

## Next task

Continue the learner-led data audit: count missing CustomerID rows, compute their share of all line items, and explain why they cannot be assigned to known customers for modelling. Later audit cancellations, non-positive quantities/prices, dates, duplicate-looking lines, and unusual entries before writing cleaning rules. Run `python -m pip check` from `.venv` when convenient to verify the installed packages.

## Not started

Cleaning decisions, SQL analysis, feature implementation, segmentation, model training, evaluation, and dashboard.
