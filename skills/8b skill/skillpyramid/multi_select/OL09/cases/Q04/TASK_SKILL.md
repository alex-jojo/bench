# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy dependencies.

## Possible Strategies
Use the five facts to determine which sections are required. Always include "a" (Appointment) as it is mandatory. Add "c" (Training schedule) if cohort_training is true. Add "d" (Equipment handover) if company_equipment is true. Include "y" (Anniversary benefit) automatically for all new hires.

## Retrieved Lessons
- Always include "a" (Appointment) as it is mandatory.
- Add "c" (Training schedule) when cohort_training is true.
- Add "d" (Equipment handover) when company_equipment is true.
- Include "y" (Anniversary benefit) automatically for all new hires.

## Execution Checklist
1. Add section "a" (Appointment) as the first required step.
2. Add section "c" (Training schedule) due to cohort_training = true.
3. Add section "d" (Equipment handover) because company_equipment = true.
4. Add section "y" (Anniversary benefit) automatically for all new hires.

## Cautions
- Ensure "a" is always included.
- Verify "c" and "d" are added based on the provided facts.
- "y" is automatically added regardless of other conditions.
- Exclude sections not required by the policy.

Current observations and environment feedback always override this skill.