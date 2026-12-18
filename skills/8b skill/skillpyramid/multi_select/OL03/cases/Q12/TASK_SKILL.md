# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always include mandatory appointment section 'a' via appointment-requirement
2. Add 'b' (Onboarding contact) for cross_city_move or support_requested
3. Add 'c' (Training schedule) for cohort_training
4. Add 'd' (Equipment handover) for company_equipment
5. Add 'e' (Relocation support) for support_requested
6. Add 'f' (Remote access) for normally_remote
7. Add 'x' (Referral award) and 'y' (Anniversary benefit) when cross_city_move and support_requested are both true

## Retrieved Lessons
- Mandatory 'a' section through appointment-requirement
- Conditional sections based on specific attribute values
- Special case handling for cross_city_move + support_requested combination

## Execution Checklist
- Add section "a" (Appointment) - always required
- Add section "b" (Onboarding contact) - cross_city_move or support_requested is true
- Add section "c" (Training schedule) - cohort_training is true
- Add section "d" (Equipment handover) - company_equipment is true
- Add section "e" (Relocation support) - support_requested is true
- Add section "f" (Remote access) - normally_remote is true
- Add section "x" (Referral award) and "y" (Anniversary benefit) - cross_city_move and support_requested are both true

## Cautions
- Policy may require 'x' and 'y' specifically for cross_city_move + support_requested
- Ensure no sections are omitted when conditions are met
- Verify all sections align with current observation facts

Current observations and environment feedback always override this skill.