# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding workflow sections based on employee facts and company policy

## Possible Strategies
Evaluate each catalog entry against the five defined facts using the company's policy that sections may depend on one or two facts, not just name matching

## Retrieved Lessons
- multi-select-ol04-r15: Relocation support (e) is required when cross_city_move is true, even if support_requested is false
- multi-select-ol04-r03: Appointment (a) and onboarding contact (b) are mandatory for all new hires
- multi-select-ol04-r05: Equipment handover (d) is required when company_equipment is true, remote access (f) when normally_remote is true

## Execution Checklist
1. Add section "a" (Appointment) - Always required for onboarding
2. Add section "b" (Onboarding contact) - Mandatory for new hires
3. Add section "e" (Relocation support) - Required when cross_city_move is true (regardless of support_requested)
4. Exclude section "d" (Equipment handover) - company_equipment is false
5. Exclude sections "x" and "y" (Referral award/Anniversary benefit) - No relevant facts
6. Exclude section "c" (Training schedule) - cohort_training is false
7. Exclude section "f" (Remote access) - normally_remote is false

## Cautions
Do not assume sections are required based on name alone; strictly follow policy rules and fact dependencies. Verify each section against the five defined facts and company policy before adding.