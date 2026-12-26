# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based selection of required onboarding sections for remote employees using policy-mandated criteria

## Possible Strategies
1. Use rule-based engine to evaluate employee facts against catalog entries
2. Prioritize mandatory sections (a, b) and conditionally add f based on normally_remote status
3. Exclude sections without explicit policy justification

## Retrieved Lessons
- Always include section **b** (Onboarding contact) for new hires
- Section **a** (Appointment) is required by policy
- Section **f** (Remote access) should be included when `normally_remote = true` based on contextual evidence from trajectory R07
- Never assume sections based on name similarity (e.g., "remote" in section f)

## Execution Checklist
1. Confirm employee facts: `normally_remote = true` (from current profile)
2. Add mandatory sections **a** (Appointment) and **b** (Onboarding contact)
3. Add section **f** (Remote access) based on `normally_remote = true` policy linkage
4. Verify no other sections are required (company_equipment, support_requested, cross_city_move, cohort_training all false)
5. Submit the draft with sections [a, b, f]

## Cautions
- Do not add sections based on assumptions about their names or purposes
- Only include sections explicitly mandated by policy rules
- Verify against all five defined employee facts before final submission

Current observations and environment feedback always override this skill.