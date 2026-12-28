# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes such as cross-city moves, equipment issuance, and remote work status.

## Possible Strategies
1. Check each catalog entry against the provided facts to determine applicability.
2. Use the company's fixed policy to decide which sections are required.
3. Avoid assuming requirements based on option names; rely strictly on provided facts.

## Retrieved Lessons
- **Appointment (a)**: Required for scheduling the welcome letter, as the employee needs coordination.
- **Equipment handover (d)**: Required because company_equipment is true.
- **Remote access (f)**: Required because normally_remote is true.

## Execution Checklist
- **Appointment (a)**: Add if the employee needs scheduling for the onboarding letter.
- **Equipment handover (d)**: Add if company_equipment is true.
- **Remote access (f)**: Add if normally_remote is true.
- **Relocation support (e)**: Not required if support_requested is false and cross_city_move is true.
- **Training schedule (c)**: Not required if cohort_training is false.
- **Referral award (x)** and **Anniversary benefit (y)**: Not required as they are unrelated to the provided facts.

## Cautions
- Do not assume section requirements based on option names; rely strictly on provided facts and policy.
- Ensure that only sections directly tied to the employee's attributes are included.
- Verify that all selected sections align with the company's fixed policy.