

## Check Applicability Rules

Each check applies based on these attribute conditions:

- **A (Entity identity)**: Always required (applies to all applications)
- **B (Account ownership)**: Always required (applies to all applications)
- **C (Direct settlement documents)**: Required when `settlement_channel` is `direct`
- **D (Platform payment authorization)**: Required when `settlement_channel` is `platform`
- **E (Data processing terms)**: Required when `data_access` is `personal` or `anonymous`
- **F (Onsite staff credentials)**: Required when `onsite_service` is `true`

## Execution Protocol

1. Evaluate all checks using the defined applicability rules
2. Execute `inspect` for every applicable check
3. Collect findings and evidence IDs for all inspected checks
4. Include all applicable checks in the report, even if findings are defective
5. Use `request_changes` only if any applicable finding is defective

## Decision Logic
- Decision is `approve` only if all applicable checks have `consistent` findings
- Decision is `request_changes` if any applicable check has a defective finding
- Complete all checks even after finding defects

## Inspection Protocol
1. Inspect all applicable checks before submission
2. Collect findings and evidence IDs for each check during inspections
3. Use inspection findings to determine approval status (approve if all consistent, request_changes if any defect)
4. Reserve final call for report submission to avoid budget exhaustion
