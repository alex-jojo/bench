# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections based on employee attributes and policy dependencies.

## Possible Strategies
1. Add mandatory "Appointment" (a) via appointment-onboarding
2. Add "Relocation support" (e) when support_requested is true
3. Add "Referral award" (x) when support_requested is true and cross_city_move is false
4. Add "Equipment handover" (d) when support_requested is true and company_equipment is false

## Retrieved Lessons
- **relocation-support-requirement**: Section e is required when support_requested = true
- **multi-select-ol09-r18**: Section x is required when support_requested = true and cross_city_move = false
- **multi-select-ol09-r20**: Section d is required when support_requested = true and company_equipment = false
- **appointment-onboarding**: Section a is always required for onboarding

## Execution Checklist
1. Add section "a" (Appointment) as the foundational step
2. Add section "e" (Relocation support) because support_requested = true
3. Add section "x" (Referral award) because support_requested = true and cross_city_move = false
4. Add section "d" (Equipment handover) because support_requested = true and company_equipment = false
5. Verify draft contains exactly the required sections with no duplicates

## Cautions
- Assumes policy rules override naming conventions
- Verifies each section's dependency independently
- No exceptions for mandatory "Appointment" (a)
- Avoids adding sections without explicit policy justification

Current observations and environment feedback always override this skill.