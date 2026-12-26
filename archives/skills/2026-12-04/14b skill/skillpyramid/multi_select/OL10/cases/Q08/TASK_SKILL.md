# Onboarding Section Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by evaluating work order flags against conditional inclusion rules for sections a (position/start date), b (contact details), and other sections based on flags like support_requested, cross_city_move, company_equipment, cohort_training, and normally_remote.

## Possible Strategies
1. Always include mandatory sections a and b
2. Conditionally include sections based on flag states:
   - Section c (training details) if cohort_training = true
   - Section d (handover method/date) if company_equipment = true
   - Section e (relocation details) if cross_city_move = true AND support_requested = true
   - Section f (access slot) if normally_remote = true

## Retrieved Lessons
- Always include sections a and b regardless of flags (confirmed in R03, R04, R08, R10, R13)
- Section e (relocation) requires both cross_city_move and support_requested to be true (R08)
- Section d (handover) is conditionally included based on company_equipment (R03)
- Section f (access slot) depends on normally_remote (R04)
- No section is required unless explicitly triggered by flag conditions (conditional-onboarding-section-inclusion)

## Execution Checklist
1. Parse work order flags and reference data
2. Verify mandatory sections a and b are included:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
3. Evaluate conditional sections:
   - If company_equipment = true → include section d (handover_method, handover_date)
   - If cross_city_move = true AND support_requested = true → include section e (relocation_contact, relocation_deadline)
   - If normally_remote = true → include section f (access_slot)
   - If cohort_training = true → include section c (training_session, training_date)
4. Exclude all other sections not triggered by flag conditions
5. Write each required section using exact field values from reference data
6. Submit when all required sections are correctly included

## Cautions
- Strictly follow inclusion rules - no sections should be added unless explicitly required by flags
- Verify field values are copied verbatim from reference data
- Avoid duplicate sections (even with correct fields)
- If cross_city_move = true but support_requested = false, do not include relocation sections
- If company_equipment = false, exclude handover method/date sections

Current observations and environment feedback always override this skill.