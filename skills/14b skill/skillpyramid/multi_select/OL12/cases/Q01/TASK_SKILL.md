# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-step selection of onboarding sections based on conditional logic derived from employee facts and company policy

## Possible Strategies
1. Evaluate each catalog entry against the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Apply policy rules that sections can be required, optional, or excluded based on fact combinations
3. Add valid section IDs one at a time using add_section()
4. Submit when all required IDs are selected

## Retrieved Lessons
- From multi-select-ol12-r17: Section "a" (Appointment) is required when starting a new role, but this must be validated against actual facts
- From multi-select-ol12-r03: Sections like "c" (Training schedule) and "d" (Equipment handover) are required when their corresponding facts are true, but not in this case where all facts are false

## Execution Checklist
1. Check all five facts in the work_order:
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Evaluate each catalog entry:
   - **a (Appointment)**: No explicit policy rule links this to any fact being false. However, r17 suggests it may be required for new roles, but this is not confirmed by facts.
   - **b (Onboarding contact)**: No fact directly links to this section.
   - **c (Training schedule)**: Only required if cohort_training is true (false here).
   - **d (Equipment handover)**: Only required if company_equipment is true (false here).
   - **e (Relocation support)**: Only required if cross_city_move or support_requested is true (both false).
   - **f (Remote access)**: Only required if normally_remote is true (false here).
   - **x (Referral award)**: No fact directly links to this section.
   - **y (Anniversary benefit)**: No fact directly links to this section.

3. Based on the policy that sections should only be added if explicitly required by facts, no sections are applicable in this case.

## Cautions
- Do not assume section requirements based on section names (e.g., "Relocation support" does not automatically mean the employee is relocating)
- Strictly follow policy rules and fact evaluations
- If uncertain about a section's applicability, avoid adding it to prevent task failure

Current observations and environment feedback always override this skill.