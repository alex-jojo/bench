# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, ensuring correct field values from reference data and proper section inclusion according to company policy.

## Possible Strategies
1. Analyze employee attributes (cross_city_move, support_requested, cohort_training) to determine required sections
2. Always include sections a (Position/Start Date) and b (Contact Information) as mandatory
3. Add relocation section c when cross_city_move and support_requested are true
4. Add training section d when cohort_training is true
5. Write sections with exact field values from reference data
6. Submit after verifying all required sections are present with correct fields

## Retrieved Lessons
- Always include sections a and b regardless of attributes (from multi-select-ol02-r02)
- Use attribute combinations to determine additional sections (from multi-select-ol02-r04)
- Validate fields match reference data exactly (from multi-select-ol02-r07)
- Ensure no duplicate sections are written (from multi-select-ol02-r03)

## Execution Checklist
1. Check current attributes: cross_city_move=true, support_requested=true, cohort_training=true
2. Write section a with position and start date from reference data
3. Write section b with contact name/email from reference data
4. Write section c with relocation contact/deadline when cross_city_move and support_requested are true
5. Write section d with training session/date when cohort_training is true
6. Verify all sections have correct field values matching reference data
7. Ensure exactly one copy of each required section exists
8. Call submit() when all required sections are correctly written

## Cautions
- Do not include sections outside defined policy conditions
- Avoid duplicate sections even if attributes suggest multiple inclusions
- Verify field values match reference data exactly before writing
- Reserve one call for submit() after all sections are validated
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.