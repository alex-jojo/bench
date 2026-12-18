# Onboarding Section Selection OL09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections when cross_city_move is true, following policy rules and catalog entries.

## Possible Strategies
Use the cross_city_move flag as the primary trigger, cross-referencing policy rules for secondary dependencies.

## Retrieved Lessons
- Always include "a" (Appointment) as the foundational step
- Exclude "e" (Relocation support) when support_requested is false
- Avoid adding sections not explicitly required by policy

## Execution Checklist
1. Add section "a" (Appointment) - mandatory for all onboarding
2. Verify no other sections apply based on current flags:
   - cross_city_move = true
   - support_requested = false
   - company_equipment = false
   - normally_remote = false
   - cohort_training = false

## Cautions
- Do not add "e" (Relocation support) without both cross_city_move and support_requested being true
- Avoid adding sections not explicitly required by policy
- Ensure no duplicates are added to the draft

Current observations and environment feedback always override this skill.