# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections (ID codes) based on explicit factual conditions from the work order and company policy

## Possible Strategies
1. Always include "a" (Appointment) for all onboarding
2. Evaluate each of the five factual flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
3. Map factual conditions to catalog entries using policy rules:
   - "c" (Training schedule) if cohort_training = true
   - "d" (Equipment handover) if company_equipment = true
   - "e" (Relocation support) if support_requested = true AND cross_city_move = true
   - "f" (Remote access) if normally_remote = true

## Retrieved Lessons
- Always include "a" (Appointment) as it's universally required for onboarding (from multi-select-ol02-r03 and fact-driven-section-selection-policy)
- "c" (Training schedule) is explicitly required when cohort_training = true (from policy rules in fact-driven-section-selection-policy)
- Sections should never be added based on name matching alone - verify against factual conditions (from multi-select-ol02-r06 and policy documentation)

## Execution Checklist
1. Add "a" (Appointment) to draft
2. If cohort_training = true, add "c" (Training schedule)
3. Verify no other sections are required based on current facts:
   - company_equipment = false → exclude "d"
   - support_requested = false OR cross_city_move = false → exclude "e"
   - normally_remote = false → exclude "f"
4. Submit the draft containing exactly ["a", "c"]

## Cautions
- Never assume a section is required based on its name (e.g., "Training schedule" doesn't automatically mean cohort_training is true)
- Only add sections explicitly required by the policy rules
- Verify all factual conditions before adding any section
- Ensure exactly one instance of each required ID in the draft

Current observations and environment feedback always override this skill.