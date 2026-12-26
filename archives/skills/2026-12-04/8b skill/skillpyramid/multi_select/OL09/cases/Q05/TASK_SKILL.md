# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with required sections based on employee attributes and reference data, ensuring compliance with section inclusion policies.

## Possible Strategies
1. Reuse foundational sections a and b for position/start date and contact info
2. Add conditional sections based on cohort_training and normally_remote flags
3. Validate section inclusion against policy constraints
4. Execute write_section calls in correct order
5. Submit final draft with all required sections

## Retrieved Lessons
- Use always-required-sections-a-b for mandatory sections
- Include section C (Training Details) when cohort_training is true
- Include section F (Access Slot) when normally_remote is true
- Exclude sections based on false attributes (company_equipment, cross_city_move)
- Ensure exact field value matching from reference data

## Execution Checklist
1. Verify cohort_training flag is true (current observation: true)
   - Write section "C" with training_session and training_date from reference
2. Verify normally_remote flag is true (current observation: true)
   - Write section "F" with access_slot from reference
3. Ensure sections a and b are included via reuse (always required)
4. Confirm no other conditional sections apply (company_equipment=false, cross_city_move=false)
5. Validate all sections have correct field values from reference data
6. Call submit when all required sections are correctly written

## Cautions
- Assumes reference data contains required fields for all sections
- Requires exact match of attribute flags to section inclusion rules
- No section may appear more than once in the draft
- Field values must match reference data for task success

Current observations and environment feedback always override this skill.