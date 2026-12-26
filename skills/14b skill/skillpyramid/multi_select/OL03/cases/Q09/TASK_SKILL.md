# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections for cross-city relocation with support request using a policy-driven rule engine.

## Possible Strategies
1. Confirm `cross_city_move = true` and `support_requested = true` from the work order
2. Apply the rule engine to evaluate employee facts against catalog entries
3. Add qualifying section IDs to the draft sequentially

## Retrieved Lessons
- Rule engine for cross-city relocation with support request (multi-select-ol03-r04): Always include section **a** (Appointment) and **e** (Relocation support) when both relocation and support conditions are true
- Onboarding section selection for cross-city with support (multi-select-ol03-r15): Section **e** (Relocation support) is mandatory, while sections **a** (Appointment) is required by policy

## Execution Checklist
1. Verify `cross_city_move = true` and `support_requested = true` from the work order
2. Add section **a** (Appointment) as required by policy
3. Add section **e** (Relocation support) due to `support_requested = true`
4. Do not include sections **d**, **c**, **f**, **x**, or **y** as none of their conditions are met (company_equipment = false, cohort_training = false, normally_remote = false)
5. Submit when all required sections are included

## Cautions
- Never assume sections based on names (e.g., "relocation" in section e)
- Only include sections explicitly required by the rule engine
- Always validate against the five defined employee facts

Current observations and environment feedback always override this skill.