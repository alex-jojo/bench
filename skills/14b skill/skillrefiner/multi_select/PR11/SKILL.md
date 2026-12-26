---
name: pr11-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check A: Entity identity
- **Condition**: Unresolved. No consistent attribute linkage observed across episodes (e.g., PR11/R15: supplier_tier=premium, PR11/R17: name match, PR11/R20: no clear trigger).
- **Action**: Inspect if no attribute dependency is confirmed.

### Check B: Account ownership
- **Condition**: Likely required when `settlement_channel=platform` (PR11/R04, R05, R10) or `settlement_region=overseas` (PR11/R15). Conflicting evidence prevents definitive rule (e.g., PR11/R06: standard tier with data_access=personal).
- **Action**: Inspect if `settlement_channel=platform` or `settlement_region=overseas`.

### Check C: Direct settlement documents
- **Condition**: Required if `settlement_channel=direct` (PR11/R02, R03, R07, R11, R19). Reward 0 in platform cases (PR11/R07, R08).
- **Action**: Inspect when `settlement_channel=direct`.

### Check D: Platform payment authorization
- **Condition**: Required if `settlement_channel=platform` (PR11/R04, R05, R10). No evidence for other channels (e.g., PR11/R08: reward 0 with direct).
- **Action**: Inspect when `settlement_channel=platform`.

### Check E: Data processing terms
- **Condition**: Required if `data_access=anonymous` or `data_access=personal` (PR11/R02, R03, R07, R15, R17). Reward 0 when `data_access=none` (PR11/R07, R19).
- **Action**: Inspect if `data_access != none`.

### Check F: Onsite staff credentials
- **Condition**: Required if `onsite_service=true` (PR11/R02, R03, R07, R13, R15, R17, R18, R20). Reward 0 when `onsite_service=false` (PR11/R16).
- **Action**: Inspect when `onsite_service=true`.

## Procedure
1. Use `inspect(application_id, check_id)` for each applicable check based on the above conditions.
2. Submit a report with findings and evidence IDs. Use `approve` if all applicable checks are non-defective; otherwise, `request_changes`.
3. Complete all applicable checks even if defects are found.
