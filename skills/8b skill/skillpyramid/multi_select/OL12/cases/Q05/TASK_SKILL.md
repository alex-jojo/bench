# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter with conditionally required sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Identify required sections using attribute-based rules from retrieved skills
2. Extract field values from reference data
3. Write sections using write_section tool
4. Submit the completed letter

## Retrieved Lessons
- Mandatory sections (Position/Start Date, Contact Info) are always included via a shared skill
- Section C (Training) is required when cohort_training is true
- Section F (Benefits) is required when normally_remote is true
- No other sections are required based on current attribute values

## Execution Checklist
1. Verify cohort_training flag is true (current observation: true)
2. Write Section C (Training) with fields:
   - training_session: TR-4803
   - training_date: 2027-02-09
3. Verify normally_remote flag is true (current observation: true)
4. Write Section F (Benefits) with fields:
   - access_slot: 2027-02-08 11:00 UTC
5. Ensure mandatory sections (Position/Start Date, Contact Info) are included via reused skill
6. Call submit() when all required sections are correctly written

## Cautions
- Do not include sections for false attributes (cross_city_move, support_requested, company_equipment)
- Verify all fields match reference data exactly
- Avoid duplicate sections
- Reserve one call for submit()

Current observations and environment feedback always override this skill.