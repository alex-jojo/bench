# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections (a, c, f) based on employee facts (cohort_training = true, normally_remote = true) while ensuring universal appointment inclusion.

## Possible Strategies
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of section "a" (Appointment)]
2. Add section "c" (Training schedule) when `cohort_training` is true
3. Add section "f" (Remote access) when `normally_remote` is true
4. Exclude sections "d", "e", "x", "y" as their triggering facts (company_equipment, support_requested, cross_city_move) are false

## Retrieved Lessons
- From multi-select-ol06-r03: Always include "a" via universal appointment requirement, add "c" for cohort training, add "f" for remote work
- From multi-select-ol06-r08: Confirm "e" is excluded when support_requested = false, "d" excluded when company_equipment = false
- From multi-select-ol06-r01: Verify "c" is required when cohort_training = true, "f" when normally_remote = true

## Execution Checklist
1. Confirm "a" (Appointment) is included via universal-appointment-requirement
2. Add "c" (Training schedule) because `cohort_training = true`
3. Add "f" (Remote access) because `normally_remote = true`
4. Exclude "d" (Equipment handover) because `company_equipment = false`
5. Exclude "e" (Relocation support) because `support_requested = false` and `cross_city_move = false`
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) as they are not fact-linked

## Cautions
- Do not assume section requirements based on name matches alone
- Always verify against the five facts and policy rules
- Exclude sections unless explicitly required by facts or policy
- Never include "d", "e", "x", or "y" when their triggering conditions are false

Current observations and environment feedback always override this skill.