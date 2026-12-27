

```markdown
# Onboarding Work Order Section Selection Skill

## Application Procedure
1. **Initialize** an empty draft.
2. **Check each fact** and apply the following rules:
   - **If `support_requested` is true**, add **e (Relocation support)**.
   - **If `company_equipment` is true**, add **d (Equipment handover)**.
   - **If `cohort_training` is true**, add **c (Training schedule)**.
   - **If `normally_remote` is true**, add **f (Remote access)**.
   - **If `cross_city_move` is true**, add **b (Onboarding contact)**.
   - **If the employee has a specific start date (e.g., "2027-06-28")**, add **a (Appointment)**.
3. **Submit** the draft when it contains each required section exactly once.

---

## Conditional Rules

### Required by Facts
- **e (Relocation support)**: Required if `support_requested` is true.
- **d (Equipment handover)**: Required if `company_equipment` is true.
- **c (Training schedule)**: Required if `cohort_training` is true.
- **f (Remote access)**: Required if `normally_remote` is true.
- **b (Onboarding contact)**: Required if `cross_city_move` is true.
- **a (Appointment)**: Required if the employee has a specific start date (e.g., "2027-06-28").

### Excluded by Facts
- **e (Relocation support)**: Excluded if `support_requested` is false.
- **d (Equipment handover)**: Excluded if `company_equipment` is false.
- **c (Training schedule)**: Excluded if `cohort_training` is false.
- **f (Remote access)**: Excluded if `normally_remote` is false.
- **b (Onboarding contact)**: Excluded if `cross_city_move` is false.
- **a (Appointment)**: Excluded if no specific start date is provided.

---

## Unresolved Cases

1. **"Equipment handover" (d)**: Required when `company_equipment` is true, but some sources include it even when `company_equipment` is false, suggesting policy ambiguity.
2. **"Referral award" (x)** and **"Anniversary benefit" (y)**: Untested possibilities not tied to the facts. They may apply under unmentioned policies but are excluded unless explicitly supported.
3. **"Onboarding contact" (b)**: Required when `cross_city_move` is true, but some sources include it even when `cross_city_move` is false, indicating potential policy flexibility.
4. **"Appointment" (a)**: Required when a specific start date is provided, but some sources include it without explicit evidence, suggesting reliance on unverified assumptions.

---

## Policy Notes
- Sections apply based on the facts, not just names. For example, **e (Relocation support)** is required if `support_requested` is true, even if the employee is not moving.
- **"Training schedule" (c)** may apply even if `cohort_training` is false if other training needs exist, but this is unverified.
- **"Remote access" (f)** is required if `normally_remote` is true, but some sources exclude it even when the employee works remotely, indicating policy inconsistencies.

---

## Final Notes
- **Do not include** sections like **x (Referral award)** or **y (Anniversary benefit)** unless explicitly tied to the facts.
- **Avoid conflicts** by ensuring each section is added only if the conditions are met. For example, **e (Relocation support)** is required if `support_requested` is true, regardless of `cross_city_move`.
- **Submit** only when the draft contains each required section exactly once, in any order.
```