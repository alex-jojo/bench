# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
1. Evaluate `company_equipment` status to determine if "Equipment handover" (d) is required.
2. Check `support_requested` to decide if "Relocation support" (e) applies.
3. Match `cohort_training` and `normally_remote` flags to determine if "Training schedule" (c) or "Remote access" (f) are needed.
4. Assess the need for "Appointment" (a) and "Onboarding contact" (b) based on the employee's new status.

## Retrieved Lessons
- **multi-select-ol10-r19**: "Equipment handover" (d) is required when `company_equipment` is true.
- **multi-select-ol10-r16**: "Appointment" (a) and "Onboarding contact" (b) are required for onboarding a new employee.

## Execution Checklist
- **Check `company_equipment`**: If true, add "Equipment handover" (d).
- **Check `support_requested`**: If true, add "Relocation support" (e). If false, exclude it.
- **Check `cohort_training`**: If true, add "Training schedule" (c). If false, exclude it.
- **Check `normally_remote`**: If true, add "Remote access" (f). If false, exclude it.
- **Check new employee status**: Add "Appointment" (a) and "Onboarding contact" (b) for onboarding coordination.

## Cautions
- Policy may differ from expectations; verify section requirements against facts, not just names.
- Avoid adding sections not explicitly supported by the facts.
- Ensure no duplicates or missing sections in the final submission.