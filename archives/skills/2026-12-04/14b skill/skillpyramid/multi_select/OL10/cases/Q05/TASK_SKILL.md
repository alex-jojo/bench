# Conditional Onboarding Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on work order flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data fields.

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include:
   - Section c (training details) if cohort_training = true
   - Section f (access slot) if normally_remote = true
3. Exclude sections not triggered by flag states or reference data
4. Verify no duplicate sections in the draft

## Retrieved Lessons
- Mandatory sections a and b must always be included (from all provisional skills)
- Section c is required when cohort_training = true (R04, R08)
- Section f is required when normally_remote = true (R08, R04)
- Sections d (handover) and e (relocation) are excluded when company_equipment = false and cross_city_move = false respectively (R03, R08)

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email
3. If cohort_training = true, write section c with training_session and training_date
4. If normally_remote = true, write section f with access_slot
5. Do not include sections d or e as company_equipment = false and cross_city_move = false
6. Submit when all required sections are correctly included

## Cautions
- Must avoid duplicates (even with correct fields)
- Must ensure field values match reference data exactly
- Do not include sections unless explicitly triggered by flag conditions
- Current policy allows sections to depend on up to two attributes, but in this case only single-attribute conditions apply

Current observations and environment feedback always override this skill.