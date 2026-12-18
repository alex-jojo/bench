# Onboarding Section Selection for Cross-City Relocation with Support

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for cross-city relocations with relocation support requests based on employee attributes and policy-driven dependencies.

## Possible Strategies
1. Trigger mandatory appointment section "a" via appointment-required skill due to cross_city_move = true
2. Add relocation support section "e" due to support_requested = true
3. Verify no other sections are required based on policy

## Retrieved Lessons
- onboarding-cross-city-relocation: Cross-city moves require appointment delegation and relocation support
- onboarding-appointment-delegation: Cross-city move mandates section "a"
- onboarding-section-selection-based-on-attributes: Attribute-driven section selection with relocation support

## Execution Checklist
1. Add section "a" (Appointment) using appointment-required skill
2. Add section "e" (Relocation support) due to support_requested = true
3. Verify draft contains exactly sections "a" and "e"

## Cautions
- Avoid adding sections based on names alone; strictly follow policy dependencies
- Ensure mandatory appointment section "a" is added via the appointment-required skill
- No other sections should be added based on the given attributes

Current observations and environment feedback always override this skill.