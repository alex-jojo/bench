# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
1. Evaluate each catalog entry against the five facts using policy-defined dependencies
2. Validate section requirements independently per catalog entry
3. Ensure no duplicate or missing required IDs in final draft

## Retrieved Lessons
- **onboarding-section-policy-logic**: Provides core logic for evaluating facts against policy rules
- **multi-select-ol11-r13**: Shows pattern for handling cross-city move and support requested
- **multi-select-ol11-r16**: Illustrates equipment and training schedule dependencies
- **multi-select-ol11-r02**: Demonstrates explicit requirements for equipment, relocation support, and remote access

## Execution Checklist
- Add **e (Relocation support)** when `support_requested` is true
- Add **d (Equipment handover)** when `company_equipment` is true
- Add **f (Remote access)** when `normally_remote` is true
- Add **c (Training schedule)** when `cohort_training` is true
- Add **a (Appointment)** and **b (Onboarding contact)** as always required per policy
- Exclude **x (Referral award)** and **y (Anniversary benefit)** as unrelated to provided facts

## Cautions
- Avoid assuming section requirements based solely on matching names
- Verify each catalog entry against all five facts independently
- Ensure final draft contains no duplicates and exactly matches required sections

Current observations and environment feedback always override this skill.