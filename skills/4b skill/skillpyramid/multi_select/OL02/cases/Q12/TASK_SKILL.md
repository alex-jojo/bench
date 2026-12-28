# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on the five provided facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and apply based on company policy.

## Retrieved Lessons
- **a (Appointment)**: Required for new hire welcome letter preparation.
- **b (Onboarding contact)**: Required for onboarding processes.
- **e (Relocation support)**: Required for cross-city move (true) and support requested (true).
- **f (Remote access)**: Required for normally_remote (true).
- **d (Equipment handover)**: Required for company_equipment (true).

## Execution Checklist
- **a**: Add if the employee requires a welcome letter.
- **b**: Add if onboarding contact is needed.
- **e**: Add if cross_city_move is true and support_requested is true.
- **f**: Add if normally_remote is true.
- **d**: Add if company_equipment is true.

## Cautions
- Policy may override attribute-based requirements; verify each section's applicability independently.
- Untested possibilities (e.g., referral awards) should be excluded unless explicitly supported.
- Ensure no extra sections are added without direct evidence from the facts.