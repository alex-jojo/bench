

## Check Applicability Rules
Determine which checks to inspect based on the application's attributes:
- Check A: Always applicable
- Check B: Always applicable
- Check C: Applicable if settlement_channel is direct
- Check D: Applicable if settlement_channel is platform
- Check E: Applicable if data_access is not 'none'
- Check F: Applicable if onsite_service is true

## Decision Logic
Use `request_changes` in the report **only if** any applicable check (reward=1) has a defective finding. Approve otherwise, even if some checks are defective.

## Inspection Protocol
1. Inspect all checks determined applicable by the above rules
2. Record finding and evidence_id for each check
3. Continue inspecting even if a defective finding is discovered

## Budget Management
Reserve the final call for submitting the report to avoid tool_call_budget_exhausted termination. Never submit before completing all applicable checks.
