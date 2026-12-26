---
name: pr02-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Required checks by attribute
- **Check C (Direct settlement documents)**: Required if `settlement_channel` is `direct` (supported by PR02/R08, R14, R16; contradicted by PR02/R03 when `settlement_region=domestic`).
- **Check D (Platform payment authorization)**: Required if `settlement_channel` is `platform` (supported by PR02/R04, R11, R13, R17).
- **Check E (Data processing terms)**: Required if `data_access` is `personal` (supported by PR02/R09, R13, R16; contradicted by PR02/R04 when `data_access=anonymous`).
- **Check F (Onsite staff credentials)**: Required if `onsite_service` is `true` (supported by PR02/R01, R06, R15; contradicted by PR02/R14 when `onsite_service=true` but reward=0).

### Unresolved checks
- **Check A (Entity identity)**: No consistent attribute linkage (rewarded in PR02/R01, R02, R05, R06, R12, R13, R16, R18 despite varying attributes).
- **Check B (Account ownership)**: No consistent attribute linkage (rewarded in PR02/R01, R03, R04, R08, R11, R19 despite varying attributes).

## Procedure

1. **Inspect checks based on attributes**: Apply Check C, D, E, F if their respective attributes match (see above). Skip A/B unless evidence contradicts.
2. **Handle conflicts**: For Check C, inspect further if `settlement_region=domestic` (PR02/R03). For Check F, verify additional attributes if `onsite_service=true` but reward=0 (PR02/R14).
3. **Submit report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., Check C in PR02/R03).