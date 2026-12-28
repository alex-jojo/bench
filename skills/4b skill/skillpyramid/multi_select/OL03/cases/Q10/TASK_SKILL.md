# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
1. Check cohort_training status for Training schedule (c).
2. Verify cross_city_move and support_requested for Relocation support (e).
3. Confirm Onboarding contact (b) as standard requirement.

## Retrieved Lessons
- **Onboarding contact (b)** is required for new hires.
- **Training schedule (c)** is required if cohort_training is true.
- **Relocation support (e)** is required if support_requested is true, even if cross_city_move is true.
- **Equipment handover (d)** is not required if company_equipment is false.
- **Remote access (f)** is not required if normally_remote is false.

## Execution Checklist
- **cohort_training** is true → add **c** (Training schedule)
- **cross_city_move** is true and **support_requested** is true → add **e** (Relocation support)
- **Onboarding contact (b)** is always required → add **b** (Onboarding contact)
- **company_equipment** is false → do not add **d** (Equipment handover)
- **normally_remote** is false → do not add **f** (Remote access)

## Cautions
- Policy requires independent verification of section applicability; avoid assuming requirements based on section names alone.
- Ensure all sections are directly supported by the facts provided.
- Do not include sections that are not explicitly required by the policy or facts.