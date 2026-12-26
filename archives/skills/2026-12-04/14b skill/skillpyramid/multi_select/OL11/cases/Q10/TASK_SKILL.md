# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion and field accuracy validation for onboarding letters based on work order flags (cohort_training, cross_city_move, support_requested, company_equipment, normally_remote) and reference data.

## Possible Strategies
1. Always include mandatory sections (a: position/start date, b: contact info)
2. Include conditional sections based on attribute combinations:
   - c: training details if cohort_training is true
   - e: relocation info if cross_city_move and support_requested are true
   - f: access slot if normally_remote is false or cohort_training is true
3. Validate field values against reference data verbatim

## Retrieved Lessons
- Always include sections a and b regardless of attributes (from multi-select-ol11-r20 and r03)
- Section c is conditionally required when cohort_training is true (from r03 and r18)
- Section e requires both cross_city_move and support_requested to be true (from r17 and r05)
- Section f is included when normally_remote is false or cohort_training is true (from r18 and r05)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If cohort_training is true, write section c with training_session and training_date
4. If cross_city_move and support_requested are both true, write section e with relocation_contact and relocation_deadline
5. If normally_remote is false or cohort_training is true, write section f with access_slot
6. Verify all field values match reference data exactly
7. Submit when all required sections are included once with correct fields

## Cautions
- Duplicate sections will result in zero credit
- Incorrect field values (even in correctly included sections) will fail the task
- Section inclusion depends on exact attribute combinations (e.g., section e requires both cross_city_move and support_requested)
- Always validate against reference data for field values, not assumptions

Current observations and environment feedback always override this skill.