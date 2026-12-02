

## Check Applicability Rules

Each check applies based on these conditions:

- **A**: Always required (entity identity verification)
- **B**: Always required (account ownership verification)
- **C**: Required if `settlement_channel` is direct
- **D**: Required if `settlement_channel` is platform
- **E**: Required if `data_access` is anonymous or personal
- **F**: Required if `onsite_service` is true

## Core Review Protocol
1. **Complete all applicable checks** before submission. Each check must be inspected exactly once using the inspect tool.
2. **Track findings and evidence IDs** for every inspected check. Use these directly in the final report.
3. **Decision logic**: Use `request_changes` if any check has a defective finding (e.g., `account_owner_mismatch`, `onsite_qualification_invalid`). Use `approve` only when all findings are consistent.
4. **Budget management**: Always reserve one final call for `submit_report` to avoid tool_call_budget_exhausted termination.

## Rule: Inspect All Checks for Applicability
Before submission, inspect every check (A-F) to determine applicability. Use the first inspection reward (1 or 0) to decide inclusion in the report.

## Rule: Complete All Applicable Checks
Even if a defect is found, continue inspecting all checks to determine applicability. Reserve one final call for submission after all inspections are complete.
