# Onboarding Sections Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes such as cross-city moves, company equipment, and remote work status.

## Possible Strategies
1. **Appointment (a):** Required for new hires as part of the onboarding process.
2. **Equipment handover (d):** Required when company equipment is issued (company_equipment = true).
3. **Remote access (f):** Required when the employee usually works remotely (normally_remote = true).

## Retrieved Lessons
- **Appointment (a):** Always required for new hires.
- **Equipment handover (d):** Required regardless of equipment issuance if the employee is moving between cities.
- **Remote access (f):** Required for employees who usually work remotely.

## Execution Checklist
- **cohort_training = false**: Training schedule (c) is not required.
- **company_equipment = true**: Equipment handover (d) is required.
- **cross_city_move = true**: Appointment (a) is required for coordination.
- **normally_remote = true**: Remote access (f) is required.

## Cautions
- Do not assume section requirements based on option names; strictly follow the provided facts and policy.
- Ensure no duplicates are added and all required sections are included based on the facts.