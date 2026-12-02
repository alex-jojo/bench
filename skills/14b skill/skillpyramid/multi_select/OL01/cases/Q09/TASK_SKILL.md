# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation task to determine required sections and their fields for employee onboarding letters based on work order flags and reference data.

## Possible Strategies
1. Parse work order flags to identify attribute combinations
2. Apply section inclusion rules based on attribute pairs (up to two attributes)
3. Extract exact field values from work order reference data
4. Write required sections in any order using write_section
5. Submit when all required sections are correctly included

## Retrieved Lessons
- Always include sections a (position/start date), b (contact info), and d (handover details) as they are consistently required
- Section e (relocation details) requires both cross_city_move=true and support_requested=true
- Section c (training details) is required when cohort_training=true
- Section f (access slot) is required when normally_remote=true
- Field values must exactly match work order reference data (e.g., access_slot date must be precise)
- Incorrect field values invalidate entire sections even if other sections are correct
- Duplicate sections earn zero credit

## Execution Checklist
1. Verify work order flags: 
   - cross_city_move=true and support_requested=true → include section e
   - cohort_training=true → include section c
   - normally_remote=true → include section f
   - company_equipment=true → include equipment issuance section (untested but policy allows)
2. Extract fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section c: training_session, training_date
   - Section d: handover_method, handover_date
   - Section e: relocation_contact, relocation_deadline
   - Section f: access_slot
3. Write each required section using write_section with exact field values
4. Submit when all required sections are correctly included (no duplicates, no missing sections)

## Cautions
- Do not include sections not triggered by attribute combinations (e.g., referral_code is not required)
- Ensure field values match work order reference data exactly (date formats, spelling)
- Avoid duplicate sections - they earn zero credit
- Submit only when all required sections are correctly included
- Section order is unrestricted but submission requires all sections

Current observations and environment feedback always override this skill.