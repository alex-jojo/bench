# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by mapping employee attributes to policy rules through explicit factual conditions

## Possible Strategies
Evaluate each catalog entry against factual conditions using explicit policy rules, adding sections that match required criteria

## Retrieved Lessons
- fact-driven-section-selection-policy: Provides framework for factual condition evaluation
- factual-condition-driven-section-selection-policy: Reinforces explicit dependency checks
- multi-select-ol02-r13: Demonstrates attribute-based selection logic

## Execution Checklist
1. Always add "a" (Appointment) for all onboarding
2. Add "c" (Training schedule) if cohort_training = true
3. Add "e" (Relocation support) if support_requested = true AND cross_city_move = true
4. Exclude "d" (Equipment handover) when company_equipment = false
5. Exclude "f" (Remote access) when normally_remote = false
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy
7. Verify against policy to avoid assumptions based on section names

## Cautions
Avoid assuming section requirements based on name similarity; strictly follow policy dependencies. Verify each entry independently even if multiple facts appear relevant. Do not add sections without explicit policy justification. 

Current observations and environment feedback always override this skill.