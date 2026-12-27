

```markdown
# Onboarding Work Order Section Selection Skill

## Application Procedure
1. **Initialize** an empty draft for section IDs.
2. **Evaluate** each of the five facts from the work order.
3. **Add sections** based on the following rules:
   - **a (Appointment)**: Always required for onboarding.
   - **b (Onboarding contact)**: Always required for new hires.
   - **c (Training schedule)**: Required if `cohort_training` is true.
   - **d (Equipment handover)**: Required if `company_equipment` is true.
   - **e (Relocation support)**: Required if `support_requested` is true.
   - **f (Remote access)**: Required if `normally_remote` is true.
   - **x (Referral award)** and **y (Anniversary benefit)**: Only add if explicitly supported by facts (e.g., `support_requested` or `cross_city_move`).

## Conditional Rules
- **If** `support_requested` is true → **Add e**.
- **If** `cohort_training` is true → **Add c**.
- **If** `company_equipment` is true → **Add d**.
- **If** `normally_remote` is true → **Add f**.
- **If** `cross_city_move` is true and `support_requested` is false → **Do not add e**.
- **If** `cross_city_move` is true and `company_equipment` is true → **Add d**.
- **If** `normally_remote` is false → **Do not add f**.

## Unresolved Cases
- **Referral award (x)** and **Anniversary benefit (y)**: Not required unless explicitly tied to facts (e.g., `support_requested` or `cross_city_move`). Include only if supported by evidence.
- **Training schedule (c)**: Required if `cohort_training` is true, but may be untested if `cohort_training` is false.
- **Equipment handover (d)**: Required if `company_equipment` is true, but may be untested if `company_equipment` is false.
- **Remote access (f)**: Required if `normally_remote` is true, but may be untested if `normally_remote` is false.

## Conflict Resolution
- **e (Relocation support)**: Required when `support_requested` is true. If `support_requested` is false, even if `cross_city_move` is true, **e is not required**.
- **c (Training schedule)**: Required if `cohort_training` is true. If `cohort_training` is false, **c is not required**.
- **d (Equipment handover)**: Required if `company_equipment` is true. If `company_equipment` is false, **d is not required**.
- **f (Remote access)**: Required if `normally_remote` is true. If `normally_remote` is false, **f is not required**.

## Final Check
- Submit only when the draft contains **each required section exactly once**.
- Do not include **untested sections** (e.g., x, y) unless explicitly supported by facts.
- If a section is added but not required, **the task fails**.
```