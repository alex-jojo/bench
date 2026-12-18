# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections from a catalog based on employee attributes and company policy, ensuring compliance with dependency rules and avoiding unnecessary sections.

## Possible Strategies
1. Check if cohort_training = true → requires section **c** (Training schedule)
2. Check if company_equipment = true → requires section **d** (Equipment handover)
3. Verify no other sections are required based on the given facts (support_requested = false, cross_city_move = false, normally_remote = false)

## Retrieved Lessons
- Relocation support (e) depends on support_requested = true, which is not the case here
- Equipment handover (d) is required when company_equipment = true
- Training schedule (c) is required when cohort_training = true

## Execution Checklist
- Check if `cohort_training` is true → add section **c**
- Check if `company_equipment` is true → add section **d**
- Verify no other sections are required based on current facts
- Submit when all required sections are added

## Cautions
- Do not add sections not explicitly required by policy
- Ensure no duplicates are added
- Verify dependencies for all selected sections
- The policy may override direct fact matches for other sections

Current observations and environment feedback always override this skill.