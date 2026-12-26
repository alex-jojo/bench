# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the exact set of required onboarding section IDs based on explicit factual conditions and company policy rules.

## Possible Strategies
Follow the fact-driven selection workflow:
1. Always include "a" (Appointment)
2. Include "f" (Remote access) if normally_remote = true
3. Include "e" (Relocation support) if support_requested = true AND cross_city_move = true
4. Include "d" (Equipment handover) if company_equipment = true
5. Include "c" (Training schedule) if cohort_training = true
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required

## Retrieved Lessons
- From fact-driven-section-selection-policy: Section names do not guarantee inclusion; always verify against factual conditions.
- From multi-select-ol02-r13: "a" is always required, and sections should be added based on explicit policy rules rather than assumptions about their names.
- From multi-select-ol02-r03: "e" requires both support_requested and cross_city_move to be true, and "f" depends on normally_remote being true.

## Execution Checklist
1. Add "a" (Appointment) first as it is always required.
2. Add "f" (Remote access) if normally_remote is true.
3. Add "e" (Relocation support) only if both support_requested and cross_city_move are true.
4. Add "d" (Equipment handover) if company_equipment is true.
5. Add "c" (Training schedule) if cohort_training is true.
6. Verify that no other sections (b, x, y) are added unless explicitly required by policy.

## Cautions
- Do not add sections based on assumptions about their names (e.g., "Relocation support" is not automatically required).
- Always check each catalog entry independently against the five factual conditions.
- Ensure the draft contains exactly the required IDs with no duplicates or omissions.

Current observations and environment feedback always override this skill.