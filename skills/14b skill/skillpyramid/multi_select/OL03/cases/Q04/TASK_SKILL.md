# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding Letter Preparation for OL03 company based on employee attributes and reference data

## Possible Strategies
1. Evaluate flags (cohort_training, company_equipment, etc.) against policy rules
2. Select required sections from catalog based on flag combinations
3. Populate fields using reference data from work_order
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Section a (position/start date) is always required (from multi-select-ol03-r02)
- Section b (contact info) is always required (from multi-select-ol03-r02)
- Section c (training details) is required when cohort_training is true (from multi-select-ol03-r02)
- Section d (handover method/date) is required when company_equipment is true (from multi-select-ol03-r09)
- Section e (relocation) is required only when cross_city_move OR support_requested is true (from multi-select-ol03-r02)
- Section f (access slot) is required when normally_remote is true (from multi-select-ol03-r02)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If cohort_training is true, write section c with training_session and training_date
4. If company_equipment is true, write section d with handover_method and handover_date
5. Verify no extra sections are included (e.g., section e/f when conditions not met)
6. Submit when all required sections are correctly included

## Cautions
- Must copy field values directly from reference data
- Avoid including sections when their conditions are not met (e.g., section e when cross_city_move/support_requested are false)
- Do not include duplicate sections
- Submit only when all required sections are present with correct values

Current observations and environment feedback always override this skill.