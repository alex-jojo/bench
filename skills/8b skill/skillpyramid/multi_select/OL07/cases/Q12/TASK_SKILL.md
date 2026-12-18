# Onboarding Section Selection Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines required onboarding sections for new hires based on employee attributes while reusing mandatory appointment skill for cross-city moves.

## Possible Strategies
1. Delegate mandatory appointment section "a" via appointment-required skill when cross_city_move = true
2. Always include section "b" (Onboarding contact)
3. Add section "c" (Training schedule) due to cross_city_move being true
4. Add section "d" (Equipment handover) because support_requested = true
5. Add section "e" (Relocation support) due to cross_city_move and support_requested both being true

## Retrieved Lessons
- Mandatory appointment section "a" must be added via appointment-required skill for cross-city moves
- Section "b" (Onboarding contact) is always required
- Section "c" (Training schedule) is required for cross-city relocations
- Section "d" (Equipment handover) is required when support_requested = true
- Section "e" (Relocation support) is required when both cross_city_move and support_requested are true

## Execution Checklist
- add_section("a") - Mandatory appointment via appointment-required skill
- add_section("b") - Onboarding contact
- add_section("c") - Training schedule (required for cross-city moves)
- add_section("d") - Equipment handover (required due to support_requested = true)
- add_section("e") - Relocation support (required for cross-city moves with support request)

## Cautions
- Ensure no duplicate sections are added
- Verify all sections align with current observation flags
- Submit only when all required sections are added exactly once

Current observations and environment feedback always override this skill.