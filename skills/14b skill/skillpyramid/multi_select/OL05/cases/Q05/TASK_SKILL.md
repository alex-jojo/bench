# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy rules.

## Possible Strategies
1. Evaluate each catalog entry against the five defined facts using policy rules
2. Prioritize sections directly tied to cohort training and remote work attributes
3. Verify equipment-related sections only when company_equipment is true
4. Exclude relocation support when support_requested is false

## Retrieved Lessons
- From multi-select-ol05-r20: Appointment (a) is required for cohort training, Remote access (f) is required for normally_remote=true
- From multi-select-ol05-r01: Training schedule (c) is required when cohort_training=true
- From multi-select-ol05-r04: Equipment handover (d) is required when company_equipment=true (not needed here)

## Execution Checklist
1. Check if cohort_training=true → add Training schedule (c)
2. Check if normally_remote=true → add Remote access (f)
3. Check if company_equipment=true → add Equipment handover (d) (not needed here)
4. Check if support_requested=true → add Relocation support (e) (not needed here)
5. Verify no sections are added for unrelated attributes (x, y)

## Cautions
- Do not assume section requirements based solely on name matches
- Verify each section against policy rules independently
- Avoid adding sections not explicitly required by the facts
- Equipment handover (d) is conditional on company_equipment=true
- Relocation support (e) is conditional on support_requested=true

Current observations and environment feedback always override this skill.