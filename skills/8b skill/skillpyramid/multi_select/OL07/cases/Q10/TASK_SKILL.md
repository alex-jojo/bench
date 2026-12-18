# Onboarding Section Selection for Cross-City Relocation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines required onboarding sections for cross-city relocations with relocation support and training requirements, delegating appointment requirements to a specialized skill.

## Possible Strategies
1. Add section "a" (Appointment) via appointment-required skill when cross_city_move = true
2. Always add section "b" (Onboarding contact) for cross-city moves
3. Add section "c" (Training schedule) when cohort_training = true
4. Add section "e" (Relocation support) when cross_city_move = true and support_requested = true
5. Add section "f" (Remote access) when cohort_training = true despite normally_remote = false

## Retrieved Lessons
- onboarding-cross-city-relocation: Attribute-based selection with delegation
- onboarding-appointment-delegation: Mandatory appointment handling
- onboarding-section-selection-based-on-attributes: Fact-driven selection

## Execution Checklist
- Add section "a" (Appointment) via appointment-required skill
- Add section "b" (Onboarding contact)
- Add section "c" (Training schedule) because cohort_training = true
- Add section "e" (Relocation support) because cross_city_move = true and support_requested = true
- Add section "f" (Remote access) because cohort_training = true

## Cautions
- Avoid assuming section requirements from option names
- Strictly follow policy-based dependencies
- Ensure no duplicates or omissions

Current observations and environment feedback always override this skill.