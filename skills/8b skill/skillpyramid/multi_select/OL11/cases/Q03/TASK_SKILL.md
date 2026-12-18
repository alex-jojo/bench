# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections (a-f) based on employee attributes and company policy, ensuring compliance with the fixed section requirements.

## Possible Strategies
1. Check company_equipment status for section d (Equipment handover)
2. Evaluate cross_city_move and support_requested for section e (Relocation support)
3. Verify cohort_training for section c (Training schedule)
4. Assess normally_remote for section f (Remote access)

## Retrieved Lessons
- Section e (Relocation support) requires explicit support_requested = true, which is false in this case
- Section d (Equipment handover) is required when company_equipment = true, which is the case here
- Other sections (a, b, c, f, x, y) have no applicable conditions in this scenario

## Execution Checklist
- Check if company_equipment = true → Add section d
- Verify no other conditions apply to other sections
- Submit when all required sections are added

## Cautions
- Do not add sections based on attribute names alone
- Ensure no duplicates are added
- Submit only when all required sections are included

Current observations and environment feedback always override this skill.