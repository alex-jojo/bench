# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by mapping employee attributes to policy rules through explicit factual conditions

## Possible Strategies
1. Always include "a" (Appointment) for all onboarding
2. Evaluate conditional sections based on factual dependencies:
   - "e" (Relocation support) if support_requested = true AND cross_city_move = true
   - "f" (Remote access) if normally_remote = true
   - "d" (Equipment handover) if company_equipment = true
   - "c" (Training schedule) if cohort_training = true
3. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy

## Retrieved Lessons
- From fact-driven-section-selection-policy: Section names do not guarantee inclusion; policy rules must be explicitly verified
- From multi-select-ol02-r13: "a" is always required regardless of other attributes
- From multi-select-ol02-r03: "e" requires both support_requested and cross_city_move to be true

## Execution Checklist
1. Add "a" (Appointment) to draft
2. Check if support_requested = true AND cross_city_move = true:
   - If yes, add "e" (Relocation support)
3. Check if normally_remote = true:
   - If yes, add "f" (Remote access)
4. Check if company_equipment = true:
   - If yes, add "d" (Equipment handover)
5. Check if cohort_training = true:
   - If yes, add "c" (Training schedule)
6. Exclude "x" and "y" unless explicitly required by policy
7. Submit when draft contains exactly the required IDs

## Cautions
- Do not assume section requirements based solely on name matching
- Verify each catalog entry independently against policy rules
- Avoid adding sections not explicitly required by the policy
- Ensure no duplicates in the draft

Current observations and environment feedback always override this skill.