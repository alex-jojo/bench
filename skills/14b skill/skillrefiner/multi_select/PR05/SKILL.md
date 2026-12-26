---
name: pr05-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

### Check Conditions
- **Check A (Entity identity):** Unresolved. No consistent attribute dependency across observations (e.g., PR05/R02, R10, R11 show applicability without clear attribute linkage).
- **Check B (Account ownership):** Unresolved. Conflicting evidence: applicable when data_access=anonymous (PR05/R18) or supplier_tier=premium (PR05/R02), but no consistent attribute rule.
- **Check C (Direct settlement documents):** Required when `settlement_channel` is `direct` (PR05/R02, R03, R04, R07, R08, R12, R14, R19, R20). Inapplicable for `platform` (PR05/R12, R18).
- **Check D (Platform payment authorization):** Required when `settlement_channel` is `platform` (PR05/R06, R11, R12, R16, R18, R19). Excluded for `direct` (PR05/R03, R14).
- **Check E (Data processing terms):** Required when `data_access` is `personal` (PR05/R03, R06, R09, R11, R14, R19). Inapplicable for `anonymous` or `none` (PR05/R18, R16).
- **Check F (Onsite staff credentials):** Required when `onsite_service` is `true` (PR05/R05, R10, R11, R14, R16, R19). Excluded for `false` (PR05/R03, R18).

### Decision Logic
1. Inspect all checks with applicable conditions (C, D, E, F) based on the five public attributes.
2. If any applicable check has a defective finding (e.g., invalid document, mismatched credentials), submit `request_changes`.
3. If all applicable checks are valid, submit `approve`.

### Key Observations
- **PR05/R12:** Confirmed Check C is inapplicable for `platform`, Check D is required for `platform`, and Check E is required for `personal`.
- **PR05/R18:** Check B is applicable for `anonymous` data access, but no attribute rule resolves this.
- **PR05/R03:** Check D is excluded for `direct` settlement_channel, Check F is excluded for `false` onsite_service.

### Conflict Resolution
- Overlapping conditions (e.g., `data_access=personal` and `onsite_service=true`) do not conflict; checks are independent.
- Unresolved checks (A, B) are not excluded but remain untested unless new evidence emerges.
