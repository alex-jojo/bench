# Onboarding Letter Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and work order data, then submitting the complete letter.

## Possible Strategies
1. Reuse foundational sections a and b for all employees
2. Add conditional sections based on attribute values
3. Verify all sections have correct fields from reference data
4. Submit the completed letter

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact details) via reuse
- Add section c (training details) when cohort_training is true
- Add section f (access slot) when normally_remote is true
- Avoid sections d, e, g as their conditions are false
- Ensure no duplicate sections and exact field matching

## Execution Checklist
1. [write_section] "a" with position and start_date fields from reference
2. [write_section] "b" with contact_name and contact_email from reference
3. [write_section] "c" with training_session and training_date (cohort_training is true)
4. [write_section] "f" with access_slot (normally_remote is true)
5. [submit] when all required sections are correctly included

## Cautions
- Verify fields match reference data exactly
- Do not add sections for false attributes (d, e, g)
- Ensure no duplicate sections in draft
- Submit only after all required sections are correctly written

Current observations and environment feedback always override this skill.