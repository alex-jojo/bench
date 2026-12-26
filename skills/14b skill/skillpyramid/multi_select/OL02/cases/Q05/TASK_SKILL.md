# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by mapping employee attributes to policy rules through explicit factual conditions

## Possible Strategies
1. Always include "a" (Appointment) for all onboarding
2. Include "f" (Remote access) if normally_remote = true
3. Include "c" (Training schedule) if cohort_training = true
4. Exclude "e" (Relocation support) when support_requested = false or cross_city_move = false
5. Exclude "d" (Equipment handover) when company_equipment = false
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy

## Retrieved Lessons
- **fact-driven-section-selection-policy**: High-level onboarding section selection based on explicit factual conditions
- **factual-condition-driven-section-selection-policy**: High-level onboarding section selection based on explicit factual conditions
- **multi-select-ol02-r03**: Confirmed that "f" is required when normally_remote = true and "e" is excluded when cross_city_move = false
- **multi-select-ol02-r06**: Confirmed that "e" is required only when support_requested = true and cross_city_move = true
- **multi-select-ol02-r08**: Confirmed that "d" is required only when company_equipment = true
- **multi-select-ol02-r10**: Confirmed that "a" is always required and "c" is required when cohort_training = true

## Execution Checklist
1. **Always add "a" (Appointment)** as it is universally required
2. **Add "f" (Remote access)** if the employee is normally_remote = true
3. **Add "c" (Training schedule)** if the employee is attending cohort training (cohort_training = true)
4. **Exclude "e" (Relocation support)** since support_requested = false or cross_city_move = false
5. **Exclude "d" (Equipment handover)** since company_equipment = false
6. **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** as no facts trigger their inclusion
7. **Submit the draft** containing exactly the required IDs: "a", "c", and "f"

## Cautions
- Do not assume section requirements based on name similarity (e.g., "Relocation support" does not guarantee inclusion if cross_city_move = false)
- Strictly follow company policy rules even if section names suggest relevance
- Each section must be evaluated independently against the five facts

Current observations and environment feedback always override this skill.