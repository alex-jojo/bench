# Select Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for the onboarding work order based on the employee's profile attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on the provided facts (cohort_training, company_equipment, etc.) and apply company policy to determine applicability.

## Retrieved Lessons
- **Training schedule (c)** is required because `cohort_training` is true.
- **Equipment handover (d)** is required because `company_equipment` is true.
- **Appointment (a)** is required because the employee starts on a specific date, necessitating a welcome letter.

## Execution Checklist
- **cohort_training is true**: Add section **c** (Training schedule).
- **company_equipment is true**: Add section **d** (Equipment handover).
- **employee starts on a specific date**: Add section **a** (Appointment).
- **support_requested is false**: Do not add section **e** (Relocation support).
- **normally_remote is false**: Do not add section **f** (Remote access).

## Cautions
- Policy may override direct attribute matching; verify each section's applicability independently.
- Do not assume sections are required based on names alone; rely on explicit policy links.
- Check each section's applicability independently as per the company's fixed policy.