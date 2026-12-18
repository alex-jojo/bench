# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always include section "a" (Appointment) as a mandatory requirement
2. Add section "c" (Training schedule) when cohort_training is true
3. Add section "f" (Remote access) when normally_remote is true
4. Exclude other sections unless explicitly required by policy

## Retrieved Lessons
- Mandatory appointment section "a" must always be included
- Section "c" is required for cohort training
- Section "f" is required for normally remote employees
- Other sections like "b", "d", "e", "x", and "y" are not required under these conditions

## Execution Checklist
- [ ] Add section "a" (Appointment) - mandatory requirement
- [ ] Add section "c" (Training schedule) - cohort_training is true
- [ ] Add section "f" (Remote access) - normally_remote is true
- [ ] Verify no other sections are required based on current attributes

## Cautions
- Do not assume requirements based on section names
- Ensure all sections are explicitly mandated by policy
- Avoid including sections not directly tied to the five facts

Current observations and environment feedback always override this skill.