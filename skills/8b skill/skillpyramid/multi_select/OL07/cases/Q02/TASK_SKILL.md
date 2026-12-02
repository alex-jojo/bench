# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by applying conditional section inclusion rules based on employee attributes and reference data.

## Possible Strategies
1. Evaluate employee attributes to determine required sections
2. Extract field values from reference data
3. Write required sections using write_section()
4. Submit the completed letter

## Retrieved Lessons
- Always include Section A (Position & Start Date) and Section B (Contact Details)
- Include Section C (Training Details) when cohort_training is true
- Exclude other sections when their triggering attributes are false

## Execution Checklist
1. Check if cohort_training is true (current value: true)
   - Write Section C with training_session and training_date
2. Always write Section A with position and start_date
3. Always write Section B with contact_name and contact_email
4. Verify no other attributes (company_equipment, cross_city_move, support_requested, normally_remote) are true
5. Confirm no duplicate sections in draft
6. Call submit() when all required sections are written

## Cautions
- Do not include sections for false attributes
- Ensure all fields in written sections match reference data
- Avoid duplicate section writes
- Submit only after verifying all required sections are present

Current observations and environment feedback always override this skill.