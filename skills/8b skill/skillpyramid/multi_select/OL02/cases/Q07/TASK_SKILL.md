# Onboarding Section Selection for Cross-City Moves

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees with cross-city move attributes using policy-based decision points.

## Possible Strategies
1. Always add "b" (Onboarding contact) as a mandatory section
2. Add "a" (Appointment) when cross_city_move is true
3. Include "x" (Referral award) and "y" (Anniversary benefit) as standard onboarding perks
4. Exclude "e" (Relocation support) when support_requested is false despite cross_city_move being true

## Retrieved Lessons
- From multi-select-ol02-r09: "b", "x", and "y" are always included
- From multi-select-ol02-r07: "a" is required for cross_city_move
- From multi-select-ol02-r03: "e" is only added when support_requested is true

## Execution Checklist
- [ ] Add "b" (Onboarding contact) - mandatory for all workflows
- [ ] Add "a" (Appointment) - required for cross_city_move = true
- [ ] Add "x" (Referral award) - standard onboarding perk
- [ ] Add "y" (Anniversary benefit) - standard onboarding perk
- [ ] Do not add "e" (Relocation support) - support_requested = false

## Cautions
- Assumes cross_city_move does not automatically require relocation support without explicit request
- Verifies section dependencies against policy rules
- Excludes "e" despite cross_city_move due to support_requested = false

Current observations and environment feedback always override this skill.