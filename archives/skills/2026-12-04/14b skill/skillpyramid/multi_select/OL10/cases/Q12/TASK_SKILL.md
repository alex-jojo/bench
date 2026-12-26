# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by applying conditional inclusion rules to work order flags and reference data fields

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include sections based on flag states:
   - Section c (training details) if cohort_training = true
   - Section d (handover method/date) if company_equipment = true
   - Section e (relocation details) if cross_city_move = true AND support_requested = true
   - Section f (access slot) if normally_remote = true
3. Verify all required fields are populated from reference data

## Retrieved Lessons
- Mandatory sections a and b must be included in all cases
- Section e requires both cross_city_move and support_requested to be true
- Section d is conditionally required when company_equipment = true
- Normally_remote = true triggers section f (access slot)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If cohort_training = true, write section c with training_session and training_date
4. If company_equipment = true, write section d with handover_method and handover_date
5. If cross_city_move = true and support_requested = true, write section e with relocation_contact and relocation_deadline
6. If normally_remote = true, write section f with access_slot from reference
7. Confirm no duplicate sections are present
8. Submit when all required sections are correctly included

## Cautions
- Always verify field values are copied directly from work_order.reference
- Duplicate sections will fail the task even if fields are correct
- Submit must be called only when all required sections are present with correct data
- Section inclusion depends on exact flag combinations (e.g., section e requires both cross_city_move and support_requested)

Current observations and environment feedback always override this skill.