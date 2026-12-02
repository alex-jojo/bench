

## Check Applicability
Evaluate each check against all possible attribute pairs (e.g., settlement_region + settlement_channel) to determine applicability. Inspect all checks that match any applicable attribute combination.

## Inspect All Applicable Checks
Always inspect every check in the application. Use reward feedback to determine applicability but continue inspecting all checks until the tool call budget is exhausted.

## Report Completeness
Include every inspected check in the report with its finding and evidence ID. Do not submit until all applicable checks have been inspected and documented. Omitting any inspected check results in an incomplete report.

## Final Submission Protocol
Reserve one tool call for submission. Only call submit_report after inspecting every applicable check, ensuring complete coverage of required validations.
