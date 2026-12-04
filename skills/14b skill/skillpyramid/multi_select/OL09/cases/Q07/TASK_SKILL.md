# Onboarding Section Inclusion Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for employee onboarding letters based on conditional section inclusion rules derived from employee attributes.

## Possible Strategies
1. Evaluate each catalog section against the employee's attributes using the company's fixed policy
2. Prioritize sections explicitly tied to confirmed attributes (e.g., cross_city_move triggers section e)
3. Always include sections a (position/start date) and b (contact details) as they appear required in all observed cases
4. Verify field values directly from work_order.reference data

## Retrieved Lessons
- From multi-select-ol09-r01: When cross_city_move is true, include section e (relocation contact/deadline)
- From multi-select-ol09-r10: Sections a and b are required in all observed cases
- From multi-select-ol09-r14: Section d (handover method/date) is required only when company_equipment is true
- From multi-select-ol09-r15: Section f (access slot) may be required when normally_remote is true

## Execution Checklist
1. Confirm cross_city_move status from work_order.flags
2. Always write_section for:
   - Section a with fields: position, start_date
   - Section b with fields: contact_name, contact_email
3. If cross_city_move is true:
   - Write_section for section e with fields: relocation_contact, relocation_deadline
4. Verify no other attributes (company_equipment, support_requested, etc.) trigger additional sections in this case
5. Submit when all required sections are correctly included

## Cautions
- Avoid adding sections not explicitly triggered by current attributes (e.g., training-related sections when cohort_training is false)
- Ensure field values exactly match work_order.reference data
- Section inclusion depends on complex attribute combinations not fully specified in retrieved skills
- A single example cannot confirm universal rules - always verify against current work order data

Current observations and environment feedback always override this skill.