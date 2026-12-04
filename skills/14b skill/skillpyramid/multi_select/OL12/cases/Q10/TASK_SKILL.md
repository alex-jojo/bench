# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes and company policy

## Possible Strategies
Evaluate employee attributes against policy rules to determine required sections, then populate fields from work_order reference data

## Retrieved Lessons
- multi-select-ol12-r05: Attribute-based section inclusion logic for cross-city moves and support requests
- multi-select-ol12-r11: Policy evaluation for cohort training and relocation support sections
- multi-select-ol12-r12: Field population from work_order reference data

## Execution Checklist
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section c (training details) if cohort_training is true
3. Include section e (relocation contact/deadline) if support_requested is true
4. Exclude sections related to company equipment (d) when company_equipment is false
5. Include section f (access slot) only if normally_remote is true
6. Verify all field values match work_order.reference exactly
7. Append sections to draft using write_section
8. Submit when all required sections are correctly included

## Cautions
- Must strictly follow policy rules for section inclusion
- Field values must exactly match work_order reference data
- Duplicate sections or incorrect fields result in zero credit
- Submit only when all required sections are correctly included

Current observations and environment feedback always override this skill.