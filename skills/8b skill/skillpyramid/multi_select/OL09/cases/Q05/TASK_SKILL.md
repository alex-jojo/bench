# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes and policy dependencies, ensuring mandatory sections are included and conditional sections are added appropriately.

## Possible Strategies
1. Always include "a" (Appointment) as the foundational step
2. Add "b" (Onboarding contact) for all onboarding processes
3. Include "c" (Training schedule) when cohort_training is true
4. Add "f" (Remote access) when normally_remote is true
5. Exclude "d" (Equipment handover) when company_equipment is false
6. Omit "e" (Relocation support) when support_requested is false
7. Exclude "x" (Referral award) and "y" (Anniversary benefit) as they lack consistent policy linkage

## Execution Checklist
- Add section "a" (Appointment) as the first required step
- Add section "b" (Onboarding contact) for all onboarding processes
- Add section "c" (Training schedule) due to cohort_training = true
- Add section "f" (Remote access) because normally_remote = true
- Verify sections "a", "b", "c", and "f" are included in the draft
- Ensure sections "d", "e", "x", and "y" are excluded as they are not required under these conditions

## Cautions
- Always include "a" (Appointment) as it is mandatory
- Verify conditional sections match policy rules based on attribute values
- No section may be added without explicit policy validation
- The policy may override attribute-based assumptions, so verify each section's dependency independently

Current observations and environment feedback always override this skill.