# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines required onboarding sections using attribute-based rules while reusing the mandatory appointment skill.

## Possible Strategies
1. Always include section "a" (Appointment) via the appointment-required skill
2. Add section "b" (Onboarding contact) as a mandatory requirement
3. Add section "c" (Training schedule) when `cohort_training` is true
4. Add section "f" (Remote access) when `normally_remote` is true

## Retrieved Lessons
- onboarding-section-selection-based-on-attributes (attribute-based rule application)
- onboarding-section-selection-with-appointment (appointment dependency handling)

## Execution Checklist
1. Add section "a" (Appointment) using the appointment-required skill
2. Add section "b" (Onboarding contact) as a mandatory requirement
3. Add section "c" (Training schedule) since `cohort_training` is true
4. Add section "f" (Remote access) since `normally_remote` is true

## Cautions
- Avoid assuming section requirements based solely on name; strictly follow policy-defined dependencies
- Ensure all sections are added exactly once without duplicates
- Verify the appointment section is included via the reused skill

Current observations and environment feedback always override this skill.