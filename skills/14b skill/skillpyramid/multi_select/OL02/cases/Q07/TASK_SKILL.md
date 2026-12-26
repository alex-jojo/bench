# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for new employees based on explicit factual conditions and company policy rules

## Possible Strategies
Follow the fact-driven selection workflow:
1. Always include "a" (Appointment)
2. Check conditional requirements for other sections
3. Exclude sections not explicitly required by policy

## Retrieved Lessons
- High-level onboarding section selection requires explicit verification of factual conditions rather than assumptions based on section names (fact-driven-section-selection-policy)
- "Appointment" (a) is always required for all onboarding work orders (multi-select-ol02-r03)
- "Relocation support" (e) requires both support_requested and cross_city_move to be true (multi-select-ol02-r03)

## Execution Checklist
1. Add "a" (Appointment) - Always required
2. Check if "f" (Remote access) should be added: Only if normally_remote = true
3. Check if "e" (Relocation support) should be added: Only if support_requested = true AND cross_city_move = true
4. Check if "d" (Equipment handover) should be added: Only if company_equipment = true
5. Check if "c" (Training schedule) should be added: Only if cohort_training = true
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy

## Cautions
- Do not assume section requirements based solely on name matches (e.g., cross_city_move does not automatically require "e")
- Verify all section inclusions against explicit policy rules
- "Appointment" (a) is the only universally required section

Current observations and environment feedback always override this skill.