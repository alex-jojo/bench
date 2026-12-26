# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the exact onboarding sections required for an employee based on their profile facts (cohort_training, company_equipment, etc.) while adhering to company policy.

## Possible Strategies
1. Always include "a" (Appointment) via universal-appointment-requirement
2. Add "d" (Equipment handover) if company_equipment is true
3. Add "c" (Training schedule) only if explicitly required by policy for cohort_training
4. Exclude "e" (Relocation support) when support_requested is false
5. Exclude "f" (Remote access) when normally_remote is false
6. Avoid adding "x" (Referral award) and "y" (Anniversary benefit) unless explicitly requested

## Retrieved Lessons
- From multi-select-ol06-r03: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol06-r08: Universal appointment (a) is mandatory, but other sections must be validated against facts
- From multi-select-ol06-r01: Training schedule (c) may be conditionally required for cohort_training, but policy ambiguity exists

## Execution Checklist
1. Add "a" (Appointment) first using [reuse skill: universal-appointment-requirement]
2. Check if company_equipment is true → add "d" (Equipment handover)
3. Check if cohort_training is true → consider "c" (Training schedule) but verify policy explicitly requires it
4. Verify support_requested is false → exclude "e" (Relocation support)
5. Confirm normally_remote is false → exclude "f" (Remote access)
6. Do not add "x" or "y" as they are not fact-linked in this case

## Cautions
- Do not assume sections are required based on name matches (e.g., "Training schedule" ≠ cohort_training requirement)
- Always verify policy rules for conditional sections like "c"
- Avoid adding "x" and "y" unless explicitly requested in the work order
- The universal appointment requirement (a) must be included first

Current observations and environment feedback always override this skill.