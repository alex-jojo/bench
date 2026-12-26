# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding sections (a-y) based on employee attributes and explicit policy rules

## Possible Strategies
Evaluate each catalog entry against policy rules using the five employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote. Add sections only when explicitly required by verifiable conditions.

## Retrieved Lessons
- From multi-select-ol10-r04: Equipment Handover (d) is required when company_equipment is true
- From multi-select-ol10-r11: Equipment Handover (d) must be included when company_equipment is true, even if other sections are untested
- From onboarding-section-selection-policy: Sections must be selected based on policy rules, not assumptions about section names

## Execution Checklist
1. Parse employee attributes from work_order.flags
2. Check each catalog entry against policy rules:
   - d (Equipment Handover) is required when company_equipment is true
   - No other sections are required based on current facts (cohort_training=false, cross_city_move=false, support_requested=false, normally_remote=false)
3. Add required sections using add_section
4. Submit final selection when complete

## Cautions
- Do not assume section requirements based on name similarity alone
- Must strictly follow policy rules even if they contradict intuitive expectations
- Only add sections when explicitly required by verifiable conditions

Current observations and environment feedback always override this skill.