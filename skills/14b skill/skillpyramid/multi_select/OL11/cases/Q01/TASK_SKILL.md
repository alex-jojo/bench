# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion and field validation for onboarding letters based on work order flags and reference data

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order flags to determine conditional sections:
   - Include training details if cohort_training is true
   - Include relocation info if cross_city_move and support_requested are true
   - Include access slot if normally_remote is true
   - Include equipment handover if company_equipment is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- Always include mandatory sections (position/start date, contact info) regardless of flags
- Section inclusion depends on up to two attributes per section (e.g., cross_city_move + support_requested for relocation info)
- Field values must match reference data exactly (even if section is correctly included)
- Duplicate sections are strictly prohibited
- When all flags are false, only mandatory sections are required

## Execution Checklist
1. Verify work order flags: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Include mandatory sections:
   - Section a (position/start date): Always required
   - Section b (contact info): Always required
3. Conditionally include additional sections based on flags:
   - Section c (training details): Include if cohort_training is true
   - Section e (relocation info): Include if cross_city_move and support_requested are both true
   - Section f (access slot): Include if normally_remote is true
   - Section d (equipment handover): Include if company_equipment is true
4. For each included section, copy fields directly from work_order.reference:
   - position, start_date for section a
   - contact_name, contact_email for section b
   - training_session, training_date for section c
   - relocation_contact, relocation_deadline for section e
   - access_slot for section f
   - handover_method, handover_date for section d
5. Ensure no duplicate sections are added to the draft
6. Submit when all required sections are correctly included

## Cautions
- All field values must be directly copied from work_order.reference
- No sections should be added when flags don't meet inclusion criteria
- Section order is irrelevant but duplication is strictly prohibited
- Must account for all five flags in combination for section evaluation
- When all flags are false, only mandatory sections (a and b) are required

Current observations and environment feedback always override this skill.