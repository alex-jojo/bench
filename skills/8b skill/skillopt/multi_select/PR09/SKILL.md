

## Rule: Inspect all applicable checks based on five attributes
Evaluate all checks that are applicable according to settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Complete inspections for all applicable checks before submission.

## Rule: Include only reward 1 checks in the report
Include a check in the report if and only if its first valid inspection yields reward 1. Exclude checks with reward 0 or no label.

## Rule: Decision based on complete findings
Use request_changes if any applicable check has a defective finding. Approve only if all applicable checks are non-defective.

## Submission Management
Always reserve at least one tool call for submit_report to ensure successful submission without budget exhaustion.
