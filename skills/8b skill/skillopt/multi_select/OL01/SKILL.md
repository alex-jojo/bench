

## Required Section Rules
- **Always add** `a` (Appointment), `b` (Onboarding contact), `x` (Referral award), and `y` (Anniversary benefit)
- **Add** `c` (Training schedule) if `cohort_training` is true and `normally_remote` is true
- **Add** `d` (Equipment handover) if `support_requested` is true
- **Add** `e` (Relocation support) if `support_requested` is true
- **Add** `f` (Remote access) if `normally_remote` is false

## Fact-Section Mapping
- `cohort_training == true` and `normally_remote == true` → require `c`
- `support_requested == true` → require `d` and `e`
- `normally_remote == false` → require `f`
- All other sections are prohibited

## Validation Constraints
- `a`, `b`, `x`, and `y` must be present in all valid submissions
- `c` is required exactly once when `cohort_training` and `normally_remote` are true
- `d` and `e` are required exactly once when `support_requested` is true
- `f` is required exactly once when `normally_remote` is false

## Exclusion Rules
- `c` is never required unless `cohort_training` and `normally_remote` are both true
- `d` and `e` are never required unless `support_requested` is true
- `f` is never required unless `normally_remote` is false
- No section may be added if it does not match the above inclusion criteria
