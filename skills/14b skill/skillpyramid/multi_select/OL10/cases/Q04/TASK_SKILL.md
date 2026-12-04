# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and company policy.

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include sections based on flag states:
   - Section c (training details) if cohort_training = true
   - Section d (handover method/date) if company_equipment = true
   - Section e (relocation details) if cross_city_move = true AND support_requested = true
   - Section f (access slot) if normally_remote = true
3. Exclude sections not triggered by any flag or reference data fields
4. Verify that each section is written exactly once (no duplicates)

## Retrieved Lessons
- Always include sections a and b regardless of flags
- Section c is required when cohort_training is true (as in R04)
- Section d is required when company_equipment is true (as in R03 and R13)
- Section e requires both cross_city_move and support_requested to be true (as in R08)
- Section f is required when normally_remote is true (as in R08)

## Execution Checklist
1. Confirm mandatory sections a and b are included:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
2. Include section c if cohort_training = true:
   - training_session, training_date
3. Include section d if company_equipment = true:
   - handover_method, handover_date
4. Exclude section e since cross_city_move = false
5. Exclude section f since normally_remote = false
6. Verify no duplicate sections are added
7. Call submit() when all required sections are correctly included

## Cautions
- Strictly follow policy rules to avoid section omission or duplication (both result in zero credit)
- Sections may depend on up to two attributes (e.g., cross_city_move + support_requested)
- Do not assume sections are required unless explicitly triggered by flag conditions or reference data
- Duplicates disqualify the letter regardless of field correctness

Current observations and environment feedback always override this skill.