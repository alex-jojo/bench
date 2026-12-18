---
name: pr08-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A (Entity identity)
Always required. No attribute dependencies.

### Check B (Account ownership)
Applicable when `data_access` is 'none' or `settlement_region` is 'domestic' (confirmed by PR08/R04, PR08/R06, PR08/R09).

### Check C (Direct settlement documents)
Applicable when `settlement_channel` is 'direct' (confirmed by PR08/R01, PR08/R03, PR08/R11, PR08/R19, PR08/R20).

### Check D (Platform payment authorization)
Applicable when `settlement_channel` is 'platform' (confirmed by PR08/R02, PR08/R04, PR08/R10, PR08/R13, PR08/R14, PR08/R17).

### Check E (Data processing terms)
Applicable when `data_access` is 'personal' or 'anonymous' (confirmed by PR08/R01, PR08/R05, PR08/R06, PR08/R12, PR08/R13, PR08/R18, PR08/R19). No dependency on `supplier_tier`.

### Check F (Onsite staff credentials)
Applicable when `onsite_service` is 'true' (confirmed by PR08/R01, PR08/R05, PR08/R10, PR08/R13, PR08/R16, PR08/R19).

## Procedure

1. Inspect all applicable checks based on the derived conditions.
2. Submit findings and evidence IDs for each applicable check.
3. Use `submit_report` with `approve` if all findings are valid, or `request_changes` if any defects are found.

## Key observations
- **Conflict resolution**: Check E's applicability was initially linked to `supplier_tier` in Cluster 100, but historical evidence (PR08/R06, PR08/R12) shows it depends solely on `data_access` being 'personal' or 'anonymous'.
- **Always required checks**: Checks A and B are always required, regardless of attribute values.
- **Mutually exclusive conditions**: Checks C and D are mutually exclusive (only one applies per application based on `settlement_channel`).
- **Unresolved dependencies**: Check B's applicability when `data_access` is 'none' and `settlement_region` is 'domestic' requires further validation.

