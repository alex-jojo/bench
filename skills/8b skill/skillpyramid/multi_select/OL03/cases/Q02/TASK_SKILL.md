# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always include section "a" (Appointment) through mandatory policy
2. Add section "c" (Training schedule) when cohort_training is true
3. Exclude other sections as their conditions are not met

## Retrieved Lessons
- Mandatory "a" section from appointment-requirement
- "c" required for cohort training
- Other sections depend on specific attribute values that are false in this case

## Execution Checklist
- Add section "a" (Appointment) - always required
- Add section "c" (Training schedule) - cohort_training is true
- Do not add sections "b", "d", "e", or "f" as their conditions are not met

## Cautions
- Do not assume section requirements beyond explicit policy conditions
- Ensure no duplicates or omissions in the final draft
- The appointment section is always required regardless of other factors

Current observations and environment feedback always override this skill.