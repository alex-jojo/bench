# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
Evaluate each section's applicability using provided facts and policy. Select sections that match the employee's profile (cross-city move, support requested) and policy requirements.

## Retrieved Lessons
- **Section a (Appointment)** is required for onboarding a new hire, as the employee is moving and needs a welcome letter.
- **Section e (Relocation support)** is required because the employee has requested relocation support (support_requested = true) and is moving from another city (cross_city_move = true).

## Execution Checklist
- **Check** if the employee is moving (cross_city_move = true) and has requested support (support_requested = true) → **Add e (Relocation support)**.
- **Check** if the onboarding letter requires an appointment → **Add a (Appointment)**.
- **Check** if training or equipment is required based on facts → **Do not add c (Training schedule) or d (Equipment handover)** as cohort_training and company_equipment are false.
- **Check** if remote access or anniversary benefits are needed → **Do not add f (Remote access) or y (Anniversary benefit)** as normally_remote is false and no anniversary is implied.

## Cautions
- Policy may differ from expectations; always verify section applicability based on facts, not just names.
- Ensure no extra or duplicate sections are added.