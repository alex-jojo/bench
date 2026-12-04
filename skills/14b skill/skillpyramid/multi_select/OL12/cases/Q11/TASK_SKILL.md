# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (company_equipment, cross_city_move, normally_remote, support_requested, cohort_training)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section f (access slot) when normally_remote is true
3. Include section d (handover method/date) when company_equipment is true
4. Include relocation sections (e) only when support_requested is true
5. Exclude section c (training details) when cohort_training is false

## Retrieved Lessons
- From multi-select-ol12-r05: Cross-city move and company equipment flags determine equipment/handover sections
- From multi-select-ol12-r04: Access slot is required for remote workers and must use the exact reference date
- From multi-select-ol12-r11: Handover sections are conditionally required based on company_equipment

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If company_equipment is true, write section d with handover_method and handover_date
4. If normally_remote is true, write section f with access_slot from reference
5. Do not include relocation sections (e) when support_requested is false
6. Do not include training sections (c) when cohort_training is false
7. Verify all field values match work_order.reference exactly

## Cautions
- Incorrect field values invalidate entire sections even if section ID is correct
- Relocation sections require support_requested=true to be included
- Company equipment sections depend on company_equipment=true
- Access slot sections are tied to normally_remote=true
- Always verify against work_order.reference for field values

Current observations and environment feedback always override this skill.