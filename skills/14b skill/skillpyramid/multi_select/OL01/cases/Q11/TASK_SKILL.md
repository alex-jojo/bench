# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for employee onboarding letters based on five profile attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section d (handover details) when company_equipment is true
3. Include section f (access slot) when normally_remote is true
4. Include section e (relocation details) only when both cross_city_move and support_requested are true
5. Include section c (training details) when cohort_training is true

## Retrieved Lessons
- Always include sections a, b, and d when company_equipment is true (multi-select-ol01-r01, r12)
- Section f is required when normally_remote is true (multi-select-ol01-r08)
- Section e requires both cross_city_move and support_requested to be true (multi-select-ol01-r12)
- Field values must exactly match work order reference data (multi-select-ol01-r20)

## Execution Checklist
1. Write section a with position and start_date from work_order.reference
2. Write section b with contact_name and contact_email from work_order.reference
3. If company_equipment is true, write section d with handover_method and handover_date
4. If normally_remote is true, write section f with access_slot from work_order.reference
5. If cross_city_move and support_requested are both true, write section e with relocation_contact and relocation_deadline
6. Verify all field values exactly match work_order.reference
7. Submit when all required sections are correctly included

## Cautions
- Never include sections not triggered by the policy (e.g., section e without support_requested)
- Field values must match work_order.reference exactly (incorrect date formats invalidate entire letter)
- Submit only when all required sections are correctly included with no duplicates
- Single episode evidence cannot confirm universal rules - always verify against policy

Current observations and environment feedback always override this skill.