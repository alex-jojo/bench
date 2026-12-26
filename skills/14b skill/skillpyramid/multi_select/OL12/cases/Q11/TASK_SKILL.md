# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee profile facts

## Possible Strategies
Map employee facts to catalog entries using explicit policy rules, checking each section independently against factual conditions

## Retrieved Lessons
- multi-select-ol12-r17: Equipment and relocation factors require careful mapping to sections d and e
- multi-select-ol12-r19: Remote work and relocation factors require checking sections f and e
- multi-select-ol12-r20: Equipment and relocation dependencies may require sections d and e

## Execution Checklist
1. Parse employee profile facts:
   - company_equipment: true
   - cross_city_move: true
   - normally_remote: true
   - cohort_training: false (assumed)
   - support_requested: false (assumed)

2. Evaluate each catalog entry against policy rules:
   - **d (Equipment handover)**: Required when company_equipment is true
   - **f (Remote access)**: Required when normally_remote is true
   - **e (Relocation support)**: Not required when support_requested is false (even with cross_city_move = true)
   - **c (Training schedule)**: Not required when cohort_training is false
   - **a (Appointment)**: Not required unless explicitly mandated by policy (not indicated here)
   - **x (Referral award)**, **y (Anniversary benefit)**: No direct policy links to current facts

3. Add matching section IDs to draft:
   - add_section("d") for Equipment handover
   - add_section("f") for Remote access

4. Submit when all required sections are selected

## Cautions
- Do not assume section requirements based solely on name matching
- Strictly follow policy rules that may differ from intuitive expectations
- Avoid adding sections like e (Relocation support) when support_requested is false
- Verify that sections like d (Equipment handover) are included when company_equipment is true

Current observations and environment feedback always override this skill.