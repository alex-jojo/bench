# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on the provided facts and apply according to company policy.

## Retrieved Lessons
- **cohort_training (true)** → **c (Training schedule)** is required.
- **company_equipment (true)** → **d (Equipment handover)** is required.
- **cross_city_move (true)** → **a (Appointment)** is required for coordination.
- **support_requested (true)** → **e (Relocation support)** is required.
- **normally_remote (true)** → **b (Onboarding contact)** is required for new hires.

## Execution Checklist
- **cohort_training** is true → add **c**.
- **company_equipment** is true → add **d**.
- **cross_city_move** is true → add **a**.
- **support_requested** is true → add **e**.
- **normally_remote** is true → add **b**.

## Cautions
- Policy may differ from intuitive expectations; verify each section's applicability independently.
- Do not assume sections are required based on names alone; rely on explicit policy rules.
- Ensure no extra or duplicate sections are added.