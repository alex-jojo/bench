# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion in onboarding letters based on work order flags and reference data fields

## Possible Strategies
Evaluate each catalog section against the company's fixed policy using the five boolean attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion. Write sections with fields from the work order reference data, then submit when all required sections are correctly appended.

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact info) regardless of attributes
- Include section c (training details) if cohort_training is true
- Include section d (handover method/date) if company_equipment is true
- Include section e (relocation details) if cross_city_move or support_requested is true
- Include section f (access slot) if normally_remote is true

## Execution Checklist
1. Verify work order flags: 
   - cohort_training: true
   - company_equipment: true
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Map required sections based on flags:
   - Always include sections a and b
   - Include section c (training details) due to cohort_training=true
   - Include section d (handover method/date) due to company_equipment=true
   - Exclude section e (relocation details) as cross_city_move=false and support_requested=false
   - Exclude section f (access slot) as normally_remote=false

3. Validate reference data fields for each section:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section c: training_session, training_date
   - Section d: handover_method, handover_date

4. Append sections using write_section with exact field values from reference data
5. Submit when all required sections are correctly included

## Cautions
- Must strictly follow the company's section inclusion policy to avoid incorrect section inclusion/exclusion
- Field values must be directly copied from the work order reference data without modification
- Duplicate sections or incorrect field values result in zero credit
- Verify that no sections are included based on untested attribute combinations
- Ensure submit() is called only after all required sections are correctly appended

Current observations and environment feedback always override this skill.