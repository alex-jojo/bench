# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (cross_city_move, support_requested, etc.)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) as they are universally required
2. Include section e (relocation contact/deadline) when cross_city_move is true
3. Include section d (handover method/date) when company_equipment is true
4. Include section c (training details) when cohort_training is true
5. Verify field values from work_order.reference for each required section

## Retrieved Lessons
- Cross-city move (true) triggers section e inclusion (relocation contact/deadline) as confirmed in trajectory R01
- Sections a and b are always required regardless of attributes (confirmed in R14)
- Section d is conditionally required based on company_equipment status (observed in R10)
- Support_requested alone does not trigger relocation sections when cross_city_move is false (observed in R15)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If cross_city_move is true, write section e with relocation_contact and relocation_deadline
4. If company_equipment is true, write section d with handover_method and handover_date
5. If cohort_training is true, write section c with training_session and training_date
6. Submit when all required sections are correctly included

## Cautions
- Must use exact field names from catalog for each section
- Duplicate sections or missing required sections result in zero credit
- Field values must match work_order.reference exactly
- Section inclusion policy is fixed and must be applied strictly
- A single example cannot confirm universal rules - always verify against current attributes

Current observations and environment feedback always override this skill.