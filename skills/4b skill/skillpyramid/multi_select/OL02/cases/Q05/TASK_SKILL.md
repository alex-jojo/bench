# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the correct onboarding letter sections based on employee attributes and work order data

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract field values from work order reference data
3. Use write_section tool to add sections to draft
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include section c (training_session, training_date) when cohort_training is true
- Include section f (access_slot) when normally_remote is true
- Exclude sections d, e, g, x based on attribute values

## Execution Checklist
1. Check cohort_training is true → include section c
2. Check normally_remote is true → include section f
3. Write section a with position and start_date
4. Write section b with contact_name and contact_email
5. Write section c with training_session and training_date
6. Write section f with access_slot
7. Submit when all required sections are correctly included

## Cautions
- Only include sections when required by attributes
- Use exact field values from reference data
- Avoid duplicate sections
- Do not include section e when cross_city_move and support_requested are both false
- Ensure section fields match reference data
- Only submit when all required sections are correctly included