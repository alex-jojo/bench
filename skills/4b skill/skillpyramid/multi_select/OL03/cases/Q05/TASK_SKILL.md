# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
1. Check the `cohort_training` status to determine if "Training schedule" (c) is required.
2. Evaluate the `normally_remote` status to determine if "Remote access" (f) is required.
3. Assess the `company_equipment` and `support_requested` flags to determine if "Equipment handover" (d) or "Relocation support" (e) are required.
4. Determine the `cross_city_move` status to evaluate if "Relocation support" (e) is required.

## Retrieved Lessons
- **Training schedule (c)** is required when `cohort_training` is true.
- **Remote access (f)** is required when `normally_remote` is true.
- **Equipment handover (d)** is required when `company_equipment` is true.
- **Relocation support (e)** is required when `support_requested` is true, regardless of `cross_city_move`.

## Execution Checklist
- **cohort_training** is true → Add **c** (Training schedule).
- **normally_remote** is true → Add **f** (Remote access).
- **company_equipment** is false → Do not add **d** (Equipment handover).
- **support_requested** is false → Do not add **e** (Relocation support).
- **cross_city_move** is false → Do not add **e** (Relocation support).
- **Anniversary benefit (y)** and **Referral award (x)** are untested and not required by the facts.

## Cautions
- Policy overrides section names; always verify fact-based applicability rather than relying on section names.
- Ensure that all selected sections align with the employee's profile and company policy.
- Avoid including sections not explicitly required by the facts or policy.