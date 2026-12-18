# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always include mandatory "Appointment (a)" section
2. Add "Training schedule (c)" when cohort_training is true
3. Add "Equipment handover (d)" when company_equipment is true
4. Exclude sections not explicitly mandated by policy

## Retrieved Lessons
- Mandatory "a" section required through policy
- "c" required for cohort training
- "d" required for company equipment
- "b", "e", "f", "x", "y" excluded due to false conditions

## Execution Checklist
- Add section "a" (Appointment) - mandatory
- Add section "c" (Training schedule) - cohort_training is true
- Add section "d" (Equipment handover) - company_equipment is true
- Submit when all required sections are added

## Cautions
- Do not include sections not explicitly mandated by policy
- Verify each section's dependency rules
- Current observations override all recommendations

Current observations and environment feedback always override this skill.