# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check each section's dependency on the provided facts.
2. Apply policy rules to determine applicability.
3. Select sections that align with the employee's profile and company policy.

## Retrieved Lessons
- **Appointment (a):** Required for scheduling the welcome letter, even if the employee is new.
- **Onboarding contact (b):** Required for new hires, as implied by the onboarding letter request.
- **Training schedule (c):** Not required if cohort_training is false.
- **Equipment handover (d):** Not required if company_equipment is false.
- **Relocation support (e):** Not required if cross_city_move is false.
- **Remote access (f):** Not required if normally_remote is false.
- **Referral award (x):** Not required as there is no evidence.
- **Anniversary benefit (y):** Not required for new hires.

## Execution Checklist
- **Appointment (a):** Add if the employee is new (implied by the onboarding letter request).
- **Onboarding contact (b):** Add as required for new hires.
- **Training schedule (c):** Skip if cohort_training is false.
- **Equipment handover (d):** Skip if company_equipment is false.
- **Relocation support (e):** Skip if cross_city_move is false.
- **Remote access (f):** Skip if normally_remote is false.
- **Referral award (x):** Skip as there is no evidence.
- **Anniversary benefit (y):** Skip as it is not relevant for new hires.

## Cautions
- Do not assume section requirements based on names; strictly follow policy and fact dependencies.
- Ensure that all selected sections are supported by the provided facts and company policy.
- Submit only the exact set of required section IDs based on the employee's profile and company policy.