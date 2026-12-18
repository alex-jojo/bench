# Onboarding Section Selection Without Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections when all flags are false, following default policies and catalog entry requirements.

## Possible Strategies
1. Always include mandatory appointment section "a" via appointment-required skill
2. Exclude all conditional sections since no flags are active
3. Verify no sections depend on false flags through policy guidelines

## Retrieved Lessons
- onboarding-mandatory-appointment: Always include section "a" (Appointment) for new hires
- onboarding-section-selection-with-appointment: Conditional sections depend on specific attribute values
- onboarding-section-selection-r12: Mandatory appointment is required in all workflows

## Execution Checklist
1. Add section "a" (Appointment) using appointment-required skill
2. Verify no other sections are added since all flags are false
3. Submit when draft contains exactly section "a"

## Cautions
- Assumes no flags are active; adjust if flags change
- No sections depend on false flags
- Mandatory appointment is always required

Current observations and environment feedback always override this skill.