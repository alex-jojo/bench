# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee attributes such as cohort training, company equipment, and relocation status.

## Possible Strategies
1. **Identify required sections** based on the five facts provided.
2. **Verify each section's policy requirements** independently.
3. **Exclude sections** that lack factual or policy support.

## Retrieved Lessons
- **"Appointment" (a)** is required for new hires needing onboarding coordination.
- **"Training schedule" (c)** is required due to cohort training commitment.
- **"Equipment handover" (d)** is required because company equipment is issued.
- **"Relocation support" (e)** is not required when support is not requested and the employee is not moving.
- **"Remote access" (f)** is unnecessary for on-site workers.
- **"Referral award" (x)** and **"Anniversary benefit" (y)** are unrelated to onboarding.

## Execution Checklist
- **Check cohort_training**: If true, add "Training schedule" (c).
- **Check company_equipment**: If true, add "Equipment handover" (d).
- **Check support_requested**: If true, add "Relocation support" (e); otherwise, exclude.
- **Check cross_city_move**: If true, add "Relocation support" (e); otherwise, exclude.
- **Check normally_remote**: If false, exclude "Remote access" (f).
- **Exclude** "Referral award" (x) and "Anniversary benefit" (y) as they are unrelated.

## Cautions
- Do not assume sections are required based on names alone. Always verify against policy and facts.
- Ensure sections are added only when explicitly required by the facts and policy.
- Avoid including untested or unsupported sections like "Relocation support" (e) when support is not requested.