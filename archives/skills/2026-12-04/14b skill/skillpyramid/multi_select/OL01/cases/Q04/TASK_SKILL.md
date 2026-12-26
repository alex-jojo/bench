# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding Letter Preparation with conditional section inclusion based on employee attributes

## Possible Strategies
Evaluate each catalog section against inclusion rules tied to employee attributes (cohort training, company equipment, etc.) using policy guidelines

## Retrieved Lessons
- multi-select-ol01-r08: Sections a and b are always required. Section f is required when normally_remote is true.
- multi-select-ol01-r12: Section c is required when cohort_training is true. Section d is required when company_equipment is true. Section e is required when both cross_city_move and support_requested are true.
- multi-select-ol01-r20: Field values must exactly match the work order (e.g., access_slot must be copied verbatim).

## Execution Checklist
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) if cohort_training is true
3. Include section d (handover details) if company_equipment is true
4. Include section e (relocation details) only if both cross_city_move and support_requested are true
5. Include section f (access slot) only if normally_remote is true
6. Verify all field values exactly match the work_order.reference values
7. Submit only when all required sections are included with correct fields

## Cautions
- Duplicate sections or incorrect fields invalidate the letter
- Section inclusion depends on exact attribute combinations
- Field values must be copied verbatim from work_order
- Always check for attribute combinations that may trigger conditional sections

Current observations and environment feedback always override this skill.