# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for remote employees with cohort training by applying policy rules to employee attributes.

## Possible Strategies
1. Add "f" (Remote access) when normally_remote = true
2. Add "c" (Training schedule) when cohort_training = true
3. Exclude other sections based on policy rules

## Retrieved Lessons
- appointment-remote-access: Normally remote employees require "f" (Remote access)
- multi-select-ol02-r05: Cohort training requires "c" (Training schedule)

## Execution Checklist
- Check if normally_remote = true → Add "f"
- Check if cohort_training = true → Add "c"
- Ensure no other sections are included

## Cautions
- Do not add "a" (Appointment) since cross_city_move = false
- Avoid adding "e" (Relocation support) since support_requested = false
- Verify each section's applicability against policy

Current observations and environment feedback always override this skill.