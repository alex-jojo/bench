# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on five defined facts and company policy rules

## Possible Strategies
Evaluate each catalog entry against the five defined facts using explicit policy rules. Focus on fact-based selection rather than assumption.

## Retrieved Lessons
- multi-select-ol09-r15: Equipment handover (d) is required when company_equipment is true. Training schedule (c) is required when cohort_training is true. Appointment (a) is required for onboarding tasks like welcome letters.
- multi-select-ol09-r17: Relocation support (e) is required if support_requested is true. Equipment handover (d) is required if company_equipment is true. Appointment (a) and Onboarding contact (b) are always required for new hires.

## Execution Checklist
1. Parse employee profile facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Evaluate each catalog entry against policy rules:
   - Add "d" (Equipment handover) if company_equipment is true
   - Add "c" (Training schedule) if cohort_training is true
   - Add "a" (Appointment) for onboarding tasks like welcome letters
   - Exclude "e" (Relocation support) if support_requested is false
   - Exclude "f" (Remote access) if normally_remote is false
   - Exclude "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to current facts
   - Do not assume "b" (Onboarding contact) is required unless explicitly stated in policy

## Cautions
Do not assume section requirements based on name matching; strictly follow policy rules and fact evaluations. Avoid adding sections without factual alignment (e.g., x, y). Always verify against the five defined facts before inclusion.

Current observations and environment feedback always override this skill.