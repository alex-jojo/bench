---
name: pr10-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Required checks
- **C (Direct settlement documents)**: Required if `settlement_channel` = 'direct'. Confirmed by R06, R08, R09, R10, R14, R16 (reward 1 when settlement_channel=direct).
- **D (Platform payment authorization)**: Required if `settlement_channel` = 'platform'. Confirmed by R15, R17, R20 (reward 1 when settlement_channel=platform).
- **E (Data processing terms)**: Required if `data_access` = 'personal'. Confirmed by R02, R07, R09, R12, R13, R18 (reward 1 when data_access=personal; reward 0 for anonymous/none).
- **F (Onsite staff credentials)**: Required if `onsite_service` = 'true'. Confirmed by R03, R06, R07, R10, R11, R15, R18, R20 (reward 1 when onsite_service=true; reward 0 for false).

### Unresolved checks
- **A (Entity identity)**: No consistent attribute correlation. Applicable in R01 (name match), R02 (data_access=personal), R19 (settlement_region=overseas, settlement_channel=platform), but no definitive rule.
- **B (Account ownership)**: No consistent attribute correlation. Applicable in R01 (entity ID match), R02 (supplier_tier=premium), R04 (settlement_region=overseas), R12 (onsite_service=true), but no definitive rule.

## Procedure
1. Inspect checks C, D, E, F based on their attributes.
2. Exclude checks A and B unless new evidence links them to attributes.
3. Submit report with findings for applicable checks. Use `request_changes` if any defective findings are detected.
