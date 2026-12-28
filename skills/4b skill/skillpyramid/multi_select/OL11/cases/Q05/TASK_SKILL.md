# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and policy rules.

## Possible Strategies
1. Check the employee's cohort_training status to determine if training schedule (c) is required.
2. Evaluate the normally_remote status to determine if remote access (f) is needed.
3. Assess cross_city_move and support_requested to determine if relocation support (e) is required.
4. Apply policy rules to catalog sections based on the employee's attributes.

## Retrieved Lessons
- **a (Appointment)**: Required for onboarding processes and scheduling the welcome letter.
- **b (Onboarding contact)**: Standard onboarding step, required regardless of specific facts.
- **c (Training schedule)**: Required if the employee is in a cohort training (cohort_training = true).
- **e (Relocation support)**: Not required if the employee is not moving (cross_city_move = false) and has not requested support (support_requested = false).
- **f (Remote access)**: Not required if the employee usually works on-site (normally_remote = false).

## Execution Checklist
- **cohort_training = true**: Include section c (Training schedule).
- **normally_remote = true**: Include section f (Remote access) if policy requires it, but evidence does not confirm this.
- **cross_city_move = false and support_requested = false**: Exclude section e (Relocation support).
- **company_equipment = false**: Exclude section d (Equipment handover).
- **Anniversary benefit (y)**: Not required based on current facts.

## Cautions
- Policy may require sections regardless of attribute values; avoid adding unsupported sections.
- The inclusion of sections like f (Remote access) is untested and should be verified against policy rules.
- Always verify that sections are required by policy, not just by attribute values.