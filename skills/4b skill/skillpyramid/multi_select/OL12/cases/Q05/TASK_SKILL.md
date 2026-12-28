# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile and policy.

## Possible Strategies
Evaluate each section's applicability using the five facts and policy guidelines.

## Retrieved Lessons
- **Training schedule (c)**: Required because `cohort_training` is true.
- **Remote access (f)**: Required because `normally_remote` is true.
- **Appointment (a)**: Not required as no start date is explicitly mentioned.

## Execution Checklist
- **Check `cohort_training`**: If true, add **c (Training schedule)**.
- **Check `normally_remote`**: If true, add **f (Remote access)**.
- **Check `support_requested`**: If true, add **e (Relocation support)**.
- **Check `cross_city_move`**: If true, add **e (Relocation support)**.
- **Check `company_equipment`**: If true, add **d (Equipment handover)**.

## Cautions
- Policy overrides names; verify each section's applicability independently.
- Do not assume sections are required based on names alone.
- Ensure each section is added exactly once and only when policy mandates it.