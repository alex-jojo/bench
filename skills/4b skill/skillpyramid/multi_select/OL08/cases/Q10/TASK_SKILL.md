# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes such as cohort training, cross-city moves, and relocation support requests.

## Possible Strategies
1. Map each fact to relevant sections using the provided catalog.
2. Validate section applicability against policy guidelines.
3. Compile required sections based on explicit facts and policy rules.

## Retrieved Lessons
- **Relocation Support (e)** is required when `support_requested = true`.
- **Equipment Handover (d)** is required regardless of `company_equipment` value based on policy.
- **Appointment (a)** and **Onboarding contact (b)** are universally required for onboarding.
- **Training schedule (c)** is required when `cohort_training = true`.

## Execution Checklist
- **Appointment (a)**: Required for onboarding due to the new hire's start date.
- **Onboarding contact (b)**: Necessary for initial communication with the employee.
- **Training schedule (c)**: Required because `cohort_training = true`.
- **Equipment handover (d)**: Required regardless of `company_equipment` value.
- **Relocation support (e)**: Required because `support_requested = true`.

## Cautions
- Policy may vary; always verify section applicability against explicit guidelines.
- Sections like `Remote access (f)`, `Referral award (x)`, and `Anniversary benefit (y)` are untested and should be excluded unless explicitly required by policy.
- The final submission must include each required section exactly once.