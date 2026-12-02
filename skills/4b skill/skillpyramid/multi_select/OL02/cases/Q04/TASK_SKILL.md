# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data.

## Possible Strategies
1. Identify always-required sections (a, b) and conditional sections (c, d, e, f) based on attributes
2. Verify section inclusion against fixed policy rules
3. Use reference data to populate section fields
4. Ensure no duplicate or unnecessary sections are added

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include section c (training_session, training_date) when cohort_training is true
- Include section e (relocation_contact, relocation_deadline) when cross_city_move is true or support_requested is true
- Include section f (access_slot) when normally_remote is true

## Execution Checklist
1. **Write Section a**:
   - Section ID: a
   - Fields: position="Project Analyst", start_date="2027-02-01"

2. **Write Section b**:
   - Section ID: b
   - Fields: contact_name="Alex Reed", contact_email="alex.reed@example.org"

3. **Write Section c**:
   - Section ID: c
   - Fields: training_session="TR-7317", training_date="2027-02-04"

4. **Submit**:
   - Call submit() when all required sections are correctly added

## Cautions
- Only include sections required by attributes (cohort_training, cross_city_move, support_requested, normally_remote)
- Verify all section fields match reference data exactly
- Do not include section d (handover) when cross_city_move is false
- Do not include section e (relocation) when cross_city_move is false and support_requested is false
- Do not include section f (access_slot) when normally_remote is false
- Ensure no section is included more than once
- Current observations and environment feedback always override this skill