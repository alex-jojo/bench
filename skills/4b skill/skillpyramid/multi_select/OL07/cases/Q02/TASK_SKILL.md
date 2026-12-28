# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check cohort_training status to determine training-related sections.
2. Verify company_equipment status to determine equipment-related sections.
3. Assess cross_city_move, support_requested, and normally_remote to determine other relevant sections.

## Retrieved Lessons
- If cohort_training is true, include training schedule (c).
- Onboarding contact (b) is always required.
- Appointment (a) is needed for cohort training.
- Equipment handover (d) is required regardless of company_equipment status.

## Execution Checklist
- If cohort_training is true: add a (Appointment), b (Onboarding contact), c (Training schedule)
- If company_equipment is false: add d (Equipment handover)
- If cross_city_move is true: add e (Relocation support)
- If support_requested is true: add e (Relocation support)
- If normally_remote is true: add f (Remote access)

## Cautions
- Do not assume sections are required based on option names alone.
- Verify company policy for each section's applicability.
- Ensure no duplicate sections are added.
- Submit only when all required sections are included exactly once.