# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-multi-select task to identify required onboarding sections based on employee profile flags

## Possible Strategies
Evaluate each catalog entry against the five defined facts using policy rules, prioritizing sections explicitly tied to true flags while avoiding assumptions based on section names.

## Retrieved Lessons
- Always include **a (Appointment)** and **b (Onboarding contact)** as they were consistently rewarded in multiple trajectories regardless of conditions
- **e (Relocation support)** is conditionally required only when `support_requested = true` (not applicable here)
- **c (Training schedule)** may be required regardless of `cohort_training` status but this remains unconfirmed
- **x (Referral award)** and **y (Anniversary benefit)** were included in some trajectories without clear fact linkage, suggesting they may be policy-mandated defaults

## Execution Checklist
1. Always add **a (Appointment)** and **b (Onboarding contact)** first
2. Check if **e (Relocation support)** is needed: only if `support_requested = true` (not applicable here)
3. Check if **c (Training schedule)** is needed: policy unclear, but some evidence suggests it may be required
4. Exclude **d (Equipment handover)** since `company_equipment = false`
5. Exclude **f (Remote access)** since `normally_remote = false`
6. Avoid **x (Referral award)** and **y (Anniversary benefit)** unless explicitly required by policy (not evident here)

## Cautions
- Do not assume section requirements based on section names (e.g., "Relocation support" ≠ `cross_city_move`)
- Avoid adding sections like **x** and **y** unless policy explicitly mandates them
- Verify all inclusions against the five defined facts and policy rules

Current observations and environment feedback always override this skill.