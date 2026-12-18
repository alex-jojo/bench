# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always add section "a" (Appointment) as a mandatory requirement
2. Check conditional attributes to determine other required sections
3. Verify no sections apply when all attributes are false

## Retrieved Lessons
- The mandatory "a" section must always be included
- Conditional sections depend on specific attribute values
- No sections should be added without explicit policy justification

## Execution Checklist
- Add section "a" (Appointment) first
- Check all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
- Since all attributes are false, no additional sections apply
- Submit with only the mandatory "a" section

## Cautions
- Do not assume section requirements from names
- All flags being false means only mandatory sections apply
- Ensure no untested sections are added

Current observations and environment feedback always override this skill.