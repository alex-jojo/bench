

```markdown
# Onboarding Section Selection Skill for OL12

## Application Procedure
1. **Initialize** an empty draft for section IDs.
2. **Check each fact** in the work order:
   - `cohort_training`: If true, add "Training schedule" (c).
   - `company_equipment`: If true, add "Equipment handover" (d).
   - `cross_city_move`: If true, add "Relocation support" (e) **only if** `support_requested` is true.
   - `support_requested`: If true, add "Relocation support" (e) **even if** `cross_city_move` is false.
   - `normally_remote`: If true, add "Remote access" (f).
3. **Add "Appointment" (a)** for onboarding tasks.
4. **Submit** when the draft contains each required section exactly once.

## Conditional Rules
- **"Appointment" (a)**: Always required for onboarding tasks.
- **"Relocation support" (e)**: 
  - **Required** if `support_requested` is true (regardless of `cross_city_move`).
  - **Required** if `cross_city_move` is true and `support_requested` is false (policy ambiguity).
- **"Training schedule" (c)**: Required if `cohort_training` is true.
- **"Equipment handover" (d)**: Required if `company_equipment` is true.
- **"Remote access" (f)**: Required if `normally_remote` is true.
- **"Referral award" (x)** and **"Anniversary benefit" (y)**: 
  - **Not required** by the facts. Include only if explicitly supported by policy (untested).

## Unresolved Cases
1. **"Relocation support" (e)**: 
   - Conflicting policies: Required if `support_requested` is true, but also required if `cross_city_move` is true even if `support_requested` is false.
   - No clear policy rule resolves this ambiguity.
2. **"Equipment handover" (d)**: 
   - Some sources suggest it is required if `company_equipment` is true, but others indicate it may not be needed if the employee already owns equipment.
3. **"Referral award" (x)** and **"Anniversary benefit" (y)**: 
   - No direct evidence links these to the facts. Their inclusion is untested and not explicitly required by the policy.

## Policy Notes
- **"Relocation support" (e)** is required if `support_requested` is true, regardless of `cross_city_move`.
- **"Equipment handover" (d)** is required if `company_equipment` is true, but its applicability may depend on untested policy nuances.
- **"Referral award" (x)** and **"Anniversary benefit" (y)** are not required by the facts and should be excluded unless explicitly supported by the policy.

## Final Checklist
- Add **a** (Appointment) for onboarding.
- Add **c** (Training schedule) if `cohort_training` is true.
- Add **d** (Equipment handover) if `company_equipment` is true.
- Add **e** (Relocation support) if `support_requested` is true or `cross_city_move` is true (policy ambiguity).
- Add **f** (Remote access) if `normally_remote` is true.
- Exclude **x** (Referral award) and **y** (Anniversary benefit) unless explicitly supported.
```