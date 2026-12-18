# Onboarding Section Selector for OL02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city moves and relocation support requests by evaluating attributes against policy rules.

## Possible Strategies
1. **Mandatory Sections**: Add "a" (Appointment) and "f" (Remote Access) for cross-city moves.
2. **Training Requirement**: Add "c" (Training Schedule) if cohort training is required.
3. **Relocation Support**: Add "e" (Relocation Support) when support is requested and equipment is not issued.
4. **Fixed Inclusions**: Avoid "b" (Onboarding Contact) unless explicitly required by policy.

## Retrieved Lessons
- **multi-select-ol02-r03**: Relocation support ("e") is required when `support_requested = true` and `company_equipment = false`.
- **multi-select-ol02-r02**: "a" and "f" are mandatory for cross-city moves or remote work.
- **multi-select-ol02-r07**: "c" is required when `cohort_training = true`.

## Execution Checklist
1. **Add "a"** (Appointment) because `cross_city_move = true`.
2. **Add "f"** (Remote Access) because `cross_city_move = true`.
3. **Add "c"** (Training Schedule) because `cohort_training = true`.
4. **Add "e"** (Relocation Support) because `support_requested = true` and `company_equipment = false`.

## Cautions
- Do not include "b" (Onboarding Contact) unless explicitly required by policy.
- Avoid adding "d" (Equipment Handover) when `company_equipment = false`.
- Exclude "x" (Referral Award) and "y" (Anniversary Benefit) unless policy mandates them.

Current observations and environment feedback always override this skill.