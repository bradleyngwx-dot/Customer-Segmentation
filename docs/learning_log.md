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

## 12 October 2026 - Transferable lessons from customer snapshots

These are reasoning tools to practise, not claims that every audit or model check is finished.

### 1. Define the row before writing aggregation code

The raw workbook's grain is an invoice item line. The prediction table's grain is one eligible customer at one cutoff. A customer may have several invoices, and an invoice may have several lines. Ask of every table: *What does one row represent? What is its key?* If the answer changes, specify the aggregation. Here, `CustomerID` and cutoff identify a prediction row; `InvoiceNo` identifies an order for frequency counting. The saved checks show one customer row per cutoff, but the cutoff is currently represented by separate tables rather than a column.

### 2. Let the business event determine cleaning rules

For the question "will this known customer make a purchase?", a modelling purchase currently requires a known customer ID, a non-cancellation invoice, positive quantity, and positive unit price. Missing-ID lines cannot be assigned to a customer, but may still matter for a separate store-level sales description. A return is a real record, yet it is not a new positive purchase. Positive line value is gross purchase value, not profit or necessarily net sales. Inspect duplicate-looking lines and unusual entries before excluding them: their appearance alone does not prove an error. Cleaning rules should be stated as definitions tied to the question, with counts of what they exclude.

### 3. Treat a cutoff as an information boundary

At cutoff `t`, features may use only valid records in `[t - 90 days, t)`; the label uses `[t, t + 30 days)`. The start is included and the end is excluded. A purchase exactly at `t` is an outcome, not history. Reusing September's `cutoff` while constructing July history would introduce future information; the reusable function reduces that risk by deriving both windows from one cutoff argument. For any candidate feature, ask: *Could I have known this value when I made the prediction?*

### 4. Choose aggregations for their meaning

- `max(InvoiceDate)` finds the most recent historical purchase; subtracting it from the cutoff produces recency. Do not subtract a date from the future label window.
- `nunique(InvoiceNo)` counts orders. Counting lines would mistake a multi-item order for several purchases.
- `sum(Quantity * UnitPrice)` measures total positive purchase value under the working valid-purchase rule.
- `CustomerID` links records and labels. Its numeric-looking code is not a meaningful continuous predictor.

The date of the last purchase is useful for constructing recency; the intended simple model inputs are numerical past-behaviour features such as recency, frequency, and value, not the raw timestamp.

### 5. Create labels only for the eligible cohort

Start from customers who purchased in the history window, then ask whether each appears among valid purchasers in the next 30 days. A customer first appearing in the outcome window is not an eligible existing customer at that cutoff. A `0` means no observed valid purchase in that complete 30-day window; it does not mean permanent churn. Never assign a negative label when the data ends before the full outcome window can be observed.

### 6. Evaluate in the order decisions would be made

The notebook builds July training, September validation, and November final-test snapshots. Earlier labels are observable before the next prediction date. Use July to fit; use September to compare models and choose settings; consult November once after choices are fixed. The same customer can appear at different cutoffs because the task concerns existing customers over time. This split does not measure generalisation to entirely unseen customer identities. Fitting preprocessing on all three periods would leak later information even if the model itself is fitted only on July.

Saved snapshot checks: July 1,969 customers with 617 positive labels (31.3%); September 1,923 with 728 (37.9%); November 2,461 with 1,056 (42.9%). These are cohort descriptions, not predictive performance. Different positive rates are a reason to inspect time variation, not proof of a particular cause.

### 7. Keep prediction claims separate from causal claims

A model may rank customers by probability of buying without any contact. That does not show that contacting those customers would create extra purchases. Likewise, a non-purchase over 30 days does not establish churn. Business recommendations must match what the data and evaluation actually establish.

### Manual understanding check before modelling

For one customer and one cutoff, locate the source invoice lines and independently compute: distinct order count, total positive purchase value, latest purchase date, calendar-day recency, and whether a valid purchase occurs in the next 30 days. Then verify the notebook row. Explain why a purchase exactly at the cutoff belongs to the label and why two item lines on one invoice add only one to frequency.

Open work: finish the data-quality audit and final cleaning decisions; manually verify at least one snapshot row; build RFM groups; then establish supervised baselines before more complex models.
