# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for the onboarding work order based on employee profile facts and company policy.

## Possible Strategies
1. Evaluate each section's dependency on the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Apply company policy rules to determine applicability.
3. Ensure no duplicates or missing sections.

## Retrieved Lessons
- **multi-select-ol12-r09**: Sections a (Appointment), c (Training schedule), and e (Relocation support) are required based on cohort_training and support_requested.
- **multi-select-ol12-r05**: Sections a (Appointment), b (Onboarding contact), and c (Training schedule) are required for onboarding processes.
- **multi-select-ol12-r16**: Sections a (Appointment), b (Onboarding contact), and e (Relocation support) are required for onboarding coordination.

## Execution Checklist
- **Check cohort_training**: If true, add section c (Training schedule).
- **Check support_requested**: If true, add section e (Relocation support).
- **Check cross_city_move**: If true, add section e (Relocation support).
- **Check normally_remote**: If true, add section f (Remote access).
- **Check company_equipment**: If true, add section d (Equipment handover).
- **Check if Appointment (a) is required**: Add section a (Appointment) for onboarding processes.

## Cautions
- Policy may differ from surface-level expectations; verify each section's dependency on facts.
- Do not assume sections are required based on names alone.
- Ensure no duplicates or missing sections when submitting.