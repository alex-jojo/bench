# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check if `company_equipment` is true for Equipment handover (d)
2. Check if `support_requested` or `cross_city_move` is true for Relocation support (e)
3. Check if `normally_remote` is true for Remote access (f)
4. Check if `cohort_training` is true for Training schedule (c)
5. Always include Appointment (a) as a standard onboarding step

## Retrieved Lessons
- Section d (Equipment handover) is required when `company_equipment` is true
- Section e (Relocation support) is required when `support_requested` or `cross_city_move` is true
- Section f (Remote access) is required when `normally_remote` is true
- Section c (Training schedule) is required when `cohort_training` is true
- Section a (Appointment) is always required for onboarding

## Execution Checklist
1. Check `company_equipment` flag:
   - If true, add section d
2. Check `support_requested` or `cross_city_move` flags:
   - If true, add section e
3. Check `normally_remote` flag:
   - If true, add section f
4. Check `cohort_training` flag:
   - If true, add section c
5. Always add section a for standard onboarding

## Cautions
- Policy may require sections outside typical expectations
- Verify against reference material for policy specifics
- Avoid adding sections not directly tied to explicit policy rules

Current observations and environment feedback always override this skill.