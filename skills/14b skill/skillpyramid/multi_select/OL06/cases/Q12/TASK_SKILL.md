# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) while adhering to company policy rules.

## Possible Strategies
1. Enforce universal appointment requirement (section "a") via policy
2. Add conditional sections based on factual triggers:
   - "c" (Training schedule) when cohort_training is true
   - "d" (Equipment handover) when company_equipment is true
   - "e" (Relocation support) when cross_city_move ∧ support_requested are both true
   - "f" (Remote access) when normally_remote is true
3. Exclude sections not fact-linked (x, y) unless policy explicitly requires them

## Retrieved Lessons
- Always include "a" (Appointment) via universal-appointment-requirement policy
- Add "c" when cohort_training is true (confirmed in R01)
- Add "d" when company_equipment is true (confirmed in R01 and R10)
- Add "e" when cross_city_move ∧ support_requested are both true (R01 and R12)
- Add "f" when normally_remote is true (R06 and R10)
- Exclude "x" and "y" unless policy explicitly requires them (R01, R06)

## Execution Checklist
1. Add "a" (Appointment) first - mandatory by policy
2. If cohort_training is true, add "c" (Training schedule)
3. If company_equipment is true, add "d" (Equipment handover)
4. If cross_city_move ∧ support_requested are both true, add "e" (Relocation support)
5. If normally_remote is true, add "f" (Remote access)
6. Do not add "x" (Referral award) or "y" (Anniversary benefit) unless policy explicitly requires them
7. Submit when all required sections are added exactly once

## Cautions
- Do not assume section requirements based on names alone
- Verify each catalog entry independently against facts and policy
- Exclude sections not explicitly required by facts or policy
- Always follow universal-appointment-requirement policy first

Current observations and environment feedback always override this skill.