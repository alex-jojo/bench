# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts and company policy using a rule-based engine.

## Possible Strategies
Use the rule-based engine to evaluate employee facts against section requirements, adding only sections explicitly triggered by true facts.

## Retrieved Lessons
- multi-select-ol03-r18: Applies rule-based section selection for support-requested employees, emphasizing that section **a (Appointment)** is required by policy.
- multi-select-ol03-r04: Selects onboarding sections for cross-city relocation with support request, but this scenario doesn't apply since `cross_city_move = false`.
- multi-select-ol03-r15: Onboarding Section Selection for Cross-City Relocation with Support Requests, but again, `cross_city_move = false` here.

## Execution Checklist
1. Confirm the current employee facts: `support_requested = true`, `cross_city_move = false`, `company_equipment = false`, `normally_remote = false`, `cohort_training = false`.
2. Use the rule-based engine to determine required sections based on these facts.
3. Add only sections explicitly required by the rule engine:
   - Section **a (Appointment)** is always required by policy.
   - Section **e (Relocation support)** is not required since `cross_city_move = false`.
   - No other sections are triggered by the current facts.
4. Submit the draft containing only section **a**.

## Cautions
- Do not assume sections based on name matching (e.g., "relocation" in section e) without explicit policy justification.
- Only include sections explicitly required by the rule engine.
- Always verify against the five defined employee facts to avoid adding unneeded sections.

Current observations and environment feedback always override this skill.