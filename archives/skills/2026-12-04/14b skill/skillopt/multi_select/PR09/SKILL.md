

## Always Inspect All Checks
Inspect every check (A-F) for the current application to determine applicability. Do not skip checks based on initial findings or reward values.

## Comprehensive Report Inclusion
Include every check in the report that received reward=1 during inspection, even if other checks have defective findings. Omit only checks with reward=0. Include each inspected check's evidence_id and finding exactly once in the report.

## Decision Logic Clarification
Use `request_changes` if any applicable check (reward=1) has a defective finding. Always complete all inspections before making the final decision.

## Submission Protocol
Reserve the final tool call for `submit_report` to ensure all applicable checks are included in the report and avoid budget exhaustion.
