# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules when cross-city move and relocation support are requested.

## Possible Strategies
1. Add "a" (Appointment) as mandatory through reuse reference
2. Add "c" (Training schedule) due to cohort_training = true
3. Add "e" (Relocation support) when cross_city_move and support_requested are both true
4. Exclude "d" (Equipment handover) as company_equipment = false
5. Exclude "f" (Remote access) as normally_remote = false

## Retrieved Lessons
- When cross_city_move and support_requested are true, add "e" (Relocation support)
- When cohort_training is true, add "c" (Training schedule)
- "a" (Appointment) is always required through reuse reference
- Exclude sections not explicitly required by policy

## Execution Checklist
1. Add section "a" (Appointment) - Mandatory through reuse reference
2. Add section "c" (Training schedule) - Required due to cohort_training = true
3. Add section "e" (Relocation support) - Required due to cross_city_move = true and support_requested = true
4. Verify no duplicate sections are added
5. Confirm draft contains exactly the required section IDs once each

## Cautions
- Avoid assuming section requirements based on names alone
- Verify each catalog entry independently against policy
- Cross-check for duplicate sections
- Do not add sections not explicitly required by policy

Current observations and environment feedback always override this skill.