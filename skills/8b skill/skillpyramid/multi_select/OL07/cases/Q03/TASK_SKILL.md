# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines required onboarding sections for new hires based on employee attributes while reusing the mandatory appointment skill.

## Possible Strategies
1. Always include section "a" (Appointment) via the appointment-required skill
2. Add section "d" (Equipment handover) when company_equipment is true
3. Add section "e" (Relocation support) only if both cross_city_move and support_requested are true
4. Add section "f" (Remote access) when normally_remote is true
5. Exclude section "c" (Training schedule) when cohort_training is false

## Retrieved Lessons
- Mandatory appointment section "a" is always required through the appointment-required skill
- Equipment handover "d" is required when company_equipment is true
- Relocation support "e" depends on both cross_city_move and support_requested being true
- Remote access "f" is required when normally_remote is true
- Training schedule "c" is excluded when cohort_training is false

## Execution Checklist
1. Add section "a" (Appointment) using the appointment-required skill
2. Add section "d" (Equipment handover) since company_equipment is true
3. Verify no other sections are required based on the current attribute values
4. Submit the final selection

## Cautions
- Do not add sections based on name alone; strictly follow policy dependencies
- Prioritize equipment handover when company_equipment is true
- Ensure all selections comply with the mandatory appointment requirement
- Avoid including sections like "x" (Referral award) or "y" (Anniversary benefit) without explicit policy linkage

Current observations and environment feedback always override this skill.