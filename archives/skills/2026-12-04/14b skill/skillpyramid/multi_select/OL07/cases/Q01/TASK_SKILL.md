# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and populate required sections of an onboarding letter based on work order flags and company policy rules

## Possible Strategies
Evaluate each catalog section against work order flags using company policy rules, then write required sections with correct field values from reference data

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Provides decision logic for section inclusion based on flags. Sections a (position/start date) and b (contact info) are always required. Other sections (c-f) are conditionally included based on specific flag combinations.
- **multi-select-ol07-r01**: Confirms sections a and b are always required regardless of flag states. Other sections require specific flag combinations (e.g., section d requires company_equipment=true).
- **multi-select-ol07-r08**: Reinforces that sections a, b, d, and f must be included with exact values from reference data when their conditions are met.

## Execution Checklist
1. Parse work order flags: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Verify reference data contains required fields for all potential sections
3. Apply inclusion rules:
   - Always include section a (position, start_date)
   - Always include section b (contact_name, contact_email)
   - Include section c (training_session, training_date) only if cohort_training=true
   - Include section d (handover_method, handover_date) only if company_equipment=true
   - Include section e (relocation_contact, relocation_deadline) only if cross_city_move=true or support_requested=true
   - Include section f (access_slot) only if normally_remote=true
4. Validate field values from reference data exactly match required values
5. Write sections using write_section with correct field mappings
6. Submit draft when all required sections are correctly included

## Cautions
- Must strictly follow policy rules to avoid incorrect section inclusion
- Field values must exactly match work order reference data (e.g., access_slot date must be "2027-01-11 11:00 UTC")
- Duplicate sections or missing required sections result in failure
- All flags are false in current observation, so only sections a and b are required
- Do not include sections for benefits (benefit_name) or referral codes (referral_code) as no policy rule triggers them

Current observations and environment feedback always override this skill.