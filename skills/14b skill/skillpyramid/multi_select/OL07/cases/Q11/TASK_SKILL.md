# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee attributes and company policy

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, adding only sections that apply based on explicit fact dependencies

## Retrieved Lessons
- multi-select-ol07-r02: Focuses on fact-based selection for onboarding sections (e.g., d when company_equipment is true, f when normally_remote is true)
- multi-select-ol07-r08: Uses employee attributes to determine required sections (e.g., a is always required, f when normally_remote is true)
- multi-select-ol07-r07: Confirms d is required when company_equipment is true, and c/e are conditionally required based on cohort_training/support_requested

## Execution Checklist
1. Parse employee attributes from work order:
   - company_equipment: true
   - cross_city_move: true
   - normally_remote: true
   - support_requested: false
   - cohort_training: false

2. Check each catalog entry against policy rules:
   - **a (Appointment)**: Always required (per r08) despite no explicit fact linkage
   - **d (Equipment handover)**: Required when company_equipment is true (fact: true)
   - **f (Remote access)**: Required when normally_remote is true (fact: true)
   - **e (Relocation support)**: Only required when support_requested is true (fact: false)
   - **c (Training schedule)**: Only required when cohort_training is true (fact: false)
   - **x/y (Referral/Anniversary)**: No explicit fact linkage, excluded per policy

3. Add required section IDs incrementally:
   - Add a (Appointment)
   - Add d (Equipment handover)
   - Add f (Remote access)

4. Submit when all required sections are selected

## Cautions
- Do not assume section requirements based solely on name matches (e.g., "Relocation support" ≠ cross_city_move)
- Always verify against policy rules and facts for new cases
- Conflicting evidence (e.g., a being "always required" vs conditional) requires prioritizing explicit fact dependencies

Current observations and environment feedback always override this skill.