

## Check Applicability Rules

Each check applies based on these attributes:
- **A (Entity identity)**: Applicable when `data_access` is **anonymous** or **personal**
- **B (Account ownership)**: Always applicable
- **C (Direct settlement documents)**: Only applicable when `settlement_channel` is **direct**
- **D (Platform payment authorization)**: Only applicable when `settlement_channel` is **platform**
- **E (Data processing terms)**: Always applicable when `data_access` is **anonymous** or **personal**
- **F (Onsite staff credentials)**: Only applicable when `onsite_service` is **true**

## Decision Logic
Use `request_changes` if **any** applicable check (reward=1) has a defective finding. Always complete inspections for all applicable checks before final submission.

## Inspection Prioritization
Inspect checks determined applicable by the application's attributes first. Use attribute mappings to avoid redundant inspections of inapplicable checks.

## Universal Check Prioritization
Always inspect checks A (Entity identity) and B (Account ownership) first as they are universally applicable to all supplier applications based on consistent entity verification requirements.
