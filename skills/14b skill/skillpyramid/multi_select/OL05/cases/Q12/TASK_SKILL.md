# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for employee onboarding letters, applying conditional section inclusion rules based on work order flags and reference data.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are required unconditionally.
2. Include section d (handover method/date) when company_equipment or normally_remote is true.
3. Include section e (relocation contact/deadline) when cross_city_move and support_requested are both true.
4. Include section f (access slot) when training_date is specified in reference data.
5. Include section c (training details) when training_session and training_date are present in reference data.

## Retrieved Lessons
- From multi-select-ol05-r07: Section e is triggered by both cross_city_move and support_requested being true.
- From multi-select-ol05-r17: Sections a and b are always required, and section d is required when company_equipment is true.
- From multi-select-ol05-r06: Section f is required when training_date is specified.
- From multi-select-ol05-r08: Sections are included based on presence of required fields in reference data (e.g., training_session and training_date trigger section c).

## Execution Checklist
1. Confirm presence of mandatory fields in reference data:
   - position, start_date (for section a)
   - contact_name, contact_email (for section b)
   - training_session, training_date (for section c)
   - handover_method, handover_date (for section d)
   - relocation_contact, relocation_deadline (for section e)
   - access_slot (for section f)
2. Apply conditional inclusion rules:
   - Include section d if company_equipment or normally_remote is true
   - Include section e if cross_city_move and support_requested are both true
   - Include section f if training_date is present
   - Include section c if training_session and training_date are present
3. Append sections using write_section with exact field values from work_order.reference
4. Submit when all required sections are correctly included with no duplicates

## Cautions
- Never include sections without explicit reference data fields (e.g., no section for company_equipment unless explicitly mapped)
- Avoid assuming flag-based inclusion without corresponding reference data (e.g., benefit_name may not require a section)
- Duplicate sections earn zero credit; ensure each required section is included exactly once
- Incorrect field values in any section invalidate the entire letter

Current observations and environment feedback always override this skill.