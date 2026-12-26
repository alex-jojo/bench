# Onboarding Letter Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by determining required sections based on employee attributes and writing them with correct fields from reference data.

## Possible Strategies
1. Identify mandatory sections (a and b) that are always included
2. Check attribute values to determine conditional sections
3. Write sections with correct field values from reference data
4. Submit the completed letter when all required sections are correctly written

## Retrieved Lessons
- Always include sections 'a' (Position & Start Date) and 'b' (Contact Information) regardless of attributes
- Conditional sections depend on up to two attributes being true
- Use reference data to populate section fields
- Ensure exactly one copy of each required section with correct fields

## Execution Checklist
1. Verify all flags are false (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Write section 'a' with position and start date from reference data
3. Write section 'b' with contact information from reference data
4. Confirm no duplicate sections are written
5. Call submit() when all required sections are correctly written

## Cautions
- Assumes no active flags (all false) as per current observation
- No conditional sections required when all flags are false
- Always include mandatory sections 'a' and 'b'
- Verify fields match reference data before writing

Current observations and environment feedback always override this skill.