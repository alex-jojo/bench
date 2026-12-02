# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by including required sections based on employee attributes and reference data, then submit the completed letter.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Extract field values from reference data
3. Validate section-field relationships against policy rules
4. Submit the completed letter when all requirements are met

## Retrieved Lessons
- Always include Section a (Position & Start Date) and Section b (Contact Name & Email) regardless of attributes
- Conditional sections (c, d, e, f) depend on specific attribute flags being true
- Field values must match reference data exactly
- No section should be included based on more than two attributes
- Duplicate sections are invalid even if the first is correct

## Execution Checklist
1. Verify all attributes are false: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Write Section a with position and start_date from reference data
3. Write Section b with contact_name and contact_email from reference data
4. Confirm no conditional sections are required due to false attributes
5. Validate field values match reference data exactly
6. Call submit() when all required sections are correctly written

## Cautions
- Assumes attribute-flag relationships are correctly defined in policy
- Requires complete reference data for field values
- Does not handle dynamic action spaces
- Field accuracy is critical - even minor errors invalidate the letter
- Duplicate sections (even if correct) result in task failure

Current observations and environment feedback always override this skill.