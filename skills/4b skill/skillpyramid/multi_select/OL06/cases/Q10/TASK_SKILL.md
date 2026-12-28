# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee attributes.

## Possible Strategies
- Check each section's policy requirements against the employee's facts.
- Use the provided catalog to map attributes to section IDs.

## Retrieved Lessons
- Cohort training (true) → Training schedule (c).
- Cross-city move (true) → Relocation support (e).
- Support requested (true) → Relocation support (e).
- Appointment (a) is required for onboarding coordination.

## Execution Checklist
- If cohort_training is true, add 'c' (Training schedule).
- If cross_city_move is true and support_requested is true, add 'e' (Relocation support).
- If the employee is new, add 'a' (Appointment).

## Cautions
- Do not assume section requirements based solely on names; follow policy guidelines.
- Verify each section's applicability independently.
- Ensure no duplicates or missing sections.