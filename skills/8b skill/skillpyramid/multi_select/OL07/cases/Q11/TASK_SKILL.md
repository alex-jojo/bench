# Onboarding Section Selection for Cross-City Relocation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for cross-city relocations based on employee attributes while delegating appointment management to the appointment-required skill.

## Possible Strategies
1. Trigger mandatory appointment section "a" via appointment-required skill due to cross_city_move = true
2. Always add section "b" (Onboarding contact) for cross-city relocations
3. Add section "d" (Equipment handover) when company_equipment = true
4. Add section "c" (Training schedule) regardless of cohort_training status for cross-city moves
5. Avoid adding relocation support section "e" since support_requested = false

## Retrieved Lessons
- Mandatory appointment "a" is required for cross_city_move = true (from onboarding-appointment-delegation)
- Onboarding contact "b" is always needed for cross-city moves (from onboarding-appointment-delegation)
- Equipment handover "d" is required when company_equipment = true (from onboarding-appointment-delegation)
- Training schedule "c" is always required for cross-city relocations (from onboarding-cross-city-relocation)

## Execution Checklist
- Add section "a" (Appointment) via appointment-required skill
- Add section "b" (Onboarding contact)
- Add section "d" (Equipment handover) since company_equipment = true
- Add section "c" (Training schedule) for cross_city_move = true

## Cautions
- Do not add section "e" (Relocation support) since support_requested = false
- Verify section "a" is added through the appointment-required skill
- Ensure sections "b" and "d" are included based on their conditional requirements
- Training schedule "c" is required regardless of cohort_training status for cross-city moves

Current observations and environment feedback always override this skill.