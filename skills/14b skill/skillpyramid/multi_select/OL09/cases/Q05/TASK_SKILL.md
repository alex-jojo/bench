# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by selecting required sections based on employee attributes and populating fields from reference data.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) when cohort_training is true
3. Include section f (access slot) when normally_remote is true
4. Exclude sections related to equipment (d), relocation (e), or referral codes (x) when their conditions are unmet

## Retrieved Lessons
- From multi-select-ol09-r08: Section c is conditionally required based on cohort_training status
- From multi-select-ol09-r15: Sections a, b, c, and f are required when cohort_training and normally_remote are true
- From multi-select-ol09-r14: Sections a and b are universally required regardless of attributes

## Execution Checklist
1. Verify always-required sections a and b are included with position/start_date and contact details
2. Check if cohort_training is true to include section c with training_session and training_date
3. Confirm normally_remote is true to include section f with access_slot
4. Exclude sections d, e, and x as company_equipment, cross_city_move, and support_requested are all false
5. Use write_section for each required section with exact field values from reference data
6. Submit draft when all required sections are correctly included

## Cautions
- Never include sections for unmet conditions (e.g., no equipment sections when company_equipment is false)
- Ensure field values exactly match reference data (e.g., training_session: "TR-4803")
- Avoid duplicate sections - each required section must be written exactly once
- Submit only when all required sections are complete and correct

Current observations and environment feedback always override this skill.