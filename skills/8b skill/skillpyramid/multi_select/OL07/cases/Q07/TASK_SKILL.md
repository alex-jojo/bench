# Onboarding Section Selection for Cross-City Move

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for cross-city relocations by evaluating employee attributes against catalog entries, delegating appointment requirements to specialized skills.

## Possible Strategies
1. Trigger mandatory appointment section "a" via appointment-required skill for cross-city moves
2. Always add "b" (Onboarding contact) for cross-city relocations
3. Add "c" (Training schedule) regardless of cohort_training status for cross-city moves
4. Conditionally add "d" (Equipment handover) if company_equipment is true
5. Avoid adding "e" (Relocation support) since support_requested is false
6. Exclude "f", "x", and "y" as they don't apply to this scenario

## Retrieved Lessons
- Mandatory appointment "a" required for cross-city moves (from onboarding-appointment-delegation)
- Always include "b" for cross-city relocations (from onboarding-cross-city-relocation)
- Add "c" training schedule for all cross-city moves (from onboarding-section-selection-based-on-attributes)
- Equipment handover "d" depends on company_equipment attribute (from onboarding-appointment-delegation)

## Execution Checklist
- [ ] Verify cross_city_move = true
- [ ] Add section "a" (Appointment) via appointment-required skill
- [ ] Add section "b" (Onboarding contact)
- [ ] Add section "c" (Training schedule)
- [ ] Check if company_equipment = true (currently false)
- [ ] Do not add "d", "e", "f", "x", or "y"
- [ ] Confirm no duplicates
- [ ] Submit when all required sections are added

## Cautions
- Assumes cross-city moves require mandatory appointment unless policy specifies otherwise
- Relocation support "e" is excluded since support_requested = false
- Training schedule "c" is required even if cohort_training = false for cross-city moves
- Equipment handover "d" is not needed when company_equipment = false

Current observations and environment feedback always override this skill.