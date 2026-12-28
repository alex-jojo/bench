# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile and company policy.

## Possible Strategies
Evaluate each section's dependency on the five facts and apply company policy to determine required sections.

## Retrieved Lessons
- **Relocation support (e)** is required when cross_city_move is true, even if support_requested is false.
- **Equipment handover (d)** is required when company_equipment is true.
- **Appointment (a)** is required for onboarding a new employee with a start date.
- **Remote access (f)** is required when normally_remote is true.
- **Onboarding contact (b)** is required for onboarding a new employee regardless of location.

## Execution Checklist
- **a (Appointment)**: Required for onboarding a new employee with a start date.
- **b (Onboarding contact)**: Required for onboarding a new employee.
- **d (Equipment handover)**: Required because company_equipment is true.
- **e (Relocation support)**: Required because cross_city_move is true.
- **f (Remote access)**: Required because normally_remote is true.

## Cautions
- Policy may vary from surface-level expectations; verify each section's applicability independently.
- Untested sections (e.g., c, x, y) should be excluded unless explicitly required by policy.
Current observations and environment feedback always override this skill.