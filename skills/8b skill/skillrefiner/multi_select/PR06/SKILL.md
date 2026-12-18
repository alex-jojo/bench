---
name: pr06-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

- **Check A (Entity identity)**: Always required (no attribute dependency). Confirmed in PR06/R02, PR06/R03, PR06/R05, PR06/R10, PR06/R12, PR06/R16, PR06/R20.
- **Check B (Account ownership)**: Required if `supplier_tier` is 'premium' or `data_access` is 'anonymous'. Confirmed in PR06/R01, PR06/R06, PR06/R09, PR06/R11, PR06/R16, PR06/R20.
- **Check C (Direct settlement documents)**: Required if `settlement_channel` is 'direct'. Confirmed in PR06/R02, PR06/R04, PR06/R05, PR06/R10, PR06/R11, PR06/R13, PR06/R17, PR06/R18, PR06/R20.
- **Check D (Platform payment authorization)**: Required if `settlement_channel` is 'platform'. Confirmed in PR06/R02, PR06/R03, PR06/R04, PR06/R11, PR06/R12, PR06/R15, PR06/R16, PR06/R20.
- **Check E (Data processing terms)**: Required if `data_access` is 'personal'. Confirmed in PR06/R04, PR06/R06, PR06/R09, PR06/R11, PR06/R13, PR06/R19, PR06/R20.
- **Check F (Onsite staff credentials)**: Required if `onsite_service` is 'true'. Confirmed in PR06/R02, PR06/R05, PR06/R10, PR06/R11, PR06/R16, PR06/R20.

## Procedure
1. Inspect all applicable checks using `inspect(application_id, check_id)`.
2. Collect findings and evidence IDs for each applicable check.
3. Submit a report with findings, evidence IDs, and a decision (`approve` or `request_changes`).
4. If any applicable check is defective, use `request_changes`; otherwise, approve.

### Key observations
- Check A is always required (confirmed in PR06/R10, PR06/R16).
- Check B depends on `supplier_tier:premium` or `data_access:anonymous` (confirmed in PR06/R01, PR06/R06).
- Check C and D are mutually exclusive and depend solely on `settlement_channel` (confirmed in PR06/R02, PR06/R11).
- Check E depends on `data_access:personal` (confirmed in PR06/R04, PR06/R11).
- Check F depends on `onsite_service:true` (confirmed in PR06/R10, PR06/R16).

### Conflict resolution
- No conflicting conditions found; all rules are mutually exclusive or independent.
