# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's applicability using the five defined facts and policy guidelines. Check for dependencies on facts and ensure no duplicates.

## Retrieved Lessons
- **Relocation support (e)** is required when cross_city_move is true and support_requested is true.
- **Onboarding contact (b)** is necessary for onboarding regardless of remote status.
- **Appointment (a)** is required for the welcome letter process.

## Execution Checklist
- **a (Appointment)**: Required for the welcome letter preparation as the employee is new.
- **b (Onboarding contact)**: Necessary for onboarding a new employee, regardless of location.
- **e (Relocation support)**: Required due to cross_city_move being true and support_requested being true.

## Cautions
- Policy may override literal names; verify each section's applicability independently.
- Ensure no duplicates or unneeded sections are added.
Current observations and environment feedback always override this skill.