# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections are required in an onboarding letter based on employee attributes and populate them with accurate fields from the work order.

## Possible Strategies
1. Identify always-required sections (a, b, f) based on retrieved skill patterns
2. Conditionally include sections based on flag combinations:
   - c when cohort_training is true
   - d when company_equipment is true
   - e when cross_city_move and support_requested are both true
3. Verify field values directly from work_order.reference
4. Submit only when all required sections are correctly included

## Retrieved Lessons
- Always include sections a (position/start date), b (contact info), and f (access slot) regardless of flags (multi-select-ol01-r08, r12, r02)
- Include section c (training details) when cohort_training is true (multi-select-ol01-r12)
- Include section d (handover details) when company_equipment is true (multi-select-ol01-r12)
- Include section e (relocation details) when both cross_city_move and support_requested are true (multi-select-ol01-r12)
- Verify field values exactly from work_order.reference to avoid invalidating the entire letter (multi-select-ol01-r20)

## Execution Checklist
1. Write section a with position and start_date from work_order.reference
2. Write section b with contact_name and contact_email
3. Write section c with training_session and training_date (if cohort_training is true)
4. Write section d with handover_method and handover_date (if company_equipment is true)
5. Write section e with relocation_contact and relocation_deadline (if both cross_city_move and support_requested are true)
6. Write section f with access_slot (if normally_remote is true)
7. Submit when all required sections are correctly included

## Cautions
- Must use exact field values from work_order.reference
- Duplicate sections earn zero credit
- Incorrect field values invalidate entire sections
- Section order is unrestricted but submission requires completeness
- Single episode evidence cannot confirm universal rules - always verify against policy

Current observations and environment feedback always override this skill.