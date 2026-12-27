

```markdown
# Onboarding Work Order Section Selection Skill

## Application Procedure
1. **Check all five facts** from the work order: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. **Apply sections based on the following rules**:
   - **a (Appointment)**: Required if the employee is new and needs a welcome letter (implied by the onboarding process).
   - **c (Training schedule)**: Required if `cohort_training` is true.
   - **d (Equipment handover)**: Required if `company_equipment` is true.
   - **e (Relocation support)**: Required if `support_requested` is true. If `support_requested` is false, it may still apply if `cross_city_move` is true (unresolved).
   - **f (Remote access)**: Required if `normally_remote` is true.
   - **b (Onboarding contact)**: Required for new hires (untested but implied by onboarding needs).
   - **x (Referral award)** and **y (Anniversary benefit)**: Untested and not required by the facts.
3. **Submit** when all required sections are added exactly once, in any order.

## Conditional Rules
- **a (Appointment)**: Required for onboarding (implied by the need for a welcome letter).
- **c (Training schedule)**: Required when `cohort_training` is true.
- **d (Equipment handover)**: Required when `company_equipment` is true.
- **e (Relocation support)**: Required when `support_requested` is true. If `support_requested` is false, it may still apply if `cross_city_move` is true (unresolved).
- **f (Remote access)**: Required when `normally_remote` is true.
- **b (Onboarding contact)**: Required for new hires (untested but implied by onboarding needs).
- **x (Referral award)** and **y (Anniversary benefit)**: Not required by the facts (untested).

## Unresolved Cases
- **e (Relocation support)**: May apply even if `support_requested` is false if `cross_city_move` is true (policy ambiguity).
- **x (Referral award)** and **y (Anniversary benefit)**: Not supported by the facts and are untested.
- **b (Onboarding contact)**: Required for onboarding but not strictly tied to any fact (untested).
- **f (Remote access)**: Required if `normally_remote` is true, but may be excluded if the employee works on-site (untested).

## Notes
- **Avoid** including sections not required by the facts (e.g., `d` if `company_equipment` is false, `e` if `support_requested` is false and `cross_city_move` is false).
- **Do not** include untested sections (e.g., `x`, `y`) unless explicitly supported by the facts.
- **Submit** only when all required sections are added exactly once, in any order.
```