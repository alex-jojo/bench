# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and ensuring field values match reference data exactly.

## Possible Strategies
1. **Always Include** sections a (position/start date) and b (contact info) as they are universally required.
2. **Conditionally Include** sections based on flag combinations:
   - Section c (training details) if `cohort_training` is true
   - Section d (handover method/date) if `company_equipment` is true
   - Section e (relocation details) if both `cross_city_move` and `support_requested` are true
   - Section f (access slot) if `normally_remote` is true
3. **Validation** - Ensure all field values are copied exactly from the reference data without modification.

## Retrieved Lessons
- The policy requires sections to be included based on flag conditions, with field values directly copied from reference data (onboarding-letter-section-inclusion-policy).
- Incorrect field values (e.g., wrong dates) invalidate the entire letter even if sections are correctly included (multi-select-ol02-r20).
- Sections may depend on up to two attributes, but not more (onboarding-letter-section-inclusion-policy).

## Execution Checklist
1. Write section **a** with fields: `position` and `start_date` from reference data
2. Write section **b** with fields: `contact_name` and `contact_email` from reference data
3. If `cohort_training` is true, write section **c** with fields: `training_session` and `training_date`
4. If `company_equipment` is true, write section **d** with fields: `handover_method` and `handover_date`
5. If both `cross_city_move` and `support_requested` are true, write section **e** with fields: `relocation_contact` and `relocation_deadline`
6. If `normally_remote` is true, write section **f** with field: `access_slot`
7. Submit when all required sections are correctly appended with exact field values

## Cautions
- Must strictly follow section inclusion policy to avoid incorrect sections
- Field values must be directly copied from work order reference data without modification
- Duplicate sections (even if correct) result in task failure
- Incorrect field values invalidate the entire letter despite correct section inclusion
- Always verify field values against reference data before submission

Current observations and environment feedback always override this skill.