

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Check cross_city_move**: If true, add **a (Appointment)** and **d (Equipment handover)**.
2. **Check support_requested**: If true, add **e (Relocation support)**.
3. **Check cohort_training**: If true, add **c (Training schedule)**.
4. **Check company_equipment**: If true, add **d (Equipment handover)**.
5. **Check normally_remote**: If true, add **f (Remote access)**.
6. **Check if any of the above conditions apply**: If no sections are added, add **a (Appointment)** by default.
7. **Submit** when all required sections are added (no duplicates, no omissions).

## Conditional Rules
- **Mandatory for cross_city_move = true**:
  - **a (Appointment)**: Always required for onboarding.
  - **d (Equipment handover)**: Required regardless of `company_equipment` (policy override).
- **Mandatory for support_requested = true**:
  - **e (Relocation support)**: Required if `cross_city_move = true` and `support_requested = true`.
- **Mandatory for cohort_training = true**:
  - **c (Training schedule)**: Required even if `company_equipment = false`.
- **Mandatory for company_equipment = true**:
  - **d (Equipment handover)**: Required as per policy.
- **Mandatory for normally_remote = true**:
  - **f (Remote access)**: Required if `company_equipment = true` (policy dependency).

## Unresolved Cases
- **Section e (Relocation support)**:
  - Required **only if** `cross_city_move = true` and `support_requested = true`. 
  - Excluded in cases where `support_requested = false` or `company_equipment = true` (policy ambiguity).
- **Section x (Referral award)** and **y (Anniversary benefit)**:
  - **Not required** unless explicitly tied to unobserved policies (e.g., anniversary dates, referral programs).
  - Included in some trajectories without evidence, but task success confirms they are **optional** in most cases.
- **Section d (Equipment handover)**:
  - Required **always** if `cross_city_move = true` (policy override), even if `company_equipment = false`.

## Precedence Rules
1. **cross_city_move = true** takes priority over `company_equipment` for **d**.
2. **support_requested = true** overrides `cross_city_move = false` for **e**.
3. **cohort_training = true** mandates **c** regardless of `company_equipment`.
4. **normally_remote = true** requires **f** only if `company_equipment = true`.

## Notes
- **Sections x and y** are **not required** unless explicitly tied to unobserved policies.
- **Section d** is **always required** for cross-city moves, regardless of `company_equipment`.
- **Section e** is **only required** when both `cross_city_move = true` and `support_requested = true`.
- **Section a** is **mandatory** in all cases as a default onboarding requirement.
```