# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and populating fields from reference data.

## Possible Strategies
1. Evaluate attribute combinations (cohort_training, cross_city_move, support_requested) to determine required sections
2. Always include sections A (Position & Start Date) and B (Contact Details)
3. Conditionally include sections C (Training) when cohort_training is true
4. Include section E (Relocation) when both cross_city_move and support_requested are true
5. Validate all sections have correct field values from reference data
6. Submit the complete letter with exactly one copy of each required section

## Retrieved Lessons
- Section A (Position & Start Date) is always required
- Section B (Contact Details) is required when normally_remote is true (but this employee is not remote)
- Section C (Training) is required when cohort_training is true
- Section E (Relocation) is required when both cross_city_move and support_requested are true
- Sections must be included exactly once with correct field values
- Duplicate sections or incorrect fields invalidate the letter

## Execution Checklist
1. Check employee attributes: cohort_training=true, cross_city_move=true, support_requested=true, normally_remote=false
2. Write section A with position "Design Assistant" and start_date "2027-03-15"
3. Write section B with contact_name "Sam Dale" and contact_email "sam.dale@example.org"
4. Write section C with training_session "TR-5693" and training_date "2027-03-18"
5. Write section E with relocation_contact "Jo Vale" and relocation_deadline "2027-03-22"
6. Submit the draft after verifying all sections have correct fields

## Cautions
- Do not include sections not triggered by attribute combinations
- Ensure field values exactly match reference data strings
- Avoid duplicate sections or missing required sections
- Submit only after validating all sections are correct
- The order of sections does not affect task success

Current observations and environment feedback always override this skill.