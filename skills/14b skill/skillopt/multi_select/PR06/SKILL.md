

## Check Applicability Rules
- **Check A**: Always applicable (entity identity verification)
- **Check B**: Applicable if account owner entity ID matches applicant's
- **Check C**: Applicable if settlement_channel is direct
- **Check D**: Applicable if settlement_channel is platform
- **Check E**: Applicable if data_access is personal or anonymous
- **Check F**: Applicable if onsite_service is true

## Decision Logic
- Use `request_changes` if **any** applicable check has a defective finding
- Use `approve` only if **all** applicable checks have non-defective findings

## Core Review Protocol
1. Always inspect checks A (Entity identity) and B (Account ownership) first unless attributes indicate inapplicability
2. Collect evidence IDs from each inspection and include them in the report
3. Submit report only after inspecting all applicable checks exactly once
4. Use `request_changes` decision if any check finding is defective (e.g., account_owner_mismatch)

## Inspection Protocol
1. Determine applicable checks using the above rules
2. Inspect all applicable checks using the `inspect` tool
3. Collect findings and evidence IDs for each applicable check
