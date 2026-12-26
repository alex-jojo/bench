# Onboarding Letter Generator Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters with conditional section inclusion based on employee attributes while ensuring mandatory sections are always included.

## Possible Strategies
1. Use shared section inclusion rules to determine required sections based on employee attributes
2. Always include mandatory sections 'a' (Position/Start Date) and 'b' (Contact Information)
3. Write sections with field values from the work order reference data
4. Validate no duplicate sections are created
5. Submit the letter when all required sections are correctly included

## Retrieved Lessons
- From multi-select-ol02-r02: Mandatory sections 'a' and 'b' are always required regardless of attributes
- From multi-select-ol02-r07: Section inclusion must follow shared rules without modification
- From multi-select-ol02-r03: Ensure exactly one copy of each required section with correct field values

## Execution Checklist
- Check if cross_city_move is true (current observation: true)
- Use shared rules to determine required sections based on attributes
- Write section 'a' with position and start date from reference data
- Write section 'b' with contact information from reference data
- Add additional sections based on attribute combinations (max 2 attributes per section)
- Validate all fields match reference data when included
- Ensure no duplicate sections are written
- Reserve final call to submit() when all required sections are correctly included

## Cautions
- Do not include sections not required by the fixed policy
- Verify field values match the work order reference data
- Avoid duplicate sections even if attributes suggest multiple inclusions
- Always include sections 'a' and 'b' regardless of attribute values
- The letter must contain exactly one copy of every required section with correct fields

Current observations and environment feedback always override this skill.