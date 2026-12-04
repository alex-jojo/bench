# Onboarding Letter Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on flag logic and reference data accuracy for task class onboarding-letter-preparation.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include sections based on flag combinations:
   - Section e (Relocation Support) if support_requested AND cross_city_move are true
   - Section c (Training Details) if cohort_training is true
   - Section d (Equipment Issuance) if company_equipment is true
   - Section f (Access Slot) if normally_remote is true
3. Copy fields exactly from reference data for included sections

## Retrieved Lessons
- Universal rule for section inclusion based on flag logic (onboarding-letter-section-policy)
- Must avoid duplicate sections and ensure field values match reference data exactly (onboarding-section-inclusion-policy)
- Sections may depend on at most two attributes (e.g., support_requested and cross_city_move for section e) (multi-select-ol04-r05)
- Unconditional sections a and b must always be included regardless of flag states (multi-select-ol04-r08)

## Execution Checklist
1. Verify work order flags: cohort_training=true, cross_city_move=true, support_requested=true, company_equipment=false, normally_remote=false
2. Write section a with fields: position="Design Assistant", start_date="2027-03-15"
3. Write section b with fields: contact_name="Sam Dale", contact_email="sam.dale@example.org"
4. Write section c with fields: training_session="TR-5693", training_date="2027-03-18"
5. Write section e with fields: relocation_contact="Jo Vale", relocation_deadline="2027-03-22"
6. Confirm no duplicate sections are included
7. Call submit() when all required sections are correctly included

## Cautions
- Must avoid duplicate sections which invalidate the letter
- Field mismatches (e.g., incorrect dates) prevent task success even if all required sections are present
- Unconditional sections a and b must always be included regardless of flag states
- Only include section e when both support_requested and cross_city_move are true
- Do not include section f as normally_remote is false

Current observations and environment feedback always override this skill.