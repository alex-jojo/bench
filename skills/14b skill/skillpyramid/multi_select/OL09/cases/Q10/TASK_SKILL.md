# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-step selection of required onboarding sections based on employee profile flags and company policy

## Possible Strategies
Evaluate each catalog entry against the five defined facts using policy rules to determine required sections. Prioritize sections with explicit fact dependencies over assumptions based on section names.

## Retrieved Lessons
- multi-select-ol09-r14: "a" (Appointment) and "b" (Onboarding contact) are always required. "c" (Training schedule) may be required for all roles, but this requires confirmation.
- multi-select-ol09-r15: "c" (Training schedule) is required when `cohort_training` is true. "e" (Relocation support) is required when `support_requested` is true, but may depend on `cross_city_move`.
- multi-select-ol09-r03: "e" (Relocation support) is required when `support_requested` is true, but may be conditional on `cross_city_move`.

## Execution Checklist
1. Always include **a** (Appointment) and **b** (Onboarding contact) as they are universally required
2. Include **c** (Training schedule) when `cohort_training` is true
3. Include **e** (Relocation support) when both `support_requested` is true and `cross_city_move` is true
4. Exclude **d** (Equipment handover) when `company_equipment` is false
5. Exclude **f** (Remote access) when `normally_remote` is false
6. Do not include **x** (Referral award) or **y** (Anniversary benefit) unless explicitly required by policy (not supported by current facts)

## Cautions
- Avoid assuming section requirements based solely on name matches (e.g., "Relocation support" does not automatically imply `support_requested` is true)
- Strictly follow policy rules even when counterintuitive (e.g., "Training schedule" may be required even when `cohort_training` is false)
- Verify conditional dependencies explicitly (e.g., "Relocation support" may require both `support_requested` and `cross_city_move` to be true)

Current observations and environment feedback always override this skill.