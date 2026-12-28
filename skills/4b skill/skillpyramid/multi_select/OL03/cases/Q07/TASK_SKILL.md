# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile facts and policy guidelines.

## Possible Strategies
Evaluate each fact to determine which catalog sections apply, considering policy constraints and fact dependencies.

## Retrieved Lessons
- **Relocation support (e)** is required for cross-city moves, even if support is not requested.
- **Onboarding contact (b)** is required for new hires.
- **Appointment (a)** is required for scheduling onboarding processes.

## Execution Checklist
- **cross_city_move** is true → **e** (Relocation support) is required.
- **Onboarding contact (b)** is required for new hires.
- **Appointment (a)** is required for scheduling.
- **company_equipment** is false → **d** is not required.
- **cohort_training** is false → **c** is not required.
- **normally_remote** is false → **f** is not required.
- **support_requested** is false → **e** is still required due to cross-city move.
- **x** and **y** are not relevant to the current scenario.

## Cautions
- Policy overrides names; verify fact dependencies before selection.
- Ensure that sections are only added if they align with the facts and policy.
- Avoid including sections that are not directly supported by the facts.