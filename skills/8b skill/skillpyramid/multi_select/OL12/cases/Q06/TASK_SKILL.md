# Onboarding Remote Employee Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for remote employees based on policy rules and fact dependencies, prioritizing mandatory appointment inclusion.

## Possible Strategies
1. Confirm mandatory appointment section (a) through policy rules
2. Evaluate remote access requirements (f) based on normally_remote flag
3. Exclude conditional sections not triggered by current facts

## Retrieved Lessons
- From multi-select-ol12-r12: Mandatory appointment (a) must be included
- From multi-select-ol12-r05: Remote access (f) required when normally_remote = true
- From multi-select-ol12-r08: Conditional sections x and y are excluded as untested

## Execution Checklist
- Add section 'a' (Appointment) - mandatory for all onboarding workflows
- Add section 'f' (Remote access) - required when normally_remote = true
- Exclude sections b, c, d, e, x, y - no triggering conditions met
- Verify no duplicates or missing sections before submission

## Cautions
- Do not assume requirements based on section names
- Strictly follow policy dependencies rather than default assumptions
- Ensure no untested sections (x, y) are included

Current observations and environment feedback always override this skill.