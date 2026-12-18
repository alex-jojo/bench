# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required onboarding sections based on employee attributes and policy rules, ensuring mandatory sections are included and conditional logic is applied correctly.

## Possible Strategies
1. Always include the mandatory "Appointment (a)" section
2. Add "Onboarding contact (b)" for cross-city moves
3. Add "Equipment handover (d)" when company provides equipment
4. Add "Remote access (f)" for remote workers

## Retrieved Lessons
- Mandatory "a" section is always required (appointment-requirement)
- "b" is needed for cross-city moves (multi-select-ol03-r08)
- "d" required when company_equipment is true (onboarding-section-selector)
- "f" required for normally_remote employees (multi-select-ol03-r20)

## Execution Checklist
- Add section "a" (Appointment) first as mandatory
- Add section "b" (Onboarding contact) due to cross_city_move = true
- Add section "d" (Equipment handover) due to company_equipment = true
- Add section "f" (Remote access) due to normally_remote = true
- Submit when all required sections are added

## Cautions
- Do not add sections not explicitly mandated by policy
- Verify conditions against the five facts in work_order
- Avoid assuming requirements based on section names

Current observations and environment feedback always override this skill.