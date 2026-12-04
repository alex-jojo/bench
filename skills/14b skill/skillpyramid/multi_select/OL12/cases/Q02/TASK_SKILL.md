# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters using attribute-driven section inclusion rules

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) if cohort_training is true
3. Evaluate other sections based on attribute combinations (e.g., support_requested, company_equipment, normally_remote)

## Retrieved Lessons
- From multi-select-ol12-r04: Section c (training details) is required when cohort_training is true
- From multi-select-ol12-r05: Sections a and b are universally required
- From multi-select-ol12-r18: Relocation sections are excluded when support_requested is false

## Execution Checklist
1. Write section a with position and start_date from work_order.reference
2. Write section b with contact_name and contact_email from work_order.reference
3. If cohort_training is true, write section c with training_session and training_date from work_order.reference
4. Do not include relocation sections (d/e) when support_requested is false
5. Do not include equipment-related sections (d) when company_equipment is false
6. Do not include access slot section (f) when normally_remote is false

## Cautions
- Strictly follow policy rules for section inclusion
- Avoid adding sections not triggered by current attributes
- Ensure field values are directly copied from work_order.reference
- Verify section f inclusion only when normally_remote is true
- Confirm relocation sections are only added when support_requested is true

Current observations and environment feedback always override this skill.