# Learning log

## 11 October 2026 - Problem framing

- Background: experience building HustleBuddy with Python and comfortable using an IDE such as VS Code.
- Planned availability: 4-6 hours per week.
- Reviewed the distinction between past information, the model's prediction, and a later observed outcome.
- For a 1 September cutoff, a 20 August purchase can contribute to features; a 10 September purchase gives a positive 30-day label.
- Wording correction: a past purchase is input information, not the prediction itself.
- Drafted the business motivation: understand repeat purchasing and use the information to support resource planning.
- Refined the target from a general repurchase rate to an individual customer's purchase within the next 30 days, using the preceding 90 days as input history.
- Discussed the distinction between predicting purchases and proving that marketing contact causes additional sales.

## 11 October 2026 - Setup and source loading

- Explained that a project-specific virtual environment isolates Python dependencies.
- Prepared explicit environment-Python commands so PowerShell activation is optional.
- Confirmed that the project will use the real UCI Online Retail dataset and original workbook.
- Prepared a pandas loading scaffold with identifiers read as text and all rows retained.
- The learner's next exercise is to inspect table shape and first rows and interpret the raw observation unit.
- At this point in the setup exercise, installation, download, inspection, and cleaning were still unverified; the later entry below records the completed first inspection.

## 11 October 2026 - First real-data inspection

- Activated the project `.venv` and loaded the local Online Retail workbook through the starter notebook.
- Reported `df.shape == (541909, 8)` and shared the first five rows.
- Initial interpretation was that each row was a customer order. The first five records all share invoice `536365` and customer `17850` but have different product codes. This shows that raw rows are item lines within one order.
- The distinction matters because order frequency must count distinct invoices, while customer-level modelling features must combine several item rows and potentially several orders.
- The corrected raw-row interpretation has been explained; a learner restatement has not yet been recorded.

Next learning task: audit missing CustomerID values, report the count and share, and explain why those rows cannot be assigned to a known customer for modelling.
