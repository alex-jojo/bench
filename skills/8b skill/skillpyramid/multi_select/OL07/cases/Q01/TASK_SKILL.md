# Onboarding Letter Preparation Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data when no active flags are set.

## Possible Strategies
1. Always include sections A (Position/Start Date) and B (Contact Details) as required by policy
2. Check attribute values to determine conditional section requirements
3. Use reference data to populate section fields
4. Submit the completed letter draft

## Retrieved Lessons
- Sections A and B are always required regardless of attributes
- Conditional sections (C, D, E, F) depend on specific flag combinations
- No flags are active in this scenario (all false)
- Reference data contains required field values for sections A and B

## Execution Checklist
1. Verify all flags are false (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Write section A with position and start_date from reference data
3. Write section B with contact_name and contact_email from reference data
4. Confirm no conditional sections are required (all flags are false)
5. Call submit() to finalize the draft

## Cautions
- No flags are active, so only default sections A and B are required
- Ensure field values from reference data are correctly mapped to section fields
- No additional sections should be included due to inactive flags
- Verify section fields match exactly with reference data values

Current observations and environment feedback always override this skill.