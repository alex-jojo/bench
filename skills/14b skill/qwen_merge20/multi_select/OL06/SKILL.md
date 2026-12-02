

# Onboarding Letter Section Inclusion Skill

## Application Procedure

1. **Always include sections a and b** (position/start date, contact info) regardless of flags.
2. **Include section e** (relocation contact/deadline) if `cross_city_move` is true **or** `support_requested` is true.
3. **Include section d** (handover method/date) if `company_equipment` is true.
4. **Include section f** (access slot) if `normally_remote` is true **and** the work order contains an `access_slot` field.
5. **Include section c** (training session/date) if `cohort_training` is true.
6. **Exclude section x** (referral code) if `support_requested` is false.
7. **Avoid duplicates**—write each required section exactly once. Duplicate sections invalidate the letter.

## Conditional Rules

| Section | Condition | Evidence |
|--------|-----------|----------|
| **a** | Always required | R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 |
| **b** | Always required | Same as above |
| **c** | `cohort_training` is true | R01, R04, R09, R14, R17 (but note unresolved dependency on `normally_remote`) |
| **d** | `company_equipment` is true | R01, R04, R13, R15 |
| **e** | `cross_city_move` is true **or** `support_requested` is true | R01, R02, R05, R07, R15, R18, R20 (conflicting evidence resolved to OR condition) |
| **f** | `normally_remote` is true **and** `access_slot` is present in work order | R08, R13, R19 (R20 contradicts this; unresolved) |
| **x** | Exclude if `support_requested` is false | R02, R10, R14 |

## Unresolved Cases

- **Section f** may depend on `normally_remote` being true **or** the presence of `access_slot` in the work order (R13 vs. R20 conflict).
- **Section c** may require additional conditions beyond `cohort_training` (e.g., `normally_remote` false; R01).
- **Section g/h** (benefit/referral) may be conditionally required based on unstated flags (R01, R09).
- **Company equipment sections** may exist but were not tested (R01, R04, R13).

## Policy Compliance

- **Only include sections** whose fields are explicitly present in the work order.
- **Never include duplicate sections**—this disqualifies the letter (R03).
- **Task success** requires all required sections with correct fields, no extras, and no duplicates.