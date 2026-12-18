# Onboarding Cross-City Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for cross-city moves using policy guidelines and employee attributes.

## Possible Strategies
1. Add mandatory Appointment (a) via always-appointment skill
2. Add Training schedule (c) when cross_city_move = true
3. Avoid adding untested sections like x and y
4. Check if relocation support (e) is required despite support_requested = false

## Retrieved Lessons
- Mandatory Appointment (a) is required for all cross-city moves
- Training schedule (c) is required when cross_city_move = true
- Relocation support (e) is only required when support_requested = true and cross_city_move = true
- Onboarding contact (b) is conditionally required but not mandated in this scenario

## Execution Checklist
- Add section "a" (Appointment) - Mandatory for all cross-city moves
- Add section "c" (Training schedule) - Required when cross_city_move = true
- Verify no untested sections (x, y) are included
- Confirm no duplicates or missing sections before submission

## Cautions
- Do not assume requirements based solely on section names
- Verify all sections against policy dependencies
- Avoid adding sections without explicit policy justification
- Mandatory Appointment (a) cannot be excluded under any policy

Current observations and environment feedback always override this skill.