# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
1. Use the five defined employee attributes to evaluate each catalog entry against the company's fixed policy.
2. Check if sections are always applicable, never applicable, or conditionally required based on one or two facts.
3. Follow provisional rules from retrieved skills: 
   - Always include "Appointment" (a) and "Onboarding contact" (b) for all onboarding tasks.
   - Include "Training schedule" (c) when `cohort_training` is true.
   - Include "Remote access" (f) when `normally_remote` is true.
   - Exclude "Equipment handover" (d) when `company_equipment` is false.
   - Exclude "Relocation support" (e) when `support_requested` is false.

## Retrieved Lessons
- **onboarding-section-policy-logic**: Provides the core logic for evaluating sections against policy rules.
- **multi-select-ol11-r01**: Suggests provisional selection workflow for onboarding sections, emphasizing inclusion of a, b, c, f based on facts.
- **multi-select-ol11-r03**: Indicates patterns for conditional section selection, confirming a and b are always required.
- **multi-select-ol11-r06**: Suggests evaluation of employee attributes against section requirements, confirming c and f are conditionally required.
- **multi-select-ol11-r08**: Provides context for handling cohort training and remote work attributes, confirming c and f are required.

## Execution Checklist
1. **Parse the five employee facts** from the work order:
   - `cohort_training` = true
   - `company_equipment` = false
   - `cross_city_move` = false
   - `support_requested` = false
   - `normally_remote` = true

2. **Evaluate each catalog entry**:
   - **a (Appointment)**: Always required (retrieved skill).
   - **b (Onboarding contact)**: Always required (retrieved skill).
   - **c (Training schedule)**: Required because `cohort_training` is true.
   - **d (Equipment handover)**: Not required because `company_equipment` is false.
   - **e (Relocation support)**: Not required because `support_requested` is false.
   - **f (Remote access)**: Required because `normally_remote` is true.
   - **x (Referral award)**, **y (Anniversary benefit)**: Not required (no facts justify inclusion).

3. **Add selected sections** one at a time using `add_section()`:
   - Add `a`, `b`, `c`, `f` in any order.

4. **Submit** when all required sections are selected.

## Cautions
- Do not assume section requirements based on section names alone. Always verify against the policy rules and employee facts.
- Avoid adding sections that are not explicitly required by the policy.
- Ensure no duplicates or missing sections in the final submission.

Current observations and environment feedback always override this skill.