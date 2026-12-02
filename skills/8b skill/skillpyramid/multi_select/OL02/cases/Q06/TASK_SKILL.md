# Onboarding Letter Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates onboarding letters by selecting required sections based on employee attributes and writing them with correct fields from reference data.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Information) as mandatory
2. Evaluate attribute combinations to determine additional required sections
3. Write sections with exact field values from reference data
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Sections a and b are always required (multi-select-ol02-r02)
- Use attribute combinations to determine conditional sections (multi-select-ol02-r04)
- Validate fields match reference data (multi-select-ol02-r06)
- Ensure exactly one copy of each required section (multi-select-ol02-r07)

## Execution Checklist
1. Write section a with position and start date from reference data
2. Write section b with contact information from reference data
3. Check if normally_remote attribute requires additional sections
4. Verify all fields match reference data exactly
5. Submit when all required sections are included

## Cautions
- Do not include sections outside defined policy conditions
- Ensure no duplicate sections are written
- Submit only after all required sections are correctly written
- Current observations always override pre-defined strategies

Current observations and environment feedback always override this skill.