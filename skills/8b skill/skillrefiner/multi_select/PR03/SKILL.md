name: pr03-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

- **Check A**: Always applicable (entity identity required regardless of attributes)
- **Check B**: Always applicable (account ownership required regardless of attributes)
- **Check C**: Applicable if settlement_channel = 'direct'
- **Check D**: Applicable if settlement_channel = 'platform'
- **Check E**: Applicable if data_access = 'personal' or 'anonymous'
- **Check F**: Applicable if onsite_service = 'true'

## Procedure

1. Inspect checks A, B, E first (always required)
2. Verify conditional checks (C/D/F) against attribute triggers
3. Confirm all attribute combinations for conditional checks before submission
4. Submit report only after inspecting all applicable checks
5. Use evidence from inspect tool for findings and decision