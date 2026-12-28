# Onboarding Sections Selection for OL08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check each section's dependency on the provided facts.
2. Prioritize sections directly tied to cohort training and company equipment.
3. Exclude sections not required by current attributes.

## Retrieved Lessons
- **multi-select-ol08-r15**: Excludes appointment (a) and referral award (y) when not required.
- **multi-select-ol08-r20**: Maps employee facts to onboarding sections.

## Execution Checklist
- **cohort_training = true**: Add "Training schedule" (c).
- **company_equipment = true**: Add "Equipment handover" (d).
- **support_requested = false**: Do not add "Relocation support" (e).
- **normally_remote = false**: Do not add "Remote access" (f).
- **cross_city_move = false**: Do not add "Relocation support" (e).
- **No fact for a, b, x, y**: Do not add these sections.

## Cautions
- Avoid assuming sections are required based on names alone; follow policy guidelines strictly.
- Ensure sections are directly tied to the provided facts.
- Current observations and environment feedback always override this skill.