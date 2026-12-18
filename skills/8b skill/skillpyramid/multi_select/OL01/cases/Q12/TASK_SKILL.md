# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees with cross-city moves, remote work, and relocation support requests.

## Possible Strategies
1. Add Appointment (a) for cross-city moves
2. Add Training schedule (c) for cohort training
3. Add Equipment handover (d) for company equipment
4. Add Relocation support (e) for requested support
5. Add Remote access (f) for normally remote status

## Retrieved Lessons
- When cross_city_move and support_requested are true, include appointment (a) and relocation support (e)
- Company equipment (true) requires equipment handover (d)
- Cohort training (true) requires training schedule (c)
- Normally remote (true) requires remote access (f)

## Execution Checklist
1. Add section a (Appointment) - Required for cross-city moves
2. Add section c (Training schedule) - Required for cohort training
3. Add section d (Equipment handover) - Required for company equipment
4. Add section e (Relocation support) - Required for requested support
5. Add section f (Remote access) - Required for normally remote status

## Cautions
- Do not include sections not explicitly required by policy
- Verify each section's conditions independently
- Ensure no duplicates or missing sections

Current observations and environment feedback always override this skill.