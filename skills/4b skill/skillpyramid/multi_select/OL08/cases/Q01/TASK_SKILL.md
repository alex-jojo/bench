# Onboarding Sections Based on Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check each section's dependency on the provided flags.
2. Apply sections that are always required by policy.
3. Exclude sections dependent on false flags.

## Retrieved Lessons
- **Onboarding contact (b)** is mandatory for all new hires (retrieved from multi-select-ol08-r20).
- **Appointment (a)** is required for new hires starting on a specific date (retrieved from multi-select-ol08-r20).
- **Equipment handover (d)** is not required when company_equipment is false (retrieved from multi-select-ol08-r20).
- **Relocation support (e)** is not required when support_requested is false (retrieved from multi-select-ol08-r20).

## Execution Checklist
- **Appointment (a)**: Required for new hires starting on a specific date (2027-10-11). Include if the employee is new.
- **Onboarding contact (b)**: Mandatory for all new hires. Include based on the employee's new status.
- **Training schedule (c)**: Not required when cohort_training is false. Exclude.
- **Equipment handover (d)**: Not required when company_equipment is false. Exclude.
- **Relocation support (e)**: Not required when support_requested is false. Exclude.
- **Remote access (f)**: Not required when normally_remote is false. Exclude.
- **Referral award (x)**: Unrelated to the facts. Exclude.
- **Anniversary benefit (y)**: Unrelated to the facts. Exclude.

## Cautions
- Do not assume sections are required based on names; follow company policy and flag dependencies.
- The policy may allow for exceptions, but the task requires strict adherence to the provided facts.
- The initial observation indicates the employee is new, so sections related to onboarding (a, b) are likely required.