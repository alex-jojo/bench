# Onboarding Letter Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter with required sections based on employee attributes and reference data, ensuring compliance with policy constraints and reference values.

## Possible Strategies
1. Identify required sections based on employee attributes
2. Extract field values from reference data
3. Write sections using the write_section tool
4. Submit the completed letter

## Retrieved Lessons
- Always include sections a (position/start_date) and b (contact details)
- Include section c (training) when cohort_training is true
- Exclude sections d (handover) and e (relocation) when support_requested is false
- Exclude section f (access_slot) when normally_remote is false
- Exclude referral code (x) as it's not required

## Execution Checklist
1. Check employee attributes: cohort_training=true, company_equipment=false, cross_city_move=false, support_requested=false, normally_remote=false
2. Identify required sections: a, b, c
3. Extract field values from reference data:
   - Section a: position="Office Coordinator", start_date="2027-01-18"
   - Section b: contact_name="Casey Moss", contact_email="casey.moss@example.org"
   - Section c: training_session="TR-9687", training_date="2027-01-20"
4. Write sections using write_section tool
5. Submit the completed letter

## Cautions
- Ensure each section is included exactly once
- Verify all field values match reference data exactly
- Exclude sections not mandated by attributes
- Current observations and environment feedback always override this skill