# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee profile facts

## Possible Strategies
Evaluate each catalog entry against the five facts using company policy rules, adding sections that match required conditions

## Retrieved Lessons
- Always include **a (Appointment)** and **b (Onboarding contact)** as they are mandatory for all new employees (from multi-select-ol07-r15)
- **c (Training schedule)** is required when `cohort_training` is true (from multi-select-ol07-r01 and r15)
- **d (Equipment handover)** is only required when `company_equipment` is true (from multi-select-ol07-r15)
- **e (Relocation support)** is excluded when `support_requested` is false (from multi-select-ol07-r01)
- **f (Remote access)** is only required when `normally_remote` is true (from multi-select-ol07-r15)
- **x (Referral award)** and **y (Anniversary benefit)** are unrelated to the provided facts and are never required (from multi-select-ol07-r15)

## Execution Checklist
1. Add **a (Appointment)** and **b (Onboarding contact)** unconditionally
2. Check if `cohort_training` is true - if yes, add **c (Training schedule)**
3. Check if `company_equipment` is true - if yes, add **d (Equipment handover)**
4. Check if `support_requested` is true - if yes, add **e (Relocation support)**
5. Check if `normally_remote` is true - if yes, add **f (Remote access)**
6. Never add **x** or **y** based on the provided facts
7. Submit when all required sections are added

## Cautions
- Avoid assuming section requirements based on names alone; strictly follow policy rules
- Verify each section's dependency logic independently
- Do not include sections based on semantic matching alone (e.g., "relocation" ≠ `support_requested`)
- A single example cannot establish universal rules; always verify against policy and facts

Current observations and environment feedback always override this skill.