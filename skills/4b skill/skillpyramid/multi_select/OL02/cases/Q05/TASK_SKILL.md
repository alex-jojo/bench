# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile and company policy.

## Possible Strategies
Evaluate each section's applicability using the five facts and policy guidelines. Check dependencies on cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote.

## Retrieved Lessons
- **a (Appointment)**: Required for onboarding, as the employee needs a welcome letter.
- **b (Onboarding contact)**: Directly tied to onboarding processes for a new hire.
- **c (Training schedule)**: Required if cohort_training is true, regardless of remote status.
- **f (Remote access)**: Required if normally_remote is true.
- **e (Relocation support)**: Not required if support_requested is false and cross_city_move is false.
- **d (Equipment handover)**: Not required if company_equipment is false.
- **x (Referral award)** and **y (Anniversary benefit)**: Not applicable to this scenario.

## Execution Checklist
- **a**: Add if onboarding is required (always true for new hires).
- **b**: Add if onboarding contact is needed (always true for new hires).
- **c**: Add if cohort_training is true (current fact: true).
- **f**: Add if normally_remote is true (current fact: true).
- **e**: Skip if support_requested is false and cross_city_move is false (current facts: false, false).
- **d**: Skip if company_equipment is false (current fact: false).
- **x/y**: Skip unless explicitly tied to the employee's conditions (not applicable here).

## Cautions
- Avoid assumptions about section requirements based on names alone; strictly follow policy guidelines.
- Check each section's dependency on the five facts and policy rules.
- If in doubt, prioritize sections explicitly tied to the employee's profile (e.g., cohort_training, normally_remote).