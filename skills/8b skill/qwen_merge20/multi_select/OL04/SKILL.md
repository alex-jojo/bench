

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Initialize an empty draft.
2. Add **a (Appointment)** first (always required).
3. Check each fact sequentially:
   - If `support_requested = true`, add **e (Relocation support)**.
   - If `company_equipment = true`, add **d (Equipment handover)**.
   - If `cohort_training = true`, add **c (Training schedule)**.
   - If `normally_remote = true`, add **f (Remote access)**.
4. Submit when all required sections are added.

## Conditional Rules
- **Always add a (Appointment)** for onboarding workflows.
- **Add e (Relocation support)** if `support_requested = true` (confirmed by reward for adding e in R01, R05).
- **Add d (Equipment handover)** only if `company_equipment = true` (R02, R04; excluded when false in R01).
- **Add c (Training schedule)** if `cohort_training = true` (R02, R05), but may apply regardless of `cohort_training` status (R01).
- **Add f (Remote access)** if `normally_remote = true` (R02, R16), though policy linkage is unresolved (R04).
- **Exclude x (Referral award)** and **y (Anniversary benefit)** as untested possibilities (R01, R05).

## Unresolved Cases
- **d (Equipment handover)**: May be required even if `company_equipment = false` (R06), but evidence rules this out (R01).
- **c (Training schedule)**: Required regardless of `cohort_training` (R01) or only when `cohort_training = true` (R02, R05).
- **f (Remote access)**: Required if `normally_remote = true` (R02, R16), but policy ambiguity remains (R04).
- **x (Referral award)** and **y (Anniversary benefit)**: No policy linkage to given facts (R01, R05).

## Notes
- **Do not add** sections not explicitly tied to facts (e.g., x, y).
- **Avoid** adding d if `company_equipment = false` (confirmed in R01).
- **Prioritize** a, e, and c in cases of conflicting evidence (R01, R05).
```