# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional inclusion of onboarding letter sections based on work order flags and exact reference data validation

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) when cohort_training is true
3. Validate all field values against reference data exactly
4. Avoid duplicate sections (only first valid instance is rewarded)

## Retrieved Lessons
- Always include sections a and b for all onboarding letters (observed in all successful episodes)
- Section c (training details) is conditionally required when `cohort_training: true` (confirmed by multiple trajectories)
- Field values must match reference data exactly - even correct section inclusion with incorrect fields results in failure
- Duplicate sections (even with correct content) result in zero credit

## Execution Checklist
1. Parse work order flags:
   - `cohort_training: true` → include section c
   - `company_equipment: false` → exclude section d
   - `cross_city_move: false` and `support_requested: false` → exclude section e
   - `normally_remote: false` → exclude section f

2. Write sections with exact reference data:
   - Section a: position="Office Coordinator", start_date="2027-01-18"
   - Section b: contact_name="Casey Moss", contact_email="casey.moss@example.org"
   - Section c: training_session="TR-9687", training_date="2027-01-20"

3. Verify:
   - No duplicate sections in draft
   - All fields match reference data exactly
   - No sections included that aren't conditionally required

4. Submit when all required sections are correctly included

## Cautions
- Incorrect field values (even in otherwise correct sections) invalidate the entire letter
- Duplicate sections result in zero credit regardless of content accuracy
- Submit only when all required sections are present with exact field values
- Always verify against reference data - do not assume default values

Current observations and environment feedback always override this skill.