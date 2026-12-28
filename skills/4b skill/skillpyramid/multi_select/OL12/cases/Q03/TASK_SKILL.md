# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile flags and company policies.

## Possible Strategies
Evaluate each catalog entry's policy against the work order flags to determine applicability. Prioritize sections dependent on explicit facts (e.g., company_equipment = true) and avoid untested assumptions.

## Retrieved Lessons
- **multi-select-ol12-r02**: Equipment handover (d) is required when company_equipment is true.
- **multi-select-ol12-r05**: Onboarding contact (b) is required for new employees.
- **multi-select-ol12-r06**: Appointment (a) is required for onboarding processes.

## Execution Checklist
1. **Check company_equipment**: If true, add "Equipment handover" (d).
2. **Check cohort_training**: If false, skip "Training schedule" (c).
3. **Check cross_city_move**: If false, skip "Relocation support" (e).
4. **Check support_requested**: If false, skip "Relocation support" (e).
5. **Check normally_remote**: If false, skip "Remote access" (f).
6. **Add "Appointment" (a)** for new employees.
7. **Add "Onboarding contact" (b)** for new employees.

## Cautions
- Policy may differ from literal interpretations; verify each section's applicability independently.
- Avoid adding untested sections (e.g., "Referral award" (x), "Anniversary benefit" (y)) without explicit evidence.
- Submit only when all required sections are added exactly once.