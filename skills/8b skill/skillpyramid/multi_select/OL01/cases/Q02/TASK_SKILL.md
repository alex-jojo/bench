# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy dependencies when cohort training is required.

## Possible Strategies
1. Always include section a (Appointment) as a mandatory requirement
2. Add section c (Training schedule) when cohort_training is true
3. Exclude sections based on policy conditions:
   - Skip e (Relocation support) when support_requested is false
   - Exclude d (Equipment handover) when company_equipment is false
   - Skip f (Remote access) when normally_remote is false
   - Exclude x (Referral award) and y (Anniversary benefit) as they are not required for this profile

## Retrieved Lessons
- From multi-select-ol01-r01: Always include section a, add c when cohort_training is true
- From multi-select-ol01-r06: Mandatory appointment (a) and conditional inclusion of training schedule (c)
- From appointment-scheduling: Appointment scheduling is always required

## Execution Checklist
1. Add section a (Appointment) - mandatory requirement
2. Add section c (Training schedule) - cohort_training is true
3. Verify no other sections are required based on policy conditions

## Cautions
- Do not assume requirements from option names; verify against explicit policy conditions
- Always confirm mandatory sections before conditional ones
- The policy may differ from everyday expectations

Current observations and environment feedback always override this skill.