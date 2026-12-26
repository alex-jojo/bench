# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select task for onboarding work orders based on employee facts and policy rules.

## Possible Strategies
1. Map employee facts to catalog sections using policy rules
2. Add each required ID once and submit when complete

## Retrieved Lessons
- From multi-select-ol04-r15: Appointment (a) and Onboarding contact (b) are always required for onboarding tasks.
- From multi-select-ol04-r19: Training schedule (c) is required when cohort_training is true. Relocation support (e) is required when cross_city_move is true, regardless of support_requested. Equipment handover (d) is required when company_equipment is true.
- From multi-select-ol04-r05: Remote access (f) is not required when normally_remote is true. Referral award (x) and Anniversary benefit (y) are excluded for new hires with no referral/anniversary context.

## Execution Checklist
1. Add "a" (Appointment) - Required for all onboarding tasks
2. Add "b" (Onboarding contact) - Required for all onboarding tasks
3. Add "c" (Training schedule) - Required when cohort_training is true
4. Add "d" (Equipment handover) - Required when company_equipment is true
5. Add "e" (Relocation support) - Required when cross_city_move is true
6. Exclude "f" (Remote access) - Not required when normally_remote is true
7. Exclude "x" (Referral award) and "y" (Anniversary benefit) - No referral/anniversary context

## Cautions
- Do not assume section requirements based on name matches alone; verify against policy rules
- Avoid duplicates or missing sections
- Remote access (f) is conditionally excluded based on normally_remote status
- Relocation support (e) is triggered by cross_city_move, not just support requests

Current observations and environment feedback always override this skill.