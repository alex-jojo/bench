# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cross-city move, training, remote work) and policy rules.

## Possible Strategies
1. Identify always-required sections (a, b)
2. Include conditional sections based on attribute values
3. Verify section fields match reference data
4. Ensure no section is duplicated

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include section d (handover_method, handover_date) when cross_city_move is true
- Include section e (relocation_contact, relocation_deadline) when cross_city_move is true
- Exclude section c (training) when cohort_training is false
- Exclude section f (access_slot) when normally_remote is false

## Execution Checklist
1. Write section a with fields: position="Project Analyst", start_date="2027-02-22"
2. Write section b with fields: contact_name="Robin Hale", contact_email="robin.hale@example.org"
3. Write section d with fields: handover_method="desk pickup", handover_date="2027-02-19"
4. Write section e with fields: relocation_contact="Chris Lane", relocation_deadline="2027-03-01"
5. Submit the draft when all required sections are correctly included

## Cautions
- Verify all section fields match reference data
- Avoid duplicating sections
- Do not include section g (benefit_name) when cross_city_move is true
- Only include section x (referral_code) if explicitly requested
- Check that section e is only included when cross_city_move is true
- Ensure section fields are exactly as in the reference data