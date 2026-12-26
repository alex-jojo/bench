# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Section Inclusion for Onboarding Documents

## Possible Strategies
Evaluate each catalog section against employee attributes (cohort training, equipment, cross-city move, support requested, remote status) using company policy rules, then write required sections with fields from work order

## Retrieved Lessons
- multi-select-ol12-r05: Section inclusion rules based on attribute combinations (e.g., access slot required when normally_remote is true)
- multi-select-ol12-r11: Policy evaluation for conditional section requirements (e.g., equipment-related sections when company_equipment is true)
- multi-select-ol12-r18: Attribute-to-section mapping logic (e.g., always include position/start date and contact info)

## Execution Checklist
1. **Always include sections a (position/start date) and b (contact info)** - These are required regardless of flags
2. **Include section c (training details) if cohort_training is true** - Use training_session and training_date from reference
3. **Include section d (handover method/date) if company_equipment is true** - Use handover_method and handover_date from reference
4. **Include section e (relocation contact/deadline) if support_requested is true** - Use relocation_contact and relocation_deadline from reference
5. **Include section f (access slot) if normally_remote is true** - Use access_slot from reference
6. **Verify all field values are copied directly from work_order.reference** - Incorrect values invalidate the entire letter
7. **Submit only when all required sections are correctly included** - Duplicate or missing sections earn zero credit

## Cautions
- Avoid duplicate sections which earn zero credit
- Ensure field values are copied directly from work_order.reference
- Submit only when all required sections are correctly included
- Incorrect field values in any section invalidate the entire letter

Current observations and environment feedback always override this skill.