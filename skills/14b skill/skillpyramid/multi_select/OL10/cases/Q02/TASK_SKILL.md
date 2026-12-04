# Onboarding Section Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate work order flags to determine which sections must be included in onboarding letters, which are conditionally required, and which must be excluded to avoid duplicates

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include section c (training details) when cohort_training = true
3. Exclude sections not triggered by flag states or reference data fields
4. Verify that each section is written exactly once (no duplicates)

## Retrieved Lessons
- From conditional-onboarding-section-inclusion: Mandatory sections a and b are always present. Section c is included when cohort_training = true. Sections e (relocation) and f (access slot) depend on cross_city_move/normally_remote flags which are false here.
- From multi-select-ol10-r08: Section c is included when cohort_training = true. Section e requires cross_city_move AND support_requested which are both false here.
- From multi-select-ol10-r04: Section a and b are always required. Section c is required if cohort_training is true.

## Execution Checklist
1. Write section a with fields: position, start_date
2. Write section b with fields: contact_name, contact_email
3. Write section c with fields: training_session, training_date
4. Confirm no other sections are required based on flag states (company_equipment = false, cross_city_move = false, support_requested = false, normally_remote = false)
5. Submit draft when all required sections are correctly included

## Cautions
- Strict exclusion of duplicate sections (even with correct fields)
- Sections may depend on up to two attributes (e.g., cross_city_move + support_requested)
- No section is required unless explicitly triggered by flag conditions or reference data
- Duplicates disqualify the letter regardless of field correctness

Current observations and environment feedback always override this skill.