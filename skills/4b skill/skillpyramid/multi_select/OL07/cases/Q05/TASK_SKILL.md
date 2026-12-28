# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile and company rules.

## Possible Strategies
Evaluate each section's applicability using fact-based policy and catalog definitions.

## Retrieved Lessons
- **cohort_training is true** → **c (Training schedule)** is required.
- **normally_remote is true** → **f (Remote access)** is required.
- **company_equipment is false** → **d (Equipment handover)** is not required.
- **support_requested is false** → **e (Relocation support)** is not required.
- **cross_city_move is false** → **e (Relocation support)** is not required.
- **a (Appointment)** and **b (Onboarding contact)** are not explicitly required by the facts.

## Execution Checklist
- Check **cohort_training** → add **c (Training schedule)**.
- Check **normally_remote** → add **f (Remote access)**.
- Check **company_equipment** → do not add **d (Equipment handover)**.
- Check **support_requested** → do not add **e (Relocation support)**.
- Check **cross_city_move** → do not add **e (Relocation support)**.
- Avoid adding **a (Appointment)** and **b (Onboarding contact)** unless explicitly required by policy.

## Cautions
- Do not assume sections are required based on their names.
- Strictly follow policy and facts, not assumptions.
- Verify each section's dependency on the provided facts.