# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile and policy rules.

## Possible Strategies
Evaluate each section's requirements against the employee's profile and policy guidelines. Use the provided facts and policy to determine applicability.

## Retrieved Lessons
- **Onboarding contact (b)** is required for new hires.
- **Appointment (a)** is required for scheduling the welcome letter.
- **Relocation support (e)** is required if the employee is moving and has requested support.

## Execution Checklist
- **Check cross_city_move**: True → Relocation support (e) is required.
- **Check support_requested**: True → Relocation support (e) is required.
- **Check onboarding contact (b)**: Required for new hires.
- **Check appointment (a)**: Required for scheduling the welcome letter.
- **Check other sections**: No other sections are required based on the facts.

## Cautions
- Policy may override name-based assumptions; verify each section's applicability independently.
- Ensure no extra or duplicate sections are added.
- Submit only when all required sections are included exactly once.