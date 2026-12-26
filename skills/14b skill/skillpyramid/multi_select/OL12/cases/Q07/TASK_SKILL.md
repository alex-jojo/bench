# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy

## Possible Strategies
Evaluate each catalog entry against the five facts using policy rules to determine required sections. Focus on cross-city move implications and policy-defined dependencies.

## Retrieved Lessons
- From multi-select-ol12-r17: Cross-city move (true) triggers sections x (Referral award) and y (Anniversary benefit) even without explicit support requests
- From multi-select-ol12-r09: Relocation support (e) is required when support_requested is true, but not when false
- From multi-select-ol12-r03: Training schedule (c) and equipment handover (d) are conditionally required based on cohort_training and company_equipment status

## Execution Checklist
1. Parse work_order.flags for employee facts
2. Evaluate each section against policy rules:
   - **a (Appointment)**: Always required for new hires
   - **e (Relocation support)**: Required only if support_requested = true
   - **x (Referral award)**: Required if cross_city_move = true (per successful trajectory R17)
   - **y (Anniversary benefit)**: Required if cross_city_move = true (per successful trajectory R17)
3. Add required sections one at a time using add_section
4. Submit when all required sections are selected

## Cautions
- Do not assume section requirements based solely on name matching
- Cross-city move (true) may trigger non-obvious sections (x, y) per policy
- Equipment handover (d) is conditionally required based on company_equipment status
- Remote access (f) is required only if normally_remote = true

Current observations and environment feedback always override this skill.