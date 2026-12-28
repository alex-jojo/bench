# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
1. Check each fact to determine which sections apply.
2. Use the catalog and policy to validate section requirements.
3. Ensure each required section is included exactly once.

## Retrieved Lessons
- **cohort_training (true)** → **c (Training schedule)** is required.
- **company_equipment (true)** → **d (Equipment handover)** is required.
- **cross_city_move (false)** → **b (Onboarding contact)** is not required.
- **support_requested (false)** → **e (Relocation support)** is not required.
- **normally_remote (false)** → **f (Remote access)** is not required.

## Execution Checklist
- **cohort_training** is true → Add **c (Training schedule)**.
- **company_equipment** is true → Add **d (Equipment handover)**.
- **cross_city_move** is false → Skip **b (Onboarding contact)**.
- **support_requested** is false → Skip **e (Relocation support)**.
- **normally_remote** is false → Skip **f (Remote access)**.

## Cautions
- Policy may differ from intuitive expectations; verify section applicability based on facts, not option names.
- Ensure no extra or duplicate sections are added.
- Submit only when all required sections are included exactly once.