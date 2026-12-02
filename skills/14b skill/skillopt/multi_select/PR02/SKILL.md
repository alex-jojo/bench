

## Check Applicability Rules

Each check applies based on these conditions:

- **A**: Always applicable (entity identity check)
- **B**: Always applicable (account ownership check)
- **C**: Applicable if `settlement_channel` is `direct`
- **D**: Applicable if `settlement_channel` is `platform`
- **E**: Applicable if `data_access` is `anonymous` or `personal`
- **F**: Applicable if `onsite_service` is `true`

## Execution Protocol

1. Inspect all checks that are always applicable (A, B)
2. For conditional checks (C, D, E, F), inspect based on the current application's attributes
3. Collect findings and evidence IDs for all applicable checks
4. Reserve final call for submission after inspecting all applicable checks

**Decision logic based on findings**
- Set decision to `request_changes` if **any** applicable check has a defective finding (e.g., `data_terms_missing`, `onsite_qualification_invalid`).
- Use `approve` only if all applicable checks have non-defective findings.

## Submission Protocol
- Always reserve the final tool call for submit_report
- Never submit before completing all required inspections
- Include all applicable checks in the report, even if defects are found
