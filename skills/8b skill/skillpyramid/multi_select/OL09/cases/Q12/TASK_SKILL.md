# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules.

## Possible Strategies
1. Add mandatory "a" (Appointment) via reuse reference
2. Add "c" (Training schedule) if cohort_training is true
3. Add "d" (Equipment handover) if company_equipment is true
4. Add "e" (Relocation support) if cross_city_move and support_requested are both true
5. Add "f" (Remote access) if normally_remote is true

## Retrieved Lessons
- Conditional-section-addition-based-on-employee-attributes: 
  - Always include "a" (Appointment) through reuse reference
  - Add "c" (Training schedule) when cohort_training is true
  - Add "d" (Equipment handover) when company_equipment is true
  - Add "e" (Relocation support) when cross_city_move and support_requested are true
  - Add "f" (Remote access) when normally_remote is true
  - Exclude "b", "x", and "y" as they lack consistent policy linkage

## Execution Checklist
- Add section "a" (Appointment) as the foundational step
- Add section "c" (Training schedule) due to cohort_training = true
- Add section "d" (Equipment handover) due to company_equipment = true
- Add section "e" (Relocation support) due to cross_city_move = true and support_requested = true
- Add section "f" (Remote access) due to normally_remote = true

## Cautions
- Follow the conditional policy framework strictly
- Do not add sections outside of explicitly defined policy rules
- Ensure no duplicates or missing sections in the final draft
- Verify all conditions match the current employee profile

Current observations and environment feedback always override this skill.