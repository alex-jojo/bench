

## Check Applicability Rules
- Inspect check E if data_access is not 'none'
- Inspect check B if supplier_tier is 'premium'
- Inspect check F if onsite_service is true
- Inspect check D if settlement_channel is 'platform'
- Inspect check C if settlement_region is 'overseas'
- Inspect check A always

## Rule: Include All Inspected Checks
Every check inspected must appear in the report with its finding and evidence ID. Omitting any inspected check results in task failure.

## Exact Report Formatting
Include each applicable check exactly once in the report with its specific finding and evidence ID. Duplicate or missing entries invalidate the submission.

## Decision Based on Findings
Use 'request_changes' if any applicable check has a defective finding. Make the final decision after completing all required inspections.
