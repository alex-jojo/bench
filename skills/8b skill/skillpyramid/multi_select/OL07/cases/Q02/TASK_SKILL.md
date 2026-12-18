# Onboarding Section Selection for Cohort Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees undergoing cohort training, ensuring compliance with policy rules and attribute dependencies.

## Possible Strategies
1. Confirm mandatory appointment section "a" via appointment-required skill
2. Add training schedule "c" due to cohort_training = true
3. Include onboarding contact "b" as a standard requirement
4. Exclude equipment and relocation sections based on false flags

## Retrieved Lessons
- onboarding-mandatory-appointment: Ensures section "a" is added for all onboarding workflows
- onboarding-section-selection-based-on-attributes: Provides baseline section requirements
- onboarding-section-selection: Defines conditional section rules

## Execution Checklist
1. Add section "a" (Appointment) using appointment-required skill
2. Add section "b" (Onboarding contact) as standard requirement
3. Add section "c" (Training schedule) due to cohort_training = true
4. Verify no other sections are required based on false flags (company_equipment=false, cross_city_move=false, support_requested=false, normally_remote=false)

## Cautions
- Avoid adding sections "d", "e", "f", "x", or "y" as they are not required with current attributes
- Ensure section "a" is added through the appointment-required skill
- Do not include sections based on untested conditions or assumptions

Current observations and environment feedback always override this skill.