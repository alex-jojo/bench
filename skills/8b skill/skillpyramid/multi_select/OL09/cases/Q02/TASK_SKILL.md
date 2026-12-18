# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy dependencies.

## Possible Strategies
1. Add mandatory "Appointment" (a) for all onboarding workflows
2. Add "Onboarding contact" (b) as a required communication channel
3. Add "Training schedule" (c) when cohort_training is true
4. Exclude conditional sections based on false attributes

## Retrieved Lessons
- Always include "a" (Appointment) as the foundational step
- Include "b" (Onboarding contact) for all onboarding processes
- Add "c" (Training schedule) when cohort_training is true
- Exclude sections not required by policy conditions

## Execution Checklist
- Add section "a" (Appointment) as the first required step
- Add section "b" (Onboarding contact) for all onboarding processes
- Add section "c" (Training schedule) due to cohort_training = true
- Verify no other sections are required based on false attributes

## Cautions
- Do not assume section requirements based on names alone
- Verify policy dependencies for each section
- Avoid adding sections for false attributes

Current observations and environment feedback always override this skill.