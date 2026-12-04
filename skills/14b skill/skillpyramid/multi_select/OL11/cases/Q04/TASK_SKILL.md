# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order flags (cohort_training, company_equipment, etc.) and populating fields from reference data.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Conditionally include sections based on:
   - Training details if cohort_training is true
   - Equipment handover if company_equipment is true
   - Access slot if cohort_training is true
3. Verify field values match reference data exactly

## Retrieved Lessons
- Mandatory sections 'a' (position/start date) and 'b' (contact info) are always required
- Section 'c' (training details) is required when cohort_training is true
- Section 'd' (equipment handover) is required when company_equipment is true
- Section 'f' (access slot) is required when cohort_training is true
- Fields must be copied verbatim from work_order.reference

## Execution Checklist
1. Write section 'a' with position and start_date from reference
2. Write section 'b' with contact_name and contact_email from reference
3. If cohort_training is true:
   - Write section 'c' with training_session and training_date
   - Write section 'f' with access_slot
4. If company_equipment is true:
   - Write section 'd' with handover_method and handover_date
5. Validate all fields match reference data exactly
6. Submit when all required sections are included once

## Cautions
- Duplicate sections result in zero credit
- Missing required sections result in zero credit
- Field values must match reference data exactly
- Only include sections based on the company's fixed policy (up to two attribute checks per section)

Current observations and environment feedback always override this skill.