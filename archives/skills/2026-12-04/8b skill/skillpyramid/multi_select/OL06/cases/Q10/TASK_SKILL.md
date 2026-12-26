# Onboarding Letter Conditional Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with conditionally required sections based on employee attributes, using reference data from the work order.

## Possible Strategies
1. Always include sections a (Position & Start Date) and b (Contact Information) via core employee details
2. Include section e (Relocation Contact & Deadline) when both cross_city_move and support_requested are true
3. Include section c (Training Details) when cohort_training is true or normally_remote is false
4. Validate all sections against reference data before writing
5. Submit the completed letter after all required sections are written

## Retrieved Lessons
- From multi-select-ol06-r07: Include section e when cross_city_move and support_requested are both true
- From multi-select-ol06-r09: Include section c when cohort_training is true or normally_remote is false
- From multi-select-ol06-r15: Always include sections a and b as core requirements

## Execution Checklist
1. Write section "a" with position and start_date from reference data
2. Write section "b" with contact_name and contact_email from reference data
3. Write section "e" with relocation_contact and relocation_deadline (valid when cross_city_move and support_requested are true)
4. Write section "c" with training_session and training_date (valid when cohort_training is true or normally_remote is false)
5. Submit the letter after all required sections are written with correct fields

## Cautions
- Ensure exact field values match reference data
- Do not include sections without proper attribute triggers
- Avoid duplicate sections in the draft
- Section order does not affect success criteria
- Verify all required fields are present before submission

Current observations and environment feedback always override this skill.