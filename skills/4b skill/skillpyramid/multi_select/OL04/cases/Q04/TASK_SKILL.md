# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and catalog rules.

## Possible Strategies
1. Check each section's dependency on the five facts.
2. Apply catalog rules to determine which sections are required.
3. Verify against policy guidelines to ensure compliance.

## Retrieved Lessons
- **a (Appointment)** is required for new employees with a start date.
- **d (Equipment handover)** is required when company_equipment is true.
- **b (Onboarding contact)** is required for new hires regardless of remote status.

## Execution Checklist
- **a**: Add if the employee has a start date (e.g., 2027-08-16).
- **b**: Add for new hires regardless of remote status.
- **d**: Add if company_equipment is true.
- **e**: Only add if cross_city_move is true and support_requested is true.
- **f**: Only add if normally_remote is true.
- **x** and **y**: Only add if explicitly supported by policy or facts.

## Cautions
- Policy may override literal fact interpretations; verify against catalog rules.
- Ensure no duplicate or unneeded sections are added.
- Cross-check with the initial observation and policy guidelines.