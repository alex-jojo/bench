# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections from a catalog based on employee attributes and policy dependencies.

## Possible Strategies
1. Check if relocation support (section e) is required when support_requested = true
2. Verify if training schedule (section c) is needed for cohort_training = true
3. Confirm if equipment handover (section d) applies when company_equipment = true

## Retrieved Lessons
- **relocation-support-requirements**: Section e is required when support_requested = true, regardless of cross_city_move or company_equipment status

## Execution Checklist
- Check if `support_requested = true` → Add section **e** (Relocation support)
- Check if `cohort_training = true` → Add section **c** (Training schedule)
- Verify `company_equipment = true` for section **d** (Equipment handover) - not required here
- Confirm `normally_remote = true` for section **f** (Remote access) - not required here
- Ignore sections a, b, x, y as they have no applicable dependencies

## Cautions
- Do not assume section requirements beyond explicit policy
- Verify each section's dependencies independently
- Avoid adding sections for attributes that are false (company_equipment = false, normally_remote = false)

Current observations and environment feedback always override this skill.