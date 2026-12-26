# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-step selection of required onboarding sections based on employee facts and company policy

## Possible Strategies
Evaluate each catalog entry against the five facts using company policy to determine inclusion. Always prioritize policy rules over intuitive assumptions about section names.

## Retrieved Lessons
- From multi-select-ol04-r15: Relocation support (e) is required when cross_city_move is true, even if support_requested is false
- From multi-select-ol04-r03: Appointment (a) and Onboarding contact (b) are mandatory for all onboarding tasks
- From multi-select-ol04-r12: Equipment handover (d) is required only when company_equipment is true

## Execution Checklist
1. Always add "a" (Appointment) and "b" (Onboarding contact) as mandatory sections
2. Add "e" (Relocation support) if cross_city_move is true (regardless of support_requested)
3. Exclude "d" (Equipment handover) when company_equipment is false
4. Exclude "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to new hire onboarding
5. Do not add "c" (Training schedule) when cohort_training is false
6. Do not add "f" (Remote access) when normally_remote is false

## Cautions
- Never assume section requirements based solely on name matching (e.g., "Relocation support" does not automatically mean support_requested is true)
- Strictly follow policy rules even when they contradict intuitive expectations
- Verify each section against all five facts independently
- Do not add sections that are explicitly excluded by fact values (e.g., company_equipment = false excludes d)

Current observations and environment feedback always override this skill.