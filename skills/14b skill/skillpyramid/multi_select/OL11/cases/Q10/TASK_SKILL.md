# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
1. **Parse employee attributes** from the work order (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. **Evaluate each catalog section** against policy rules:
   - **a (Appointment)** and **b (Onboarding contact)** are always required.
   - **e (Relocation support)** is required when `support_requested = true`.
   - **c (Training schedule)** is required when `cohort_training = true`.
   - **d (Equipment handover)** is excluded when `company_equipment = false`.
   - **f (Remote access)** is excluded when `normally_remote = false`.
   - **x (Referral award)** and **y (Anniversary benefit)** are never required based on the provided facts.
3. **Submit the draft** containing only the required sections, ensuring no duplicates or omissions.

## Retrieved Lessons
- **onboarding-section-policy-logic** provides the framework for evaluating sections against policy rules.
- **multi-select-ol11-r08** indicates that `support_requested` and `cross_city_move` are key factors for section `e`.
- **multi-select-ol11-r13** suggests that `cohort_training` and `relocation support` are connected, and that `a` and `b` are always required.

## Execution Checklist
1. **Confirm always-required sections**: Add `a` (Appointment) and `b` (Onboarding contact) to the draft.
2. **Check for `support_requested = true`**: If true, add `e` (Relocation support).
3. **Check for `cohort_training = true`**: If true, add `c` (Training schedule).
4. **Exclude `d` (Equipment handover)** if `company_equipment = false`.
5. **Exclude `f` (Remote access)** if `normally_remote = false`.
6. **Exclude `x` (Referral award)** and `y` (Anniversary benefit)** as they are not tied to any facts in this scenario.
7. **Submit the draft** once all required sections are added.

## Cautions
- Do not assume section requirements based on names alone; must strictly follow policy rules.
- Verify each section's conditions independently.
- Avoid adding sections that are explicitly excluded by policy.
- Ensure the draft contains exactly the required section IDs based on policy evaluation of employee attributes.

Current observations and environment feedback always override this skill.