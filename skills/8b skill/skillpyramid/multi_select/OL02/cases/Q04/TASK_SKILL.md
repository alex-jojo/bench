# Onboarding Letter Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates onboarding letters with conditional section inclusion based on employee attributes, ensuring correct field values from reference data.

## Possible Strategies
1. Identify mandatory sections (a, b) and attribute-dependent sections (c, d)
2. Write sections with exact field values from reference data
3. Validate no duplicates and correct field values
4. Submit when all required sections are properly included

## Retrieved Lessons
- Always include sections a (Position/Start Date) and b (Contact Information)
- Include section c (Training Details) when cohort_training is true
- Include section d (Equipment Provision) when company_equipment is true
- Validate fields match reference data for included sections

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email from reference data
3. Write section c with training_session and training_date from reference data
4. Write section d with equipment_provision status from reference data
5. Submit when all required sections are written with correct fields

## Cautions
- Ensure no duplicate sections are written
- Verify field values match reference data exactly
- Submit only when all required sections are present
- Do not include sections outside defined policy conditions

Current observations and environment feedback always override this skill.