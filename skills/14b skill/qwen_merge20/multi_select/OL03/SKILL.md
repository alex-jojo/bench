

# Onboarding Section Selection Skill

## Application Procedure
1. **Always add "a" (Appointment)** as it is universally required for onboarding tasks.
2. **Add "e" (Relocation support)** if either:
   - `cross_city_move = true` **or**
   - `support_requested = true` (policy allows either condition to trigger this section).
3. **Add "d" (Equipment handover)** if `company_equipment = true`. Do not add if `company_equipment = false`.
4. **Add "f" (Remote access)** if `normally_remote = true`. Do not add if `normally_remote = false`.
5. **Add "c" (Training schedule)** if `cohort_training = true`. This is conditionally required but untested in some cases.
6. **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** unless explicitly mandated by policy (no evidence supports their inclusion in this instance).
7. **Add "b" (Onboarding contact)** if required by policy (some trajectories suggest it is always required, but this remains unconfirmed).

## Conditional Rules
- **"a" (Appointment)** is always added, regardless of other conditions.
- **"e" (Relocation support)** is required if:
  - `cross_city_move = true` (even if `support_requested = false`), **or**
  - `support_requested = true` (even if `cross_city_move = false`).
- **"d" (Equipment handover)** is required **only if** `company_equipment = true`. Do not add if `company_equipment = false`.
- **"f" (Remote access)** is required **only if** `normally_remote = true`. Do not add if `normally_remote = false`.
- **"c" (Training schedule)** is required if `cohort_training = true`. This is conditionally required but not universally tested.
- **"x" (Referral award)** and **"y" (Anniversary benefit)** are **not required** in this instance, as no facts directly link them to the request.

## Unresolved Cases
- **Section "x" (Referral award)** and **"y" (Anniversary benefit)**: Their inclusion in some trajectories (e.g., R04, R13) suggests they may be required under unstated policy conditions, but no facts in this instance justify their addition.
- **Section "c" (Training schedule)**: While `cohort_training = true` in some cases, it was not always added (e.g., R11, R12), indicating policy ambiguity.
- **Section "d" (Equipment handover)**: Conflicting evidence exists (e.g., R05, R08) about whether it is required when `company_equipment = false`.

## Policy Notes
- Section names do **not** directly map to fact attributes (e.g., "Relocation support" is not section "e" in all cases).
- Do not assume a section is required based solely on its name (e.g., "Relocation support" is not automatically required when `cross_city_move = true` unless explicitly stated in policy).
- A single example cannot establish universal rules (e.g., "y" may be required in other contexts but not here).

## Example Trajectory
- If `cross_city_move = true`, `support_requested = true`, `company_equipment = true`, `normally_remote = true`, and `cohort_training = true`, the draft should include: `["a", "e", "d", "f", "c"]`. Exclude "x" and "y" unless policy mandates them.