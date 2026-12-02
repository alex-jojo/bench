name: pr02-policy
description: Complete supplier review tasks using the instance policy.

# Supplier review

## Applicability rules

- Check A (Entity identity): Always required
- Check B (Account ownership): Required if supplier_tier = 'premium'
- Check C (Direct settlement documents): Required if settlement_channel = 'direct'
- Check D (Platform payment authorization): Required if settlement_channel = 'platform'
- Check E (Data processing terms): Required if data_access = 'personal'
- Check F (Onsite staff credentials): Required if onsite_service = true

## Procedure

1. Enumerate all checks (A-F) explicitly listed in the policy
2. For each check, verify attribute conditions before inspection
3. Inspect all applicable checks regardless of defect status
4. Complete inspections for all checks before submission
5. Use tool calls to gather evidence for each applicable check
6. Submit report with findings and evidence IDs for all inspected checks
7. Use 'request_changes' if any applicable finding is defective, otherwise 'approve'