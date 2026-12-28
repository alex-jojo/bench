# Onboarding Sections Based on Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required onboarding sections based on the employee's profile, particularly when support is requested.

## Possible Strategies
- Check if support is requested and cross-city move status to determine relocation support.
- Identify onboarding contact if cohort training is not required.
- Evaluate other factors like equipment or remote work status.

## Retrieved Lessons
- When support is requested, relocation support (e) may be required, but only if the employee is moving (cross_city_move is true).
- Onboarding contact (b) is typically required if cohort training is not involved.

## Execution Checklist
- If support_requested is true and cross_city_move is true, add e (Relocation support).
- If cohort_training is false, add b (Onboarding contact).
- Verify other facts (company_equipment, normally_remote) to determine additional sections.

## Cautions
- Relocation support (e) is not required if the employee is not moving (cross_city_move is false).
- Onboarding contact (b) is required only if cohort training is not involved.
- Always verify the company's fixed policy for each section's applicability.