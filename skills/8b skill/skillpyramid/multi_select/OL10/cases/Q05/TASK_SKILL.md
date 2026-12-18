# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the required section IDs for an onboarding work order based on employee attributes and company policies.

## Possible Strategies
1. Always include "Appointment" (a) for onboarding workflows
2. Include "Training schedule" (c) when cohort_training is true
3. Exclude "Relocation support" (e) when cross_city_move is false and support_requested is false
4. Avoid "Remote access" (f) when normally_remote is true
5. Exclude "Referral award" (x) and "Anniversary benefit" (y) unless explicitly tied to policy

## Retrieved Lessons
- From multi-select-ol10-r20: Include "Training schedule" (c) when cohort_training is true
- From multi-select-ol10-r05: Always include "Appointment" (a) for onboarding
- From multi-select-ol10-r10: Exclude "Relocation support" (e) when cross_city_move is false
- From multi-select-ol10-r06: Avoid "Remote access" (f) when normally_remote is true
- From multi-select-ol10-r02: Exclude "Referral award" (x) and "Anniversary benefit" (y) without explicit policy linkage

## Execution Checklist
1. Check if cohort_training is true → Add "Training schedule" (c)
2. Verify normally_remote is true → Skip "Remote access" (f)
3. Confirm cross_city_move is false and support_requested is false → Skip "Relocation support" (e)
4. Always add "Appointment" (a) for onboarding
5. Exclude "Referral award" (x) and "Anniversary benefit" (y) as no policy linkage exists

## Cautions
- Policy may override direct attribute matches
- Verify all dependencies before selection
- Avoid adding sections without explicit policy linkage
- Always confirm required sections match the current work order facts

Current observations and environment feedback always override this skill.