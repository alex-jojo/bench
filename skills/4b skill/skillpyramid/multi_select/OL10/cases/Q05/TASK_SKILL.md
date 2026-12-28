# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
Evaluate each catalog entry against the five facts to determine applicability under company policy. Prioritize sections that directly depend on the provided facts.

## Retrieved Lessons
- **multi-select-ol10-r17**: "Appointment (a)" is required for onboarding coordination.
- **multi-select-ol10-r18**: "Onboarding contact (b)" and "Equipment handover (d)" are required for new hires and relocation support, but "d" is excluded here due to company_equipment = false.
- **multi-select-ol10-r19**: "Relocation support (e)" is excluded due to support_requested = false.

## Execution Checklist
- **a (Appointment)**: Required for onboarding coordination (employee is new).
- **b (Onboarding contact)**: Required for new hires (employee is new).
- **c (Training schedule)**: Required because cohort_training = true.
- **d (Equipment handover)**: Excluded because company_equipment = false.
- **e (Relocation support)**: Excluded because support_requested = false.
- **f (Remote access)**: Not required as normally_remote = true, but no explicit policy link.
- **x (Referral award)** and **y (Anniversary benefit)**: Untested and excluded due to lack of policy ties.

## Cautions
- Avoid assuming section requirements based on option names. Verify each section's dependency on the five facts.
- Ensure no duplicates or missing sections. Submit only when all required sections are included exactly once.