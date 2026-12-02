

## Check Applicability Rules
Each check applies based on these attributes and inspection rewards:
- **A**: Always applicable (name match)
- **B**: Requires account owner entity ID
- **C**: Only when `settlement_channel` is direct
- **D**: Only when `settlement_channel` is platform
- **E**: Only when `data_access` is not 'none'
- **F**: Only when `onsite_service` is true

Always verify applicability using inspection rewards:
- Only include checks in the report if their first inspection returned reward=1
- Exclude checks with reward=0 (inapplicable) from the report
- If a check's reward is unknown, inspect it before submission

## Core Review Process
1. Identify applicable checks based on application attributes (settlement_region, data_access, onsite_service, etc.)
2. Inspect all applicable checks before submission
3. Maintain records of findings and evidence IDs from each inspection

## Inspection Completeness Policy
Inspect all checks that could be applicable based on the application's attributes:
- Use the organization's policy to determine which checks to inspect
- Do not skip checks based on initial assumptions
- Complete all required inspections before submitting the report

## Decision Logic
Make approval decisions based on:
- All applicable checks (reward=1) being consistent
- Any defective finding in applicable checks requires `request_changes`
- Inapplicable checks (reward=0) do not affect the decision
