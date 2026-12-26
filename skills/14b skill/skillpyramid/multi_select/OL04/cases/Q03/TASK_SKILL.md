# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts and company policy

## Possible Strategies
1. Parse employee profile facts (company_equipment, cohort_training, cross_city_move, support_requested, normally_remote)
2. Map facts to catalog entries using policy rules
3. Validate selection against completion criteria (exactly one of each required ID)

## Retrieved Lessons
- Always include "a" (Appointment) and "b" (Onboarding contact) as they are rewarded in trajectories despite no direct fact linkage (multi-select-ol04-r15)
- Include "d" (Equipment handover) when company_equipment is true (multi-select-ol04-r05)
- Exclude "e" (Relocation support) when both support_requested and cross_city_move are false (multi-select-ol04-r05)
- Exclude "c" (Training schedule) when cohort_training is false (multi-select-ol04-r05)
- Exclude "f" (Remote access) when normally_remote is false (multi-select-ol04-r05)
- Exclude "x" and "y" as they are unrelated to new hire onboarding (multi-select-ol04-r15)

## Execution Checklist
1. Add "a" (Appointment) - Mandatory for onboarding tasks
2. Add "b" (Onboarding contact) - Mandatory for contact information
3. Add "d" (Equipment handover) - Required when company_equipment is true
4. Verify no other sections are needed:
   - Exclude "c" (Training schedule) - cohort_training is false
   - Exclude "e" (Relocation support) - support_requested and cross_city_move are false
   - Exclude "f" (Remote access) - normally_remote is false
   - Exclude "x" and "y" - unrelated to new hire onboarding

## Cautions
- Do not assume section requirements based solely on name matches (policy may differ from expectations)
- Verify each section against policy rules, not just fact matches
- Avoid adding sections not explicitly required by facts (e.g., "x" and "y" in this case)
- Ensure draft contains exactly one of each required ID with no duplicates

Current observations and environment feedback always override this skill.