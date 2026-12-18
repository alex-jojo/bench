# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees with cross-city moves and relocation support requests by applying policy rules to the provided facts.

## Possible Strategies
1. Add "a" (Appointment) and "f" (Remote Access) when cross_city_move is true (regardless of normally_remote status)
2. Add "e" (Relocation Support) when support_requested is true and company_equipment is false
3. Exclude "b" (Onboarding Contact) as it's not required in this specific scenario
4. Exclude "c" (Training Schedule) since cohort_training is false
5. Exclude "d" (Equipment Handover) since company_equipment is false
6. Exclude "x" (Referral Award) and "y" (Anniversary Benefit) as they are not required for this profile

## Retrieved Lessons
- When cross_city_move is true, "a" and "f" are required (from multi-select-ol02-r03)
- When support_requested is true and company_equipment is false, "e" is required (from multi-select-ol02-r03)
- "b" is not required in this specific scenario (from multi-select-ol02-r08 exclusion logic)

## Execution Checklist
1. Check if cross_city_move is true → Add "a"
2. Check if cross_city_move is true → Add "f"
3. Check if support_requested is true and company_equipment is false → Add "e"
4. Verify no other sections are required based on the facts

## Cautions
- Do not assume "b" is required when cross_city_move is true
- Ensure "e" is only added when support_requested is true and company_equipment is false
- Exclude "c", "d", "x", and "y" as they are not required for this profile

Current observations and environment feedback always override this skill.