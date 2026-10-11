# Initial design decisions

These are the starting defaults from the project brief. They are documented specifications, not conclusions from data analysis.

- Observation unit: one customer at one historical prediction cutoff.
- Lookback: 90 days, including the start and excluding the cutoff: `[cutoff - 90 days, cutoff)`.
- Eligibility: at least one valid purchase in the lookback.
- Outcome window: 30 days, including the cutoff and excluding the end: `[cutoff, cutoff + 30 days)`.
- Target: `1` for at least one valid purchase in the outcome window; `0` for none when the entire window is observed.
- Missing outcome coverage must not be interpreted as a negative label.
- CustomerID is an identifier, not a numeric predictor.
- Starting valid-purchase definition: known customer ID, non-cancellation invoice, positive quantity, and positive unit price. Further exclusions require evidence from the data audit.
- Purchase predictions support planning; they do not estimate the incremental effect of a campaign.
- No purchase within 30 days does not establish permanent churn.
- Keep the MVP local and implement the core analysis through guided learner exercises.

Historical cutoffs, cleaning exclusions, algorithms, and model settings remain to be verified or chosen in their relevant stages.
