# Onboarding Section Selection for Company Equipment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policies when company equipment is provided.

## Possible Strategies
1. Always include "Appointment (a)" as a mandatory section
2. Include "Equipment handover (d)" when company_equipment is true
3. Exclude sections not directly tied to explicit facts

## Retrieved Lessons
- Section "a" (Appointment) is always required for onboarding workflows
- Section "d" (Equipment handover) is required when company_equipment is true
- Avoid adding sections based on name similarity alone
- Verify all dependencies before final submission

## Execution Checklist
1. Add "a" (Appointment) - Required for all onboarding processes
2. Add "d" (Equipment handover) - Required when company_equipment is true
3. Submit when draft contains exactly these sections

## Cautions
- Do not add sections based on name similarity to attributes
- Verify all dependencies before final submission
- Company equipment flag directly determines equipment handover section

Current observations and environment feedback always override this skill.