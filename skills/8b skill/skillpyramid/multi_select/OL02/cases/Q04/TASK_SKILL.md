# Onboarding Section Selection for OL02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections based on employee attributes using policy rules for section dependencies.

## Possible Strategies
1. Add "b" (Onboarding contact) as mandatory for all workflows
2. Add "d" (Equipment handover) when company_equipment is true
3. Add "c" (Training schedule) when cohort_training is true
4. Exclude "a", "f", "e", "x", and "y" based on fact values

## Retrieved Lessons
- From multi-select-ol02-r02: "b", "d", and "c" are conditionally required
- From multi-select-ol02-r09: "b" is always required, "d" is required regardless of equipment status
- From multi-select-ol02-r10: "b" is mandatory, other sections depend on specific conditions

## Execution Checklist
1. Add "b" (Onboarding contact) - always required
2. Add "d" (Equipment handover) - company_equipment is true
3. Add "c" (Training schedule) - cohort_training is true
4. Skip "a" (Appointment) - cross_city_move is false
5. Skip "f" (Remote access) - normally_remote is false
6. Skip "e" (Relocation support) - support_requested is false
7. Skip "x" (Referral award) - not required for new hires
8. Skip "y" (Anniversary benefit) - not required for new hires

## Cautions
- Assumes policy rules align with fact dependencies
- Does not include optional sections like "x" or "y"
- Excludes sections based on false fact values

Current observations and environment feedback always override this skill.