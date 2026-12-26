# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city moves and relocation support requests using policy-driven rules.

## Possible Strategies
Use the section-selection-rule-engine to evaluate employee facts against catalog entries, selecting sections that match policy conditions for cohort training, cross-city moves, and support requests.

## Retrieved Lessons
- multi-select-ol03-r04: Rule engine for cross-city relocation with support requests requires sections a (Appointment), e (Relocation support), and conditionally d (Equipment handover) and c (Training schedule)
- multi-select-ol03-r15: Confirms section e is required when support_requested is true
- multi-select-ol03-r07: Shows section c is needed when cohort_training is true

## Execution Checklist
1. Confirm `cross_city_move = true` and `support_requested = true` from work order
2. Add section **a** (Appointment) as required by policy
3. Add section **e** (Relocation support) due to `support_requested = true`
4. Add section **c** (Training schedule) because `cohort_training = true`
5. Skip section **d** (Equipment handover) since `company_equipment = false`
6. Skip sections **x** and **y** as they are not policy-mandated for this scenario
7. Submit the draft with sections [a, e, c]

## Cautions
- Never assume sections based on names (e.g., "relocation" in section e)
- Only include sections explicitly required by the rule engine
- Always validate against the five defined employee facts

Current observations and environment feedback always override this skill.