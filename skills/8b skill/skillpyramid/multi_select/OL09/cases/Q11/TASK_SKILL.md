# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy rules.

## Possible Strategies
1. Always add "a" (Appointment) as the foundational step
2. Add "x" (Referral award) and "y" (Anniversary benefit) when cross_city_move and normally_remote are both true
3. Add "d" (Equipment handover) when company_equipment is true

## Retrieved Lessons
- From multi-select-ol09-r06: When cross_city_move and normally_remote are true, add "a", "x", and "y"
- From conditional-section-addition-based-on-employee-attributes: Add "a" always, and "d" when company_equipment is true

## Execution Checklist
- Add section "a" (Appointment) as the foundational step
- If cross_city_move is true and normally_remote is true: add "x" (Referral award) and "y" (Anniversary benefit)
- If company_equipment is true: add "d" (Equipment handover)

## Cautions
- "e" (Relocation support) is excluded when support_requested is false
- "c" (Training schedule) and "f" (Remote access) are not required in this scenario
- Ensure no duplicates and submit only when all required sections are added

Current observations and environment feedback always override this skill.