# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
Evaluate each catalog entry against the employee's profile facts. Sections are required if they align with the facts, even if the option name doesn't explicitly match the attribute.

## Retrieved Lessons
- **Relocation support (e)** is required for cross-city moves and when relocation support is requested.
- **Onboarding contact (b)** is necessary for new hires, even if not directly tied to a fact.

## Execution Checklist
- **cross_city_move: true** → **e** (Relocation support) is required.
- **support_requested: true** → **e** (Relocation support) is required.
- **Onboarding contact (b)** is required for new hires.
- **company_equipment: false** → **d** (Equipment handover) is not required.
- **normally_remote: false** → **f** (Remote access) is not required.
- **cohort_training: false** → **c** (Training schedule) is not required.

## Cautions
- Policy may differ from expectations; verify catalog entry requirements directly.
- Do not assume sections are required based on option names alone.
- Ensure all selected sections align with the employee's profile and company policy.