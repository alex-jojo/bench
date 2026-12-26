# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-section-selection for onboarding work orders based on employee facts

## Possible Strategies
1. Parse employee facts from work_order
2. Evaluate each catalog entry against the facts using explicit policy rules
3. Add required section IDs incrementally
4. Submit when all required sections are selected

## Retrieved Lessons
- multi-select-ol04-r15: Keywords "cohort", "normally", "remote", "training" suggest fact-based section mapping
- multi-select-ol04-r01: Indicates onboarding section selection requires conditional logic
- multi-select-ol04-r05: Confirms "e" is required when support_requested is true, "d" when company_equipment is true, and "f" when normally_remote is true

## Execution Checklist
1. Always include "a" (Appointment) and "b" (Onboarding contact) as they are required for all onboarding tasks
2. Include "f" (Remote access) when normally_remote is true
3. Exclude "c" (Training schedule) as it was not rewarded despite cohort_training being true
4. Exclude "d" (Equipment handover) as company_equipment is false
5. Exclude "e" (Relocation support) as cross_city_move and support_requested are both false
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to the facts

## Cautions
- Do not assume sections are required based on name alone
- Must verify each section against the five facts independently
- Cannot infer requirements from task description alone
- Conflicting retrieved skill suggestions require prioritization of explicit fact-based rules over ambiguous patterns

Current observations and environment feedback always override this skill.