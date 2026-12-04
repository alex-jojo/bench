# Onboarding Letter Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a document-generation task for onboarding letters by selecting required sections based on employee attributes and company policy.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) as they are universally required
2. Include section c (training details) when `cohort_training` is true
3. Include section d (handover details) only when `company_equipment` is true
4. Exclude relocation-related sections when both `cross_city_move` and `support_requested` are false
5. Verify field values against work_order reference data before writing sections

## Retrieved Lessons
- Section c (training details) is conditionally required based on `cohort_training` (multi-select-ol09-r08)
- Sections a and b are always required regardless of attributes (multi-select-ol09-r14)
- Section d depends on `company_equipment` status (multi-select-ol09-r14)
- Relocation sections are excluded when `cross_city_move` and `support_requested` are both false (multi-select-ol09-r02)

## Execution Checklist
1. Parse work_order flags: 
   - `cohort_training`: true
   - `company_equipment`: false
   - `cross_city_move`: false
   - `support_requested`: false
   - `normally_remote`: false

2. Write required sections:
   - Section a: Use `position` and `start_date` from reference
   - Section b: Use `contact_name` and `contact_email` from reference
   - Section c: Use `training_session` and `training_date` from reference (triggered by `cohort_training: true`)

3. Exclude sections:
   - Section d (handover details) - `company_equipment: false`
   - Section e (relocation) - `cross_city_move: false` and `support_requested: false`
   - Section x (referral code) - not required under current conditions

4. Verify all fields match reference data exactly
5. Submit when all required sections are correctly appended

## Cautions
- Incorrect field values invalidate sections even if section ID is correct
- Never include sections unless explicitly triggered by attribute conditions
- A single example cannot confirm universal rules - always verify against current policy
- Section f (access slot) inclusion remains unconfirmed without additional attribute testing

Current observations and environment feedback always override this skill.