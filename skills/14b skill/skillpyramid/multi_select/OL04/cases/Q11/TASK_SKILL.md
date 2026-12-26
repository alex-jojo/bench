# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding workflows based on employee facts

## Possible Strategies
1. Evaluate each catalog entry against the five defined facts
2. Apply explicit policy rules from retrieved skills
3. Add applicable section IDs one at a time

## Retrieved Lessons
- **multi-select-ol04-r15** confirms "a" (Appointment) and "b" (Onboarding contact) are required for all onboarding tasks
- **multi-select-ol04-r05** establishes "d" (Equipment handover) is required when `company_equipment = true`
- **multi-select-ol04-r05** confirms "e" (Relocation support) is required when `cross_city_move = true`
- **multi-select-ol04-r05** indicates "f" (Remote access) is required when `normally_remote = true`

## Execution Checklist
1. **Always include "a" (Appointment)** and **"b" (Onboarding contact)** for any new hire
2. **Add "d" (Equipment handover)** if `company_equipment` is true
3. **Include "e" (Relocation support)** if `cross_city_move` is true
4. **Add "f" (Remote access)** if `normally_remote` is true
5. **Exclude "c" (Training schedule)** as `cohort_training` is false
6. **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** as no relevant facts apply

## Cautions
- Do not assume section requirements based solely on name matches
- Always verify against explicit policy rules, not common expectations
- "c" (Training schedule) may require special testing if policy rules are ambiguous
- "f" (Remote access) inclusion depends on explicit policy link to `normally_remote`

Current observations and environment feedback always override this skill.