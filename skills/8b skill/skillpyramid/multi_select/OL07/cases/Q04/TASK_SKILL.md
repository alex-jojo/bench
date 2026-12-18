# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using attribute-based rules while reusing the mandatory appointment skill.

## Possible Strategies
1. Always include section "a" (Appointment) via the appointment-required skill
2. Add section "c" (Training schedule) when cohort_training is true
3. Add section "d" (Equipment handover) when company_equipment is true
4. Add section "f" (Remote access) when normally_remote is false and company_equipment is true

## Retrieved Lessons
- Mandatory appointment section "a" must be included via the appointment-required skill
- Section "c" is required when cohort_training is true
- Section "d" is required when company_equipment is true
- Section "f" is required when normally_remote is false and company_equipment is true

## Execution Checklist
- add_section("a") - Mandatory appointment via appointment-required skill
- add_section("c") - Training schedule required for cohort training
- add_section("d") - Equipment handover required for company equipment
- add_section("f") - Remote access required for non-remote workers with company equipment

## Cautions
- Do not assume name-based requirements; verify policy dependencies
- Ensure all sections are added exactly once
- No relocation support section "e" needed as cross_city_move is false
- No anniversary benefit "y" or referral award "x" required for this profile

Current observations and environment feedback always override this skill.