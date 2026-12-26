# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and submit it correctly.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Write sections with correct field values using reference data
3. Submit the letter when all required sections are correctly written

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact details)
- Section e (relocation details) requires both `cross_city_move: true` and `support_requested: true`
- Section f (access slot) requires `normally_remote: true`
- Section d (handover details) requires `company_equipment: true`
- Section c (training) requires `cohort_training: true`

## Execution Checklist
1. Verify `cross_city_move: true` and `support_requested: false` from work_order flags
2. Write section a with position "Project Analyst" and start date "2027-02-22"
3. Write section b with contact name "Robin Hale" and email "robin.hale@example.org"
4. Confirm no other sections are required based on attribute values
5. Call submit() when all required sections are written

## Cautions
- Do not include sections not triggered by attribute combinations
- Ensure all fields in written sections match reference data exactly
- Avoid duplicate sections
- Submit only after verifying all required sections are present

Current observations and environment feedback always override this skill.