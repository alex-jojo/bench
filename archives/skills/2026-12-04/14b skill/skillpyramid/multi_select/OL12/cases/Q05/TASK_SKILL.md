# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters with conditional section inclusion based on employee attributes

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section c (training details) when cohort_training is true
3. Include section f (access slot) when normally_remote is true
4. Exclude sections related to equipment (d) when company_equipment is false
5. Exclude relocation sections (e) when support_requested is false

## Retrieved Lessons
- From multi-select-ol12-r04: Section f is required when normally_remote is true, using access_slot from reference data
- From multi-select-ol12-r09: Section c must be included when cohort_training is true
- From multi-select-ol12-r11: Sections d and e are conditionally included based on company_equipment and support_requested flags
- From multi-select-ol12-r05: Incorrect field values in any section invalidate the entire letter

## Execution Checklist
1. Write section a with position and start_date from work_order.reference
2. Write section b with contact_name and contact_email from work_order.reference
3. If cohort_training is true, write section c with training_session and training_date from work_order.reference
4. If normally_remote is true, write section f with access_slot from work_order.reference
5. Verify no extra sections are included (e.g., d, e, y)
6. Submit when all required sections are correctly included

## Cautions
- Incorrect field values in any section will invalidate the entire letter
- Duplicate sections or extra sections not required by policy will result in zero credit
- Must strictly follow the company's inclusion policy for section selection
- Section f must use the access_slot from work_order.reference, not future dates

Current observations and environment feedback always override this skill.