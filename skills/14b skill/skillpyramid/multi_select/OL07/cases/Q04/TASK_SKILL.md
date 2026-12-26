# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select task to identify required onboarding sections based on employee profile facts.

## Possible Strategies
1. Parse work order facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Cross-reference each catalog entry against policy rules
3. Add required sections sequentially
4. Submit final selection

## Retrieved Lessons
- Always include "a" (Appointment) and "b" (Onboarding contact) as they are mandatory for all new employees (from multi-select-ol07-r15).
- Include "d" (Equipment handover) when `company_equipment` is true (from multi-select-ol07-r01 and r14).
- Include "c" (Training schedule) when `cohort_training` is true (from multi-select-ol07-r01 and r15).
- Exclude "e" (Relocation support) when `support_requested` is false (from multi-select-ol07-r15).
- Exclude "f" (Remote access) when `normally_remote` is false (from multi-select-ol07-r15).
- Exclude "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to the provided facts (from multi-select-ol07-r15).

## Execution Checklist
1. Confirm `cohort_training` is true → add "c" (Training schedule)
2. Confirm `company_equipment` is true → add "d" (Equipment handover)
3. Always add "a" (Appointment) and "b" (Onboarding contact)
4. Confirm `support_requested` is false → exclude "e" (Relocation support)
5. Confirm `normally_remote` is false → exclude "f" (Remote access)
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to the facts

## Cautions
- Avoid assuming section requirements based on name similarity (e.g., "Training schedule" ≠ `cohort_training` by policy rules)
- Strictly follow policy rules that may differ from intuitive expectations
- Verify each catalog entry independently against the five facts

Current observations and environment feedback always override this skill.