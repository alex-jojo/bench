# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Check cross_city_move and support_requested flags for relocation support requirement
2. Verify cohort_training flag for training schedule necessity
3. Confirm mandatory appointment section requirement

## Retrieved Lessons
- When cross_city_move and support_requested are true, add sections 'x' (Referral award) and 'y' (Anniversary benefit) as per multi-select-ol03-r04
- Always include 'a' (Appointment) through appointment-requirement
- Add 'b' (Onboarding contact) when cross_city_move or support_requested is true
- Add 'c' (Training schedule) when cohort_training is true
- Add 'e' (Relocation support) when support_requested is true

## Execution Checklist
- Add section "a" (Appointment) - Mandatory for all cases
- Add section "b" (Onboarding contact) - Required due to cross_city_move and support_requested being true
- Add section "c" (Training schedule) - Required due to cohort_training being true
- Add section "e" (Relocation support) - Required due to support_requested being true
- Add section "x" (Referral award) - Required for cross-city moves with relocation support
- Add section "y" (Anniversary benefit) - Required for cross-city moves with relocation support

## Cautions
- Ensure no sections are omitted or duplicated
- Verify policy rules override direct attribute matches
- Confirm all sections are explicitly mandated by policy

Current observations and environment feedback always override this skill.