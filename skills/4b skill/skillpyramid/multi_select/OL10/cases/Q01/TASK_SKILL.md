# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee profile flags and catalog policies.

## Possible Strategies
Evaluate each catalog entry against the five facts to determine applicability. Sections that depend on true flags are required; others are excluded.

## Retrieved Lessons
- **multi-select-ol10-r17**: "Appointment" (a) is required for onboarding a new employee.
- **multi-select-ol10-r19**: "Onboarding contact" (b) is required when relocation support is requested.
- **multi-select-ol10-r08**: "Equipment handover" (d) is required when company equipment is issued.
- **multi-select-ol10-r16**: "Training schedule" (c) is required when cohort training is attended.

## Execution Checklist
1. **Check "Appointment" (a)**: Required for onboarding a new employee (employee is new).
2. **Check "Onboarding contact" (b)**: Required if relocation support is requested (support_requested is false, so excluded).
3. **Check "Training schedule" (c)**: Required if cohort training is attended (cohort_training is false, so excluded).
4. **Check "Equipment handover" (d)**: Required if company equipment is issued (company_equipment is false, so excluded).
5. **Check "Relocation support" (e)**: Required if relocation support is requested (support_requested is false, so excluded).
6. **Check "Remote access" (f)**: Required if normally remote (normally_remote is false, so excluded).
7. **Check "Anniversary benefit" (y)**: Unrelated to current facts (no anniversary evidence).
8. **Check "Referral award" (x)**: Unrelated to current facts (no referral evidence).

## Cautions
- Do not assume section requirements based on names. Always verify against the company's fixed policy.
- Ensure no duplicates or extraneous sections are added.
- The employee's new status may require "Appointment" (a), but this is not explicitly tied to any flag.