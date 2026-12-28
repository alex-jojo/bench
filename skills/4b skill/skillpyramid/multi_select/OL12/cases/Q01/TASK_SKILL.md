# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee flags and company policy.

## Possible Strategies
Evaluate each section's dependency on the provided facts and apply according to company policy.

## Retrieved Lessons
- **multi-select-ol12-r02**: Section dependencies based on cohort training and relocation requests.
- **multi-select-ol12-r17**: Conditional logic for required sections based on employee status.

## Execution Checklist
1. **Check "Appointment" (a)**: Required for onboarding processes due to new employee status and specific start date.
2. **Check "Onboarding contact" (b)**: Mandatory for coordinating the onboarding workflow.
3. **Check "Training schedule" (c)**: Not required as cohort_training is false.
4. **Check "Equipment handover" (d)**: Not required as company_equipment is false.
5. **Check "Relocation support" (e)**: Not required as support_requested is false.
6. **Check "Remote access" (f)**: Not required as normally_remote is false.
7. **Check "Referral award" (x)**: Untested and not supported by evidence.
8. **Check "Anniversary benefit" (y)**: Untested and not supported by evidence.

## Cautions
- Policy may differ from intuitive assumptions; verify each section's requirements independently.
- Only add sections explicitly required by the facts and policy.
- Avoid untested sections like referral awards or anniversary benefits without evidence.